import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "utils.string.RandomLineControl",
    beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name === "ConditionalConcatenate") {
            const onNodeCreated = nodeType.prototype.onNodeCreated;
            const onConfigure = nodeType.prototype.onConfigure;

            function updateControls(node) {
                const randomLine = node.widgets.find(w => w.name === "random_line")?.value;
                const seedWidget = node.widgets.find(w => w.name === "seed");
                const controlAfterGenWidget = node.widgets.find(w => w.name === "control_after_generate");

                if (seedWidget) seedWidget.disabled = !randomLine;
                if (controlAfterGenWidget) controlAfterGenWidget.disabled = !randomLine;
            }

            nodeType.prototype.onNodeCreated = function () {
                if (onNodeCreated) onNodeCreated.apply(this, arguments);

                const randomWidget = this.widgets.find(w => w.name === "random_line");
                if (randomWidget) {
                    const origCallback = randomWidget.callback;
                    randomWidget.callback = (value) => {
                        if (origCallback) origCallback(value);
                        updateControls(this);
                    };
                }
            };

            nodeType.prototype.onConfigure = function () {
                if (onConfigure) onConfigure.apply(this, arguments);
                updateControls(this);
            };
        }
    }
});

