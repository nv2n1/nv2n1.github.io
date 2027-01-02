---
title: "Curses::UI::TextViewer(3)"
name: "curses-ui-textviewer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-textviewer/"
description: "Curses::UI::TextViewer – Create and manipulate textviewer widgets"
---

<p>Curses::UI::TextViewer – Create and manipulate textviewer widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
 Curses::UI::Searchable
    |
    +----Curses::UI::TextEditor
            |
            +----Curses::UI::TextViewer
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $textviewer = $win-&gt;add( 
        'mytextviewer', 'TextViewer',
    -text =&gt; "Hello, world!\n"
               . "Goodbye, world!"
    );
    $textviewer-&gt;focus();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::TextViewer is a widget that can be used to create a textviewer widget. This class is derived from Curses::UI::TextEditor. The only special thing about this class is that the <b>-readonly</b> option is forced to a true value. So for the usage of Curses::UI::TextViewer see Curses::UI::TextEditor.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::TextEditor,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
