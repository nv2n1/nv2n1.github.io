---
title: "Curses::UI::Dialog::Error(3)"
name: "curses-ui-dialog-error"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-error/"
description: "Curses::UI::Dialog::Error – Create and manipulate error dialogs"
---

<p>Curses::UI::Dialog::Error – Create and manipulate error dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Basic
                            |
                            +----Curses::UI::Dialog::Error
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Error',
    -message   =&gt; 'The world has gone!'
    );
    $dialog-&gt;focus;
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    $cui-&gt;error(-message =&gt; 'The world has gone!');
    # or even:
    $cui-&gt;error('The world has gone!');</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Error is a basic error dialog. It is almost the same as Curses::UI::Dialog::Basic, except for the fact that a warning sign is drawn to the left of the message using ASCII &quot;art&quot;:</p>

<pre>       _
      / \
     / ! \
    /_____\
</pre>
<p>Since this class is very closely related to the basic dialog, see Curses::UI::Dialog::Basic for a description of the options and methods that you can use.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Dialog::Basic</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
