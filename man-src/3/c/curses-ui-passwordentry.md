---
title: "Curses::UI::PasswordEntry(3)"
name: "curses-ui-passwordentry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-passwordentry/"
description: "Curses::UI::PasswordEntry – Create and manipulate passwordentry widgets"
---

<p>Curses::UI::PasswordEntry – Create and manipulate passwordentry widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
 Curses::UI::Searchable 
    |
    +----Curses::UI::TextEditor
            |
            +----Curses::UI::TextEntry
                    |
                    +----Curses::UI::PasswordEntry
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $passwordentry = $win-&gt;add( 
        'mypasswordentry', 'PasswordEntry'
    );
    $passwordentry-&gt;focus();
    my $password = $passwordentry-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::PasswordEntry is a widget that can be used to create a passwordentry widget. This class is derived from Curses::UI::TextEntry. The only special thing about this class is that the <b>-password</b> option is forced to '*'. So for the usage of Curses::UI::PasswordEntry see Curses::UI::TextEntry.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::TextEntry,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
