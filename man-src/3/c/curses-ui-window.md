---
title: "Curses::UI::Window(3)"
name: "curses-ui-window"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-window/"
description: "Curses::UI::Window – Create and manipulate Window widgets"
---

<p>Curses::UI::Window – Create and manipulate Window widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container   
            |
            +----Curses::UI::Window
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add(
        'window_id', 'Window',
        %options,
    );</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Window is a window widget. It can be added to a Curses::UI instance. After that the window can be filled with other widgets to create an application window. For information on how to fill the window with widgets, see Curses::UI::Container.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-centered</b> &lt; BOOLEAN &gt; <p>A window can automatically be drawn in the center of the screen. To enable this option use a true value and to disable it use a false value. The default is not to center a window. Example:</p>  <pre>    $cui-&gt;add('mywindow', 'Window', -centered =&gt; 1);
    </pre> </dd>
</dl> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF )</li> <li><b>intellidraw</b> ( ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>modalfocus</b> ( ) <p>If this method is called, the window will get modal focus. This means that all events will be sent to this window. By calling the <b>loose_focus</b> method, the window will loose its focus.</p> </li> <li><b>loose_focus</b> ( ) <p>This method will have the window loose its focus (using this method you can also let a modal focused window loose its focus).</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Widget</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
