import { system } from "@minecraft/server";
import { ModalFormData, FormCancelationReason } from "@minecraft/server-ui";

const KEY = "demo:settings";
const DEFAULTS = { sounds: true, size: 32 };

export function readSettings(player) {
  try {
    return { ...DEFAULTS, ...JSON.parse(player.getDynamicProperty(KEY) ?? "{}") };
  } catch {
    return { ...DEFAULTS };
  }
}

export async function openSettings(player) {
  const now = readSettings(player);
  const form = new ModalFormData()
    .title("Settings")
    .toggle("Sounds", { defaultValue: now.sounds })
    .slider("Size", 16, 128, { defaultValue: now.size, valueStep: 16 });

  const answer = await showWhenFree(player, form);
  if (!answer || answer.canceled) return;
  const [sounds, size] = answer.formValues;
  player.setDynamicProperty(KEY, JSON.stringify({ sounds, size }));
}

async function showWhenFree(player, form) {
  for (let i = 0; i < 10 && player.isValid; i++) {
    const answer = await form.show(player);
    if (answer.cancelationReason !== FormCancelationReason.UserBusy) return answer;
    await system.waitTicks(10);
  }
}
