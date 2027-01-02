---
title: "Curses::UI::Dialog::Calendar(3)"
name: "curses-ui-dialog-calendar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-calendar/"
description: "Curses::UI::Dialog::Calendar – Create and manipulate calendar dialogs"
---

<p>Curses::UI::Dialog::Calendar – Create and manipulate calendar dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Calendar
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Calendar'
    );
    $dialog-&gt;modalfocus;
    $win-&gt;delete('mydialog');
    my $date = $dialog-&gt;get();
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    $date = $cui-&gt;calendardialog();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Calendar is a calendar dialog. This type of dialog can be used to select a date.</p>
<p>See exampes/demo-widgets in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-date</b> &lt; DATE &gt; <p>Set the date to start with to DATE. If -date is not defined, today will be used as the startdate.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( )</li> <li><b>modalfocus</b> ( ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the date that was selected or undef if no date was selected.</p> </li>
</ul> <h2>SPECIAL BINDINGS</h2>
<dl> 
<dt>•</dt> 
<dd><b>escape</b> <p>This will invoke the cancel button, so the calendar dialog returns without selecting any date.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Buttonbox</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
