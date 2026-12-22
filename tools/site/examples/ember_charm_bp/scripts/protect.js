import { world, system } from "@minecraft/server";

world.beforeEvents.playerBreakBlock.subscribe((event) => {
  if (event.block.typeId !== "minecraft:diamond_block") return;
  event.cancel = true;
  const player = event.player;
  system.run(() => player.sendMessage("This block is protected."));
});
