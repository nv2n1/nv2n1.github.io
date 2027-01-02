---
title: "Curses::UI::Radiobuttonbox(3)"
name: "curses-ui-radiobuttonbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-radiobuttonbox/"
description: "Curses::UI::Radiobuttonbox – Create and manipulate radiobuttonbox widgets"
---

<p>Curses::UI::Radiobuttonbox – Create and manipulate radiobuttonbox widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
 Curses::UI::Searchable
    |
    +----Curses::UI::Listbox
            |
            +----Curses::UI::Radiobuttonbox
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $radiobuttonbox = $win-&gt;add(
        'myradiobuttonbox', 'Radiobuttonbox',
        -values    =&gt; [1, 2, 3],
        -labels    =&gt; { 1 =&gt; 'One', 
                        2 =&gt; 'Two', 
                        3 =&gt; 'Three' },
    );
    $radiobuttonbox-&gt;focus();
    my $selected = $radiobuttonbox-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Radiobuttonbox is a widget that can be used to create a radiobutton listbox. Only one value can be selected at a time. This kind of listbox looks somewhat like this:</p>

<pre> +----------+
 |&lt; &gt; One   |
 |&lt;o&gt; Two   |
 |&lt; &gt; Three |
 +----------+
</pre>
<p>A Radiobuttonbox is derived from Curses::UI::Listbox. The only special thing about this class is that the <b>-radio</b> option is forced to a true value. So for the usage of Curses::UI::Radiobuttonbox see Curses::UI::Listbox).</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Listbox,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
