---
title: "Curses::UI::Dialog::Progress(3)"
name: "curses-ui-dialog-progress"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-progress/"
description: "Curses::UI::Dialog::Progress – Create and manipulate progress dialogs"
---

<p>Curses::UI::Dialog::Progress – Create and manipulate progress dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Progress
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Progress',
    -max       =&gt; 100,
        -message   =&gt; 'Some message',
    );
    $dialog-&gt;pos(10);
    $dialog-&gt;message('Some other message');
    $dialog-&gt;draw();
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    $cui-&gt;progress(
    -max       =&gt; 100,
        -message   =&gt; 'Some message',
    );
    $cui-&gt;setprogress(10, 'Some other message');
    $cui-&gt;noprogress;</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Progress is not really a dialog, since the user has no way of interacting with it. It is merely a way of presenting progress information to the user of your program.</p>
<p>See exampes/demo-Curses::UI::Dialog::Progress in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-message</b> &lt; TEXT &gt; <p>This option sets the initial message to show to TEXT. This message is displayed using a Curses::UI::Label, so it can not contain any newline (\n) characters.</p> </li> <li><b>-nomessage</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, the dialog window will not contain a message label. By default <b>-nomessage</b> has a false value.</p> </li> <li><b>-min</b> &lt; VALUE &gt;</li> <li><b>-max</b> &lt; VALUE &gt;</li> <li><b>-pos</b> &lt; VALUE &gt;</li> <li><b>-nopercentage</b> &lt; BOOLEAN &gt;</li> <li><b>-nocenterline</b> &lt; BOOLEAN &gt; <p>These options control the progressbar of the dialog. For an explanation of these options, see Curses::UI::Progressbar.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>pos</b> ( VALUE ) <p>This method will update the position of the progressbar to SCALAR. You will have to call the <b>draw</b> method to see the changes.</p> </li> <li><b>message</b> ( TEXT ) <p>This method will update the message of the progress dialog to TEXT. You will have to call the <b>draw</b> method to see the changes.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Progressbar</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
