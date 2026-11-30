const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { test } = require("node:test");

const source = fs.readFileSync(
  path.join(__dirname, "../src/command.js"),
  "utf8",
);
const context = vm.createContext({});
vm.runInContext(source, context);
const prepare = context.prepareCommand;

test("local commands keep the local prefix", () => {
  assert.equal(prepare(" INFO ").text, "/nexus-local INFO");
});

test("node IDs accept the optional exclamation mark", () => {
  assert.equal(
    prepare("VAULT DIFF", "node", "00000001").text,
    "/nexus-device !00000001 VAULT DIFF",
  );
  assert.equal(prepare("INFO", "node", "!00000001").error, "");
  assert.notEqual(prepare("INFO", "node", "123").error, "");
});

test("group names cannot inject command arguments", () => {
  assert.equal(prepare("INFO", "group", "TEST").text, "/nexus-group TEST INFO");
  assert.notEqual(prepare("INFO", "group", "TEST INFO").error, "");
});

test("LoRaWAN key setup cannot be prepared as broadcast", () => {
  for (const alias of ["JW", "LW", "JENWAN"]) {
    assert.notEqual(prepare(alias + " OTAA <keys>", "broadcast").error, "");
    assert.equal(prepare(alias + " STATUS", "broadcast").error, "");
    assert.equal(prepare(alias + " OTAA <keys>", "node", "00000001").error, "");
  }
});

test("unfinished syntax remains marked as a template", () => {
  assert.equal(prepare("SETLORA <sf> <bw> <cr> <freq>").template, true);
  assert.equal(prepare("GPIO [R|W] <pin>").template, true);
  assert.equal(prepare("INFO").template, false);
});

test("an existing Nexus prefix is not duplicated", () => {
  assert.notEqual(prepare("/nexus INFO").error, "");
  assert.notEqual(prepare("").error, "");
});
