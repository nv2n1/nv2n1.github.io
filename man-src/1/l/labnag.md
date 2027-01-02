---
title: "labnag(1)"
name: "labnag"
section: "1"
letter: "l"
url: "/docs/linux/man/1-labnag/"
description: "labnag – Show dialog with message and buttons"
---

<p>labnag – Show dialog with message and buttons</p> <h2>SYNOPSIS</h2>
<pre><code>labnag [options...]</code></pre><h2>OPTIONS</h2>
<p><b>-B, --button</b> &lt;text&gt; [&lt;action&gt;]</p>
<p>Create a button with the text <i>text</i> that optionally executes <i>action</i> when pressed. Multiple buttons can be defined by providing the flag multiple times. Buttons will appear in the order they are provided from left to right.</p>
<p><b>-Z, --button-dismiss</b> &lt;text&gt; [&lt;action&gt;]</p>
<p>Create a button with the text <i>text</i> that optionally executes <i>action</i> when pressed, and dismisses labnag. Multiple buttons can be defined by providing the flag multiple times. Buttons will appear in the order they are provided from left to right.</p>
<p><b>-d, --debug</b></p>
<p>Enable debugging.</p>
<p><b>-e, --edge</b> top|bottom</p>
<p>Set the edge to use.</p>
<p><b>-y, --layer</b> overlay|top|bottom|background</p>
<p>Set the layer to use.</p>
<p><b>-k, --keyboard-focus none|exclusive|on-demand</b></p>
<p>Set the policy for keyboard focus.</p>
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
<p><b>-t, --timeout</b></p>
<p>Set duration to close dialog. Default is 5 seconds.</p>
<p><b>-x, --exclusive-zone</b></p>
<p>Use exclusive zone. Default is false.</p>
<p><b>-v, --version</b></p>
<p>Show the version number and quit.</p> <h2>APPEARANCE OPTIONS</h2>
<p><b>--background-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the background.</p>
<p><b>--button-border-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the button border.</p>
<p><b>--border-bottom-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the bottom border.</p>
<p><b>--button-background-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color for the background for buttons.</p>
<p><b>--text-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the text color.</p>
<p><b>--button-text-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the button text color.</p>
<p><b>--border-bottom-size</b> &lt;size&gt;</p>
<p>Set the thickness of the bottom border.</p>
<p><b>--message-padding</b> &lt;padding&gt;</p>
<p>Set the padding for the message.</p>
<p><b>--details-background-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color for the background for details.</p>
<p><b>--details-border-size</b> &lt;size&gt;</p>
<p>Set the thickness for the details border.</p>
<p><b>--details-border-color</b> &lt;RRGGBB[AA]&gt;</p>
<p>Set the color of the details border.</p>
<p><b>--details-margin</b> &lt;margin&gt;</p>
<p>Set the margin for the details.</p>
<p><b>--button-border-size</b> &lt;size&gt;</p>
<p>Set the thickness for the button border.</p>
<p><b>--button-gap</b> &lt;gap&gt;</p>
<p>Set the size of the gap between buttons.</p>
<p><b>--button-dismiss-gap</b> &lt;gap&gt;</p>
<p>Set the size of the gap between the dismiss button and another button.</p>
<p><b>--button-margin-right</b> &lt;margin&gt;</p>
<p>Set the margin from the right of the dismiss button to edge.</p>
<p><b>--button-padding</b> &lt;padding&gt;</p>
<p>Set the padding for the button text.</p> <h2>EXAMPLE</h2>
<p>This is a simple example of a <i>labnag</i> logout GUI.</p>
 <pre>#!/bin/sh
# logout with labnag
labnag \
 -f &quot;Hack Regular 10&quot;\
 -m &quot;Choose your logout option&quot;\
 -Z &quot;  Lock   &quot; &quot;gtklock -d&quot;\
 -Z &quot; Logout  &quot; &quot;labwc -e&quot;\
 -Z &quot;Shutdown &quot; &quot;systemctl poweroff&quot;\
 -Z &quot; Reboot  &quot; &quot;systemctl reboot&quot;\
 -Z &quot;Hibernate&quot; &quot;systemctl hibernate&quot;\
 -Z &quot; Suspend &quot; &quot;systemctl suspend&quot;\
 -Z &quot; Cancel  &quot;\
 --background-color 00ffff\
 --button-background-color 00ffff\
 --button-border-color 00ccccaa\
 --text-color 000000\
 --button-text-color 000000\
 --button-gap 8\
 --button-margin-right 0\
 --button-padding 5\
 --button-border-size 2\
 -t 60</pre>
