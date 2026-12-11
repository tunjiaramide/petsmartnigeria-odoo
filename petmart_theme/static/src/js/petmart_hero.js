/* PETSMART homepage hero: keep the banners rotating every 6 s for every visitor.
   Odoo's carousel script stops auto-rotation when the computer has "Reduce motion" turned on
   (macOS: System Settings > Accessibility > Display > Reduce motion), so for those visitors the
   banners never moved. For them the banners now change without the sliding animation
   (Bootstrap's own reduced-motion CSS), which keeps the setting honoured. */
import { patch } from "@web/core/utils/patch";
import { Interaction } from "@web/public/interaction";
import { CarouselSlider } from "@website/interactions/carousel/carousel_slider";

patch(CarouselSlider.prototype, {
    handleBsRide() {
        if (this.el.id === "pmHero") {
            return Interaction.INITIAL_VALUE;
        }
        return super.handleBsRide(...arguments);
    },
});
