function prepareCommand(command, scope = "local", target = "") {
  command = command.trim();
  target = target.trim();
  let prefix = "/nexus-local";
  let error = "";

  if (scope === "broadcast") prefix = "/nexus";
  if (scope === "node") {
    prefix =
      "/nexus-device " + (target.startsWith("!") ? target : "!" + target);
    if (!/^!?[a-f\d]{8}$/i.test(target)) {
      error = "Inserisci un ID nodo di 8 cifre esadecimali.";
    }
  }
  if (scope === "group") {
    prefix = "/nexus-group " + target;
    if (!/^[^\s]{1,8}$/.test(target)) {
      error = "Inserisci un nome gruppo senza spazi, fino a 8 caratteri.";
    }
  }
  if (
    /^(JW|LW|JENWAN)\s+(OTAA|ABP)\b/i.test(command) &&
    scope === "broadcast"
  ) {
    error =
      "Le chiavi LoRaWAN richiedono un comando locale o indirizzato a un nodo.";
  }
  if (!command) error = "Inserisci il comando.";
  if (/^\/nexus/i.test(command)) {
    error =
      "Scrivi il comando senza prefisso: viene aggiunto dalla destinazione.";
  }
  return {
    text: prefix + " " + command,
    error,
    template: /<[^>]+>|\[[^\]]+\]|\|/.test(command),
  };
}
