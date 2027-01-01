---
title: "App::KGB::Painter(3)"
name: "app-kgb-painter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-painter/"
description: "App::KGB::Painter – add color to KGB notifications"
---

<p>App::KGB::Painter -- add color to KGB notifications</p> <h2>DESCRIPTION</h2>
<p><b>App::KGB::Painter</b> is a simple class encapsulating coloring of KGB messages.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $p = App::KGB::Painter-&gt;new({ color_codes =&gt; { ... }, item_colors =&gt; { ... } } );
</pre>
<p><b>color_codes</b> is a hash with the special symbols interpreted as coloring commands by IRC clients.</p>
<p><b>item_colors</b> is another hash describing what colors to apply to different parts of the messages.</p> <h2>METHODS</h2>
<dl> 
<dt><b>colorize</b> <i>category</i> <i>text</i></dt> 
<dd>Applies the colors of the style <i>category</i> to the given <i>text</i>.</dd> 
<dt><b>colorize_change</b> <i>change</i></dt> 
<dd>Given a change, applies colors to its files depending on the type of the change -- update, addition, deletion or property change.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2013, 2018, Damyan Ivanov dmn@debian.org.</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
