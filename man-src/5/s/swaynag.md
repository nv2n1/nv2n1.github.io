---
title: "swaynag(5)"
name: "swaynag"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swaynag/"
description: "swaynag – swaynag configuration file"
---

<p>swaynag – swaynag configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.swaynag/config, $XDG_CONFIG_HOME/swaynag/config, SYSCONFDIR/swaynag/config</code></pre><h2>CONFIG FILE</h2>
<p>At the top of the config file, <i>swaynag</i> options can be set using the format <i>long-option=value</i>. These will be used as default values if <i>swaynag</i> is not given the option. This can be useful for setting a preferred font, output, and edge.</p>
<p>Below the options, custom types may be defined. To define a type, use the following format:</p>
 <pre>[name-of-type]
option=value</pre> <p>All colors may be given in the form <i>RRGGBB</i> or <i>RRGGBBAA</i>. The following colors can be set:</p>
<p><b>background=&lt;color&gt;</b></p>
<p>The background color for <i>swaynag</i>.</p>
<p><b>border=&lt;color&gt;</b></p>
<p>The color to use for borders of buttons.</p>
<p><b>border-bottom=&lt;color&gt;</b></p>
<p>The color of the border line at the bottom of <i>swaynag</i>.</p>
<p><b>button-background=&lt;color&gt;</b></p>
<p>The background color for the buttons.</p>
<p><b>text=&lt;color&gt;</b></p>
<p>The color of the text.</p>
<p><b>button-text=&lt;color&gt;</b></p>
<p>The color of the button text.</p>
<p>The following sizing options can also be set:</p>
<p><b>border-bottom-size=&lt;size&gt;</b></p>
<p>Set the thickness of the bottom border.</p>
<p><b>message-padding=&lt;padding&gt;</b></p>
<p>Set the padding for the message.</p>
<p><b>details-background=&lt;color&gt;</b></p>
<p>The background color for the details.</p>
<p><b>details-border-size=&lt;size&gt;</b></p>
<p>Set the thickness for the details border.</p>
<p><b>button-border-size=&lt;size&gt;</b></p>
<p>Set the thickness for the button border.</p>
<p><b>button-gap=&lt;gap&gt;</b></p>
<p>Set the size of the gap between buttons.</p>
<p><b>button-dismiss-gap=&lt;gap&gt;</b></p>
<p>Set the size of the gap between the dismiss button and another button.</p>
<p><b>button-margin-right=&lt;margin&gt;</b></p>
<p>Set the margin from the right of the dismiss button to edge.</p>
<p><b>button-padding=&lt;padding&gt;</b></p>
<p>Set the padding for the button text.</p>
<p>Additionally, the following options can be assigned a default per-type:</p>
<p><b>edge=top|bottom</b></p>
<p>Set the edge to use.</p>
<p><b>layer=overlay|top|bottom|background</b></p>
<p>Set the layer to use.</p>
<p><b>font=&lt;font&gt;</b></p>
<p>Set the font to use.</p>
<p><b>output=&lt;output&gt;</b></p>
<p>Set the output to use. This should be the name of a <i>xdg_output</i>.</p> <h2>EXAMPLE</h2> <pre>font=Monospace 12
edge=bottom
[green]
edge=top
background=00AA00
border=006600
border-bottom=004400
text=FFFFFF
button-background=00CC00
message-padding=10</pre> <h2>SEE</h2>
<p>swaynag(1)</p>
