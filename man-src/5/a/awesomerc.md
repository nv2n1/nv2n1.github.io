---
title: "awesomerc(5)"
name: "awesomerc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-awesomerc/"
description: "awesomerc – Configuration file for the awesome window manager"
---

<p>awesomerc – Configuration file for the awesome window manager</p> <h2>SYNOPSIS</h2>
<p>awesome looks for a configuration file in this order:</p><p>•$XDG_CONFIG_HOME/awesome/rc.lua</p><p>•$HOME/.config/awesome/rc.lua</p><p>•$XDG_CONFIG_DIRS/awesome/rc.lua</p><h2>DESCRIPTION</h2>
<p>The <b>rc.lua</b> file contains configuration information for <b>awesome</b>. It can be used to configure the behavior and look of awesome in a variety of ways. It can be assimilated as a Lua program/script run at startup by <b>awesome</b>. Therefore, it should use the awesome Lua API described in the API section. This file is read at startup.</p> <h2>AWESOME LUA API</h2>
<p>Documentation for the Lua API can be found in the luadoc directory.</p> <h2>COLORS FORMAT</h2>
<p>The color format in <b>awesome</b> is either a standard X color name (blue, darkblue, lightred, etc) or a hexadecimal formatted color (#rrggbb or #rrggbbaa). By using the hexadecimal format, you can also specify an alpha channel: that means that #00ff00 will draw pure green, but #00ff00aa will set the alpha channel to ‘aa’ and will blend the green with the color under it.</p> <h2>TEXT FORMAT</h2>
<p>You can use Pango markup in a text string. This allows formatting the text rendered inside widgets. Pango markup documentation can be found in the Pango documentation at <i></i> &lt;http://library.gnome.org/devel/pango/stable/PangoMarkupFormat.html&gt;.</p>
<p>A Pango markup example: &lt;span weight=&quot;bold&quot; foreground=&quot;#336699&quot;&gt;...&lt;/span&gt;.</p> <h2>SEE ALSO</h2>
<p>awesome(1) awesome-client(1)</p> <h2>AUTHORS</h2>
<p>Written by Julien Danjou <i></i> &lt;julien@danjou.info&gt;.</p> <h2>WWW</h2>
<p><i></i> &lt;https://awesomewm.org&gt;</p>
