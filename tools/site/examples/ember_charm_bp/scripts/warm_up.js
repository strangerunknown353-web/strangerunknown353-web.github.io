import { system } from "@minecraft/server";

system.beforeEvents.startup.subscribe((init) => {
  init.itemComponentRegistry.registerCustomComponent("demo:warm_up", {
    onUse({ source: player }, { params }) {
      const { seconds } = /** @type {{ seconds: number }} */ (params);
      player.addEffect("fire_resistance", seconds * 20);
      player.startItemCooldown("ember_charm", 100);
      player.playSound("random.orb");
    },
  });
});
