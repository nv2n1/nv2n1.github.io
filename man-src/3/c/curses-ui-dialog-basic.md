---
title: "Curses::UI::Dialog::Basic(3)"
name: "curses-ui-dialog-basic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-basic/"
description: "Curses::UI::Dialog::Basic – Create and manipulate basic dialogs"
---

<p>Curses::UI::Dialog::Basic – Create and manipulate basic dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
            |
            +----Curses::UI::Dialog::Basic
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Basic',
    -message   =&gt; 'Hello, world!'
    );
    $dialog-&gt;focus;
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    my $buttonvalue = $cui-&gt;dialog(-message =&gt; 'Hello, world!');
    # or even
    $cui-&gt;dialog('Hello, world!');</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Basic is a basic dialog. This type of dialog has a message on it and one or more buttons. It can be used to show a message to the user of your program (&quot;The thingy has been updated&quot;) or to get some kind of confirmation from the user (&quot;Are you sure you want to update the thingy?&quot;).</p>
<p>See exampes/demo-Curses::UI::Dialog::Basic in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-message</b> &lt; TEXT &gt; <p>This option sets the message to show to TEXT. The text may contain newline (\n) characters.</p> </li> <li><b>-buttons</b> &lt; ARRAYREF &gt;</li> <li><b>-selected</b> &lt; INDEX &gt;</li> <li><b>-buttonalignment</b> &lt; VALUE &gt; <p>These options sets the buttons that have to be used. For an explanation of these options, see the Curses::UI::Buttonbox documentation.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( HASH )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will call <b>get</b> on the buttons object of the dialog and return its returnvalue. See Curses::UI::Buttonbox for more information on this.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Buttonbox</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
