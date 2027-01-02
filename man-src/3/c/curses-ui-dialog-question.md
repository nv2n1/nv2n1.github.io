---
title: "Curses::UI::Dialog::Question(3)"
name: "curses-ui-dialog-question"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-question/"
description: "Curses::UI::Dialog::Question – Pose a simple question to the user"
---

<p>Curses::UI::Dialog::Question – Pose a simple question to the user</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Question
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Question',
        -question   =&gt; 'How super awesome are you?'
    );
    $dialog-&gt;modalfocus;
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    my $value = $cui-&gt;question(-question =&gt; 'How super awesome are you?');
    # or even
    my $awesomeness = $cui-&gt;question('How super awesome are you?');</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Question is a basic question dialog. This type of dialog has a message on it, a TextEntry answer box, and one or more buttons. It can be used to have a user enter some answer in response to a question.</p>
<p>See exampes/demo-widgets in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-question</b> &lt; TEXT &gt; <p>This option sets the question to show to TEXT. The text may contain newline (\n) characters.</p> </li> <li><b>-buttons</b> &lt; ARRAYREF &gt;</li> <li><b>-selected</b> &lt; INDEX &gt;</li> <li><b>-buttonalignment</b> &lt; VALUE &gt; <p>These options sets the buttons that have to be used. For an explanation of these options, see the Curses::UI::Buttonbox documentation.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( HASH )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will call <b>get</b> on the TextEntry object of the dialog and return its returnvalue. See Curses::UI::TextEntry for more information on this. If the cancel button was pressed, the return value will be undef.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Buttonbox</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2004 Luke Closs &lt;lukec@activestate.com&gt;. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
