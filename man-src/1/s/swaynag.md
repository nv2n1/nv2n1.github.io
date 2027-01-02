---
title: "swaynag(1)"
name: "swaynag"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaynag/"
description: "swaynag – Show a warning or error message with buttons"
---

<p>swaynag – Show a warning or error message with buttons</p> <h2>SYNOPSIS</h2>
<pre><code>swaynag [options...]</code></pre><h2>OPTIONS</h2>
<p><b>-b, --button</b> &lt;text&gt; &lt;action&gt;</p>
<p>Create a button with the text <i>text</i> that executes <i>action</i> when pressed. If the environment variable <i>TERMINAL</i> is set, <i>action</i> will be run inside the terminal. Otherwise, it will fallback to running directly. Multiple buttons can be defined by providing the flag multiple times.</p>
<p><b>-B, --button-no-terminal</b> &lt;text&gt; &lt;action&gt;</p>
<p>Create a button with the text <i>text</i> that executes <i>action</i> when pressed. <i>action</i> will be run directly instead of in a terminal. Multiple buttons can be defined by providing the flag multiple times.</p>
<p><b>-z, --button-dismiss</b> &lt;text&gt; &lt;action&gt;</p>
<p>Create a button with the text <i>text</i> that executes <i>action</i> when pressed, and dismisses swaynag. If the environment variable <i>TERMINAL</i> is set, <i>action</i> will be run inside the terminal. Otherwise, it will fallback to running directly. Multiple buttons can be defined by providing the flag multiple times.</p>
<p><b>-Z, --button-dismiss-no-terminal</b> &lt;text&gt; &lt;action&gt;</p>
<p>Create a button with the text <i>text</i> that executes <i>action</i> when pressed, and dismisses swaynag. <i>action</i> will be run directly instead of in a terminal. Multiple buttons can be defined by providing the flag multiple times.</p>
<p><b>-c, --config</b> &lt;path&gt;</p>
<p>The config file to use. By default, the following paths are checked: <i>$HOME/.swaynag/config</i>, <i>$XDG_CONFIG_HOME/swaynag/config</i>, and <i>SYSCONFDIR/swaynag/config</i>. All flags aside from this one and <i>debug</i> are valid options in the configuration file using the format <i>long-option=value</i>. All leading dashes should be omitted and the equals sign is required. See swaynag(5) for more information.</p>
<p><b>-d, --debug</b></p>
<p>Enable debugging.</p>
<p><b>-e, --edge</b> top|bottom</p>
<p>Set the edge to use.</p>
<p><b>-y, --layer</b> overlay|top|bottom|background</p>
<p>Set the layer to use.</p>
<p><b>-f, --font</b> &lt;font&gt;</p>
<p>Set the font to use.</p>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-l, --detailed-message</b></p>
<p>Read a detailed message from stdin. A button to toggle details will be added. Details are shown in a scrollable multi-line text area.</p>
<p><b>-L, --detailed-button</b> &lt;text&gt;</p>
<p>Set the text for the button that toggles details. This has no effect if there is not a detailed message. The default is <i>Toggle details</i>.</p>
<p><b>-m, --message</b> &lt;msg&gt;</p>
<p>Set the message text.</p>
<p><b>-o, --output</b> &lt;output&gt;</p>
<p>Set the output to use. This should be the name of a <i>xdg_output</i>.</p>
<p><b>-s, --dismiss-button</b> &lt;text&gt;</p>
<p>Sets the text for the dismiss nagbar button. The default is <i>X</i>.</p>
<p><b>-t, --type</b> &lt;type&gt;</p>
<p>Set the message type. Two types are created by default <i>error</i> and <i>warning</i>. Custom types can be defined in the config file. See <i>--config</i> and swaynag(5) for details. Both of the default types can be overridden in the config file as well.</p>
<p><b>-v, --version</b></p>
<p>Show the version number and quit.</p> <h2>APPEARANCE OPTIONS</h2>
<p><b>--background</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the background.</p>
<p><b>--border</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the border.</p>
<p><b>--border-bottom</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the bottom border.</p>
<p><b>--button-background</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color for the background for buttons.</p>
<p><b>--text</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the text color.</p>
<p><b>--button-text</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the button text color.</p>
<p><b>--border-bottom-size</b> &lt;size&gt;</p>
<p>Set the thickness of the bottom border.</p>
<p><b>--message-padding</b> &lt;padding&gt;</p>
<p>Set the padding for the message.</p>
<p><b>--details-background</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color for the background for details.</p>
<p><b>--details-border-size</b> &lt;size&gt;</p>
<p>Set the thickness for the details border.</p>
<p><b>--button-border-size</b> &lt;size&gt;</p>
<p>Set the thickness for the button border.</p>
<p><b>--button-gap</b> &lt;gap&gt;</p>
<p>Set the size of the gap between buttons.</p>
<p><b>--button-dismiss-gap</b> &lt;gap&gt;</p>
<p>Set the size of the gap between the dismiss button and another button.</p>
<p><b>--button-margin-right</b> &lt;margin&gt;</p>
<p>Set the margin from the right of the dismiss button to edge.</p>
<p><b>--button-padding</b> &lt;padding&gt;</p>
<p>Set the padding for the button text.</p> <h2>SEE</h2>
<p>swaynag(5)</p>
