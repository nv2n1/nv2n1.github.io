---
title: "Test2::Util::Table(3)"
name: "test2-util-table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-table/"
description: "Test2::Util::Table – Format a header and rows into a table"
---

<p>Test2::Util::Table – Format a header and rows into a table</p> <h2>DESCRIPTION</h2>
<p>This is used by some failing tests to provide diagnostics about what has gone wrong. This module is able to generic format rows of data into tables.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Util::Table qw/table/;
    my @table = table(
        max_width =&gt; 80,
        collapse =&gt; 1, # Do not show empty columns
        header =&gt; [ 'name', 'age', 'hair color' ],
        rows =&gt; [
            [ 'Fred Flinstone',  2000000, 'black' ],
            [ 'Wilma Flinstone', 1999995, 'red' ],
            ...,
        ],
    );
    # The @table array contains each line of the table, no newlines added.
    say $_ for @table;</code></pre><p>This prints a table like this:</p><pre><code>    +-----------------+---------+------------+
    | name            | age     | hair color |
    +-----------------+---------+------------+
    | Fred Flinstone  | 2000000 | black      |
    | Wilma Flinstone | 1999995 | red        |
    | ...             | ...     | ...        |
    +-----------------+---------+------------+</code></pre><h2>EXPORTS</h2> <h3>@rows = table(...)</h3>
<p>The function returns a list of lines, lines do not have the newline &quot;\n&quot; character appended.</p>
<p>Options:</p>
<dl> 
<dt>header =&gt; [ ... ]</dt> 
<dd>If you want a header specify it here. This takes an arrayref with each columns heading.</dd> 
<dt>rows =&gt; [ [...], [...], ... ]</dt> 
<dd>This should be an arrayref containing an arrayref per row.</dd> 
<dt>collapse =&gt; $bool</dt> 
<dd>Use this if you want to hide empty columns, that is any column that has no data in any row. Having a header for the column will not effect collapse.</dd> 
<dt>max_width =&gt; $num</dt> 
<dd>Set the maximum width of the table, the table may not be this big, but it will be no bigger. If none is specified it will attempt to find the width of your terminal and use that, otherwise it falls back to 80.</dd> 
<dt>sanitize =&gt; $bool</dt> 
<dd>This will sanitize all the data in the table such that newlines, control characters, and all whitespace except for ASCII 20 ' ' are replaced with escape sequences. This prevents newlines, tabs, and similar whitespace from disrupting the table. <p><b>Note:</b> newlines are marked as '\n', but a newline is also inserted into the data so that it typically displays in a way that is useful to humans.</p> <p>Example:</p>  <pre>    my $field = &quot;foo\nbar\nbaz\n&quot;;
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
</dl> <h3>my $cols = <b>term_size()</b></h3>
<p>Attempts to find the width in columns (characters) of the current terminal. Returns 80 as a safe bet if it cannot find it another way.</p> <h2>NOTE ON UNICODE/WIDE CHARACTERS</h2>
<p>Some unicode characters, such as &quot;婧&quot; (&quot;U+5A67&quot;) are wider than others. These will render just fine if you &quot;use utf8;&quot; as necessary, and Unicode::GCString is installed, however if the module is not installed there will be anomalies in the table:</p>

<pre>    +-----+-----+---+
    | a   | b   | c |
    +-----+-----+---+
    | 婧 | x   | y |
    | x   | y   | z |
    | x   | 婧 | z |
    +-----+-----+---+
</pre> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
