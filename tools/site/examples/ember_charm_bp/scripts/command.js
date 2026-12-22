import { system, CommandPermissionLevel, CustomCommandStatus, Player } from "@minecraft/server";
import { openSettings } from "./settings.js";

system.beforeEvents.startup.subscribe((init) => {
  init.customCommandRegistry.registerCommand(
    {
      name: "demo:settings",
      description: "Open the Ember Charm settings",
      permissionLevel: CommandPermissionLevel.Any,
      cheatsRequired: false,
    },
    (origin) => {
      const player = origin.sourceEntity;
      if (!(player instanceof Player)) {
        return { status: CustomCommandStatus.Failure, message: "Only players can use this." };
      }
      system.run(() => openSettings(player));
      return { status: CustomCommandStatus.Success };
    }
  );
});
