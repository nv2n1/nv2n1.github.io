---
title: "Text::SimpleTable::AutoWidth(3)"
name: "text-simpletable-autowidth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-simpletable-autowidth/"
description: "Text::SimpleTable::AutoWidth – Text::SimpleTable::AutoWidth - Simple eyecandy ASCII tables with auto-width selection"
---

<p>Text::SimpleTable::AutoWidth – Text::SimpleTable::AutoWidth - Simple eyecandy ASCII tables with auto-width selection</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::SimpleTable::AutoWidth;
    my $t1 = Text::SimpleTable::AutoWidth-&gt;new();
    $t1-&gt;row( 'foobarbaz', 'yadayadayada' );
    print $t1-&gt;draw;
    .-----------+--------------.
    | foobarbaz | yadayadayada |
    '-----------+--------------'
    my $t2 = Text::SimpleTable::AutoWidth-&gt;new();
    $t2-&gt;captions( 'Foo', 'Bar' );
    $t2-&gt;row( 'foobarbaz', 'yadayadayada' );
    $t2-&gt;row( 'barbarbarbarbar', 'yada' );
    print $t2-&gt;draw;
    .-----------------+--------------.
    | Foo             | Bar          |
    +-----------------+--------------+
    | foobarbaz       | yadayadayada |
    | barbarbarbarbar | yada         |
    '-----------------+--------------'</code></pre><h2>DESCRIPTION</h2>
<p>Simple eyecandy ASCII tables with auto-selection columns width, as seen in Catalyst.</p> <h2>METHODS</h2> <h3>new(@attrs)</h3>
<p>Inherited constructor from Moo. You can set following attributes:</p>
<p><i>fixed_width</i></p>
<p>Set fixed width for resulting table. By default it's 0, that's mean &quot;don't fix width&quot;, so width of result table will depend on input data.</p>
<p>Be warned, that fixed_width will include not only width of your data, but also all surronding characters, like spaces across values, table drawings (like '|') and hyphen (if wrapping is needed).</p>
<p><i>max_width</i></p>
<p>Set maximum width for resulting table. By default it's 0, that's mean &quot;use default value&quot;. Default value is stored in $Text::SimpleTable::AutoWidth::WIDTH_LIMIT, and can be changed at any moment. Default value for WIDTH_LIMIT is 200.</p>
<p>Be warned, that max_width will include not only width of your data, but also all surronding characters, like spaces across values, table drawings (like '|') and hyphen (if wrapping is needed).</p>
<p>NB: if you set fixed_width and max_width at same time, then you'll get table with fixed width, but not wider than max_width characters.</p>
<p><i>captions</i></p>
<p>ArrayRef[Str] for captions in resulting table.</p>
<p><i>rows</i></p>
<p>ArrayRef[ArrayRef[Str]] for values in each row. You can use next method to add individual rows into table.</p> <h3>row(@texts)</h3>
<p>Add new row to table. Return $self, so you can write something like this:</p>

<pre>    print Text::SimpleTable::AutoWidth
        -&gt;new( max_width =&gt; 55, captions =&gt; [qw/ Name Age /] )
        -&gt;row( 'Mother', 59 )
        -&gt;row( 'Dad', 58 )
        -&gt;row( 'me', 32 )
        -&gt;draw();
</pre> <h3><b>draw()</b></h3>
<p>Draw table. Really, just calculate column width, and then call Text::SimpleTable-&gt;<b>draw()</b>.</p> <h2>GIT REPOSITORY</h2>
<p>git clone git://github.com/cub-uanic/Text-SimpleTable-AutoWidth.git</p> <h2>SEE ALSO</h2>
<p>Text::SimpleTable, Moo, Catalyst</p> <h2>AUTHOR</h2>
<p>Oleg Kostyuk, &quot;&lt;cub#cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright by Oleg Kostyuk.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p> <h2>AUTHOR</h2>
<p>Oleg Kostyuk &lt;cub.uanic@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Oleg Kostyuk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
