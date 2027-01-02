---
title: "Curses::UI::Color(3)"
name: "curses-ui-color"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-color/"
description: "Curses::UI::Color – Color support module"
---

<p>Curses::UI::Color – Color support module</p> <h2>WARNING</h2>
<p>This is a development version. As I do not expect to change the interface during this time it may happen that the color behaviour (e.g. to what extend color is drawn in a window) may change or even the colors themselves. If you want something stable, use -color_support =&gt; 0 , but you won't get those fency colors then :-)</p> <h2>DESCRIPTION</h2>
<p>This module provides all functions related to color support in Curses::UI. The color support was implemented without disturbing old applications, they will look as they used to do. Only if you enable color support explicitly and it is available on your terminal the color functions will have an effect.</p> <h2>SYNOPSIS</h2>
<pre><code>my $cui = new Curses::UI(-color_support =&gt; 1,
-clear_on_exit =&gt; 0);
my $mainw = $cui-&gt;add('screen', 'Window');
$mainw-&gt;add('l','Label', -bg =&gt; "white",
-fg =&gt; "blue",
-text =&gt; "Colored Label");</code></pre><h2>METHODS</h2>
<ul> <li><b>new</b> (-default-colors =&gt; BOOLEAN) <p>Creates a new Curses::UI::Color object, the option default colors define if the use_default_colors function of Curses is used. See Curses for that.</p> </li> <li><b>get_colors</b> ( ) <p>Returns all in this object defined colors as an array</p> </li> <li><b>colors</b> ( ) <p>Is true if color support is enabled.</p> </li> <li><b>define_color</b> ( NAME, R, G, B ) <p>This function defines a new color in the Color object. The RGB values can be between 0 and 1000. Existing colors can be redefined.</p> </li>
</ul> <h2>USAGE</h2>
<p>Curses::UI has 7 predefined colors: <br/> black <br/> red <br/> green <br/> yellow <br/> blue <br/> magenta <br/> cyan <br/> white</p>
<p>Curses::UI with color support also defines some new options:</p>

<pre>     -fg  -bg for general foreground and background color.
    -tfg -tbg for widget title fg and bg color
    -bfg -bbg for widget border fg and bg color
    -sfg -sbg for scrollbar fg and bg color
</pre>
<p>Every widget has has a runtime setter: <br/> set_color_fg ( COLOR ) <br/> set_colof_bg ( COLOR ) <br/> set_color_tfg ( COLOR ) <br/> set_colof_tbg ( COLOR ) <br/> set_color_bfg ( COLOR ) <br/> set_colof_bbg ( COLOR ) <br/> set_color_sfg ( COLOR ) <br/> set_colof_sbg ( COLOR )</p>
<p>Mostly every widget has a -fg and -bg option to set the foreground and background color using the above color names. Own colors can be defined using the <b>define_color</b> method. Every widget that supports color by now has also two functions <b>set_color_fg</b> and <b>set_color_bg</b> to set or change the color at runtime. Widgets with borders and scrollbars can use -bfg and -bbg to set the foreground and background color of the border or the -sfg and -sbg option to set the colors of the scrollbar. Widgets with titles can set the -tfg and -tbg option to define the title foreground and background color.</p>
<p>Check also the examples/color_editor for seeing what is possible at the moment.</p> <h2>SEE ALSO</h2>
<p>Curses::UI</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003 Marcus Thiesen. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
