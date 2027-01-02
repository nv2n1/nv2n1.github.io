---
title: "waybar-styles(5)"
name: "waybar-styles"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-styles/"
description: "waybar-styles – using stylesheets for waybar"
---

<p>waybar-styles – using stylesheets for waybar</p> <h2>DESCRIPTION</h2>
<p>Waybar uses Cascading Style Sheets (CSS) to configure its appearance.</p>
<p>It uses the first file found in this search order:</p>

<ul> <li><b>$XDG_CONFIG_HOME/waybar/style.css</b></li> <li><b>~/.config/waybar/style.css</b></li> <li><b>~/waybar/style.css</b></li> <li><b>/etc/xdg/waybar/style.css</b></li> <li><b>/etc/xdg/waybar/style.css</b></li>
</ul> <h2>EXAMPLE</h2>
<p>An example user-controlled stylesheet that just changes the color of the clock to be green on black, while keeping the rest of the system config the same would be:</p>
 <pre>@import url(&quot;file:///etc/xdg/waybar/style.css&quot;)
#clock {
  background: #000000;
  color: #00ff00;
}</pre> <h3>Hover-effect</h3>
<p>You can apply special styling to any module for when the cursor hovers it.</p>
 <pre>#clock:hover {
  background-color: #ffffff;
}</pre> <h3>Setting cursor style</h3>
<p>Most, if not all, module types support setting the `cursor` option. This is configured in your `config.jsonc`. If set to `false`, when hovering the module a &quot;pointer&quot;(as commonly known from web CSS styling `cursor: pointer`) style cursor will not be shown. Default behavior is to indicate an interaction event is available.</p>
<p>There are more cursor types to choose from by setting the `cursor` option to a number, see Gdk3 official docs for all possible cursor types: https://docs.gtk.org/gdk3/enum.CursorType.html. However, note that not all cursor options listed may be available on your system. If you attempt to use a cursor which is not available, the application will crash.</p>
<p>Example of disabling pointer(`Gdk::Hand2`) cursor type on a custom module:</p>
 <pre>&quot;custom/my-custom-module&quot;: {
    ...
    &quot;cursor&quot;: false,
}</pre> <p>Example of setting cursor type to `Gdk::Boat`(according to https://docs.gtk.org/gdk3/enum.CursorType.html#boat):</p>
 <pre>&quot;custom/my-custom-module&quot;: {
    ...
    &quot;cursor&quot;: 8,
}</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>waybar(5)</b></dd>
</dl>
