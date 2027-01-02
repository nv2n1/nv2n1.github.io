---
title: "Curses::UI::Progressbar(3)"
name: "curses-ui-progressbar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-progressbar/"
description: "Curses::UI::Progressbar – Create and manipulate progressbar widgets"
---

<p>Curses::UI::Progressbar – Create and manipulate progressbar widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Progressbar
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $progressbar = $win-&gt;add(
        'myprogressbar', 'Progressbar',
        -max       =&gt; 250,
        -pos       =&gt; 42,
    );
    $progressbar-&gt;draw;</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Progressbar is a widget that can be used to provide some sort of progress information to the user of your program. The progressbar looks like this:</p>

<pre> +------------------------------------------+
 |||||||||---------- 14% ------------------ |
 +------------------------------------------+
</pre>
<p>See exampes/demo-Curses::UI::Progressbar in the distribution for a short demo.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-min</b> &lt; VALUE &gt; <p>This opion sets the minimum value for the progress bar. Default is 0.</p> </li> <li><b>-max</b> &lt; VALUE &gt; <p>This opion sets the maximum value for the progress bar.</p> </li> <li><b>-pos</b> &lt; VALUE &gt; <p>This option sets the startposition for the progress bar.</p> </li> <li><b>-nopercentage</b> &lt; BOOLEAN &gt; <p>This option controls if a percentage indicator should be drawn in the widget. The default for the BOOLEAN value is false, so a percentage incdicator will be drawn.</p> </li> <li><b>-showvalue</b> &lt; BOOLEAN &gt; <p>If this option is set to a true value, the current position value will be drawn in the widget.</p> </li> <li><b>-nocenterline</b> &lt; BOOLEAN &gt; <p>This option controls if a horizontal line should be drawn in the widget. The default for the BOOLEAN value is false, so a horizontal line will be drawn.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>intellidraw</b> ( )</li> <li><b>focus</b> ( ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the current <b>-pos</b> value of the widget.</p> </li> <li><b>pos</b> ( VALUE ) <p>This method will set the <b>-pos</b> value of the widget to SCALAR.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<p>Since a Progressbar is a non-interacting widget, it does not have any bindings.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
