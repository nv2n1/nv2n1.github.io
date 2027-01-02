---
title: "Curses::UI::TextEntry(3)"
name: "curses-ui-textentry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-textentry/"
description: "Curses::UI::TextEntry – Create and manipulate textentry widgets"
---

<p>Curses::UI::TextEntry – Create and manipulate textentry widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
 Curses::UI::Searchable
    |
    +----Curses::UI::TextEditor
            |
            +----Curses::UI::TextEntry
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $textentry = $win-&gt;add(
        'mytextentry', 'TextEntry'
    );
    $textentry-&gt;focus();
    my $text = $textentry-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::TextEntry is a widget that can be used to create a textentry widget. This class is derived from Curses::UI::TextEditor. The only special thing about this class is that the <b>-singleline</b> option is forced to a true value. So for the usage of Curses::UI::TextEntry see Curses::UI::TextEditor.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::TextEditor,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
