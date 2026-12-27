---
title: "Term::Table(3)"
name: "term-table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-table/"
description: "Term::Table – Format a header and rows into a table"
---

<p>Term::Table – Format a header and rows into a table</p> <h2>DESCRIPTION</h2>
<p>This is used by some failing tests to provide diagnostics about what has gone wrong. This module is able to format rows of data into tables.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::Table;
    my $table = Term::Table-&gt;new(
        max_width      =&gt; 80,    # Defaults to terminal size
        pad            =&gt; 4,     # Extra padding between table and max-width (defaults to 4)
        allow_overflow =&gt; 0,     # Default is 0, when off an exception will be thrown if the table is too big
        collapse       =&gt; 1,     # Do not show empty columns
        header =&gt; ['name', 'age', 'hair color'],
        rows   =&gt; [
            ['Fred Flintstone',  2000000, 'black'],
            ['Wilma Flintstone', 1999995, 'red'],
            ...
        ],
    );
    say $_ for $table-&gt;render;</code></pre><p>This prints a table like this:</p><pre><code>    +------------------+---------+------------+
    | name             | age     | hair color |
    +------------------+---------+------------+
    | Fred Flintstone  | 2000000 | black      |
    | Wilma Flintstone | 1999995 | red        |
    | ...              | ...     | ...        |
    +------------------+---------+------------+</code></pre><h2>INTERFACE</h2>
<pre>    use Term::Table;
    my $table = Term::Table-&gt;new(...);
</pre> <h3>OPTIONS</h3>
<dl> 
<dt>header =&gt; [ ... ]</dt> 
<dd>If you want a header specify it here. This takes an arrayref with each columns heading.</dd> 
<dt>rows =&gt; [ [...], [...], ... ]</dt> 
<dd>This should be an arrayref containing an arrayref per row.</dd> 
<dt>collapse =&gt; $bool</dt> 
<dd>Use this if you want to hide empty columns, that is any column that has no data in any row. Having a header for the column will not effect collapse.</dd> 
<dt>max_width =&gt; $num</dt> 
<dd>Set the maximum width of the table, the table may not be this big, but it will be no bigger. If none is specified it will attempt to find the width of your terminal and use that, otherwise it falls back to the terminal width or 80.</dd> 
<dt>pad =&gt; $num</dt> 
<dd>Defaults to 4, extra padding for row width calculations. Default is for legacy support. Set this to 0 to turn padding off.</dd> 
<dt>allow_overflow =&gt; $bool</dt> 
<dd>Defaults to 0. If this is off then an exception will be thrown if the table cannot be made to fit inside the max-width. If this is set to 1 then the table will be rendered anyway, larger than max-width, if it is not possible to stay within the max-width. In other words this turns max-width from a hard-limit to a soft recommendation.</dd> 
<dt>sanitize =&gt; $bool</dt> 
<dd>This will sanitize all the data in the table such that newlines, control characters, and all whitespace except for ASCII 20 ' ' are replaced with escape sequences. This prevents newlines, tabs, and similar whitespace from disrupting the table. <p><b>Note:</b> newlines are marked as &quot;\n&quot;, but a newline is also inserted into the data so that it typically displays in a way that is useful to humans.</p> <p>Example:</p>  <pre>    my $field = &quot;foo\nbar\nbaz\n&quot;;
    print join &quot;\n&quot; =&gt; table(
        sanitize =&gt; 1,
        rows =&gt; [
            [$field,      'col2'     ],
            ['row2 col1', 'row2 col2']
        ]
    );
    </pre> <p>Prints:</p>  <pre>    +-----------------+-----------+
    | foo\n           | col2      |
    | bar\n           |           |
    | baz\n           |           |
    |                 |           |
    | row2 col1       | row2 col2 |
    +-----------------+-----------+
    </pre> <p>So it marks the newlines by inserting the escape sequence, but it also shows the data across as many lines as it would normally display.</p> </dd> 
<dt>mark_tail =&gt; $bool</dt> 
<dd>This will replace the last whitespace character of any trailing whitespace with its escape sequence. This makes it easier to notice trailing whitespace when comparing values.</dd> 
<dt>show_header =&gt; $bool</dt> 
<dd>Set this to false to hide the header. This defaults to true if the header is set, false if no header is provided.</dd> 
<dt>auto_columns =&gt; $bool</dt> 
<dd>Set this to true to automatically add columns that are not named in the header. This defaults to false if a header is provided, and defaults to true when there is no header.</dd> 
<dt>no_collapse =&gt; [ $col_num_a, $col_num_b, ... ]</dt> 
 
<dt>no_collapse =&gt; [ $col_name_a, $col_name_b, ... ]</dt> 
 
<dt>no_collapse =&gt; { $col_num_a =&gt; 1, $col_num_b =&gt; 1, ... }</dt> 
 
<dt>no_collapse =&gt; { $col_name_a =&gt; 1, $col_name_b =&gt; 1, ... }</dt> 
<dd>Specify (by number and/or name) columns that should not be removed when empty. The 'name' form only works when a header is specified. There is currently no protection to insure that names you specify are actually in the header, invalid names are ignored, patches to fix this will be happily accepted.</dd>
</dl> <h2>NOTE ON UNICODE/WIDE CHARACTERS</h2>
<p>Some unicode characters, such as &quot;婧&quot; (&quot;U+5A67&quot;) are wider than others. These will render just fine if you &quot;use utf8;&quot; as necessary, and Unicode::GCString is installed, however if the module is not installed there will be anomalies in the table:</p>

<pre>    +-----+-----+---+
    | a   | b   | c |
    +-----+-----+---+
    | 婧 | x   | y |
    | x   | y   | z |
    | x   | 婧 | z |
    +-----+-----+---+
</pre> <h2>SOURCE</h2>
<p>The source code repository for &quot;Term-Table&quot; can be found at &lt;https://github.com/exodist/Term-Table/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2016 Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
