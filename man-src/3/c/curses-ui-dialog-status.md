---
title: "Curses::UI::Dialog::Status(3)"
name: "curses-ui-dialog-status"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-status/"
description: "Curses::UI::Dialog::Status – Create and manipulate status dialogs"
---

<p>Curses::UI::Dialog::Status – Create and manipulate status dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Status
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Status',
    -message   =&gt; 'Hello, world!',
    );
    $dialog-&gt;draw();
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    $cui-&gt;status( -message =&gt; 'Some message' );
    # or even:
    $cui-&gt;status( 'Some message' );
    $cui-&gt;nostatus;</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Status is not really a dialog, since the user has no way of interacting with it. It is merely a way of presenting status information to the user of your program.</p>
<p>See exampes/demo-Curses::UI::Dialog::Status in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-message</b> &lt; TEXT &gt; <p>This option sets the initial message to show to TEXT.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>message</b> ( TEXT ) <p>This method will update the message of the status dialog to TEXT. For this update to show, you will have to call the <b>draw</b> method of the progress dialog.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
