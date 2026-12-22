import { world } from "@minecraft/server";

world.afterEvents.itemUse.subscribe(({ source: player, itemStack }) => {
  if (itemStack.typeId !== "demo:ember_charm") return;
  const uses = Number(itemStack.getDynamicProperty("demo:uses") ?? 0) + 1;
  itemStack.setDynamicProperty("demo:uses", uses);
  itemStack.setLore([`Used ${uses} times`]);

  const inventory = player.getComponent("minecraft:inventory").container;
  inventory.setItem(player.selectedSlotIndex, itemStack);
});
