---
title: "waybar-tray(5)"
name: "waybar-tray"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-tray/"
description: "waybar – tray module"
---

<p>waybar – tray module</p> <h2>DESCRIPTION</h2>
<p><i>WARNING</i> <b>tray</b> is still in beta. There may be bugs. Breaking changes may occur.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>tray</b></p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> Defines the size of the tray icons.</p>
<p><b>show-passive-items</b>: <br/> typeof: bool <br/> default: false <br/> Defines visibility of the tray icons with <b>Passive</b> status.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>spacing</b>: <br/> typeof: integer <br/> Defines the spacing between the tray icons.</p>
<p><b>reverse-direction</b>: <br/> typeof: bool <br/> Defines if new app icons should be added in a reverse order</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLES</h2> <pre>&quot;tray&quot;: {
	&quot;icon-size&quot;: 21,
	&quot;spacing&quot;: 10,
  &quot;icons&quot;: {
    &quot;blueman&quot;: &quot;bluetooth&quot;,
    &quot;TelegramDesktop&quot;: &quot;$HOME/.local/share/icons/hicolor/16x16/apps/telegram.png&quot;
  }
}
</pre> <h2>STYLE</h2>
<ul> <li><b>#tray</b></li> <li><b>#tray &gt; .passive</b></li> <li><b>#tray &gt; .active</b></li> <li><b>#tray &gt; .needs-attention</b></li>
</ul>
