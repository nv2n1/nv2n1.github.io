---
title: "Curses::UI::Label(3)"
name: "curses-ui-label"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-label/"
description: "Curses::UI::Label – Create and manipulate label widgets"
---

<p>Curses::UI::Label – Create and manipulate label widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Label
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $label = $win-&gt;add(
        'mylabel', 'Label',
        -text      =&gt; 'Hello, world!',
        -bold      =&gt; 1,
    );
    $label-&gt;draw;</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Label is a widget that shows a textstring. This textstring can be drawn using these special features: bold, dimmed, reverse, underlined, and blinking.</p>
<p>See exampes/demo-Curses::UI::Label in the distribution for a short demo.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-height</b> &lt; VALUE &gt; <p>If you do not define <b>-height</b>, the label will compute its needed height using the initial <b>-text</b>.</p> </li> <li><b>-text</b> &lt; TEXT &gt; <p>This will set the text on the label to TEXT.</p> </li> <li><b>-textalignment</b> &lt; VALUE &gt; <p>This option controls how the text should be aligned inside the label. VALUE can be 'left', 'middle' and 'right'. The default value for this option is 'left'.</p> </li> <li><b>-paddingspaces</b> &lt; BOOLEAN &gt; <p>This option controls if padding spaces should be added to the text if the text does not fill the complete width of the widget. The default value for BOOLEAN is false. An example use of this option is:</p>  <pre>    $win-&gt;add(
        'label', 'Label', 
        -width         =&gt; -1, 
        -paddingspaces =&gt; 1,
        -text          =&gt; 'A bit of text', 
    );
    </pre> <p>This will create a label that fills the complete width of your screen and which will be completely in reverse font (also the part that has no text on it). See the demo in the distribution (examples/demo-Curses::UI::Label) for a clear example of this)</p> </li> <li><b>-bold</b> &lt; BOOLEAN &gt; <p>If BOOLEAN is true, text on the label will be drawn in a bold font.</p> </li> <li><b>-dim</b> &lt; BOOLEAN &gt; <p>If BOOLEAN is true, text on the label will be drawn in a dim font.</p> </li> <li><b>-reverse</b> &lt; BOOLEAN &gt; <p>If BOOLEAN is true, text on the label will be drawn in a reverse font.</p> </li> <li><b>-underline</b> &lt; BOOLEAN &gt; <p>If BOOLEAN is true, text on the label will be drawn in an underlined font.</p> </li> <li><b>-blink</b> &lt; BOOLEAN &gt; <p>If BOOLEAN is option is true, text on the label will be drawn in a blinking font.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>intellidraw</b> ( )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>bold</b> ( BOOLEAN )</li> <li><b>dim</b> ( BOOLEAN )</li> <li><b>reverse</b> ( BOOLEAN )</li> <li><b>underline</b> ( BOOLEAN )</li> <li><b>blink</b> ( BOOLEAN ) <p>These methods can be used to control the font in which the text on the label is drawn, after creating the widget. The font option will be turned on for a true value of BOOLEAN.</p> </li> <li><b>textalignment</b> ( VALUE ) <p>Set the textalignment. VALUE can be 'left', 'middle' or 'right'.</p> </li> <li><b>text</b> ( [TEXT] ) <p>Without the TEXT argument, this method will return the current text of the widget. With a TEXT argument, the text on the widget will be set to TEXT.</p> </li> <li><b>get</b> ( ) <p>This will call the <b>text</b> method without any argument and thus it will return the current text of the label.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<p>Since a Label is a non-interacting widget, it does not have any bindings.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
