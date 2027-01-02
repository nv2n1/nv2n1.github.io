---
title: "Test::HexDifferences(3)"
name: "test-hexdifferences"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-hexdifferences/"
description: "Test::HexDifferences – Test binary as hexadecimal string"
---

<p>Test::HexDifferences – Test binary as hexadecimal string</p> <h2>VERSION</h2>
<p>1.001</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::HexDifferences;
    eq_or_dump_diff(
        $got,
        $expected,
    );
    eq_or_dump_diff(
        $got,
        $expected,
        $test_name,
    );
    eq_or_dump_diff(
        $got,
        $expected,
        {
            address =&gt; $start_address,
            format  =&gt; "%a : %4C : %d\n",
        }
        $test_name,
    );</code></pre><p>If $got or $expected is "undef" or a reference, the hexadecimal formatter is off. Then "eq_or_dump_diff" is a text compare.</p><pre><code>    dumped_eq_dump_or_diff(
        $got_value,
        $expected_dump,
    );
    dumped_eq_dump_or_diff(
        $got_value,
        $expected_dump,
        $test_name,
    );
    dumped_eq_dump_or_diff(
        $got_value,
        $expected_dump,
        {
            address =&gt; $start_address,
            format  =&gt; "%a : %4C : %d\n",
        }
        $test_name,
    );</code></pre><p>See Test::HexDifferences::HexDump for the format description.</p><h2>EXAMPLE</h2>
<p>Inside of this Distribution is a directory named example. Run this *.t files.</p> <h2>DESCRIPTION</h2>
<p>The are some special cases for testing binary data.</p>
<ul> <li>The ascii format is not good for e.g. a length byte 0x41 displayed as A.</li> <li>Multibyte values are better shown as 1 value.</li> <li>Structured binary e.g. 2 byte length followed by bytes better are shown as it is.</li> <li>Compare 2 binary or 1 binary and a dump.</li>
</ul> <h2>SUBROUTINES/METHODS</h2> <h3>subroutine eq_or_dump_diff</h3>
<pre>    eq_or_dump_diff(
        $got_value,
        $expected_value,
        {                                      # optional hash reference
            address =&gt; $display_start_address, # optional
            format  =&gt; $format_string,         # optional
        }
        $test_name,                            # optional
    );
</pre> <h3>subroutine dumped_eq_dump_or_diff</h3>
<pre>    dumped_eq_dump_or_diff(
        $got_value,
        $expected_dump,
        {                                      # optional hash reference
            address =&gt; $display_start_address, # optional
            format  =&gt; $format_string,         # optional
        }
        $test_name,                            # optional
    );
</pre> <h2>DIAGNOSTICS</h2>
<p>nothing</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>nothing</p> <h2>DEPENDENCIES</h2>
<p>Sub::Exporter</p>
<p>Test::Builder::Module</p>
<p>Test::HexDifferences::HexDump</p>
<p>Text::Diff</p> <h2>INCOMPATIBILITIES</h2>
<p>none</p> <h2>BUGS AND LIMITATIONS</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p>Test::HexDifferences::HexDump</p> <h2>AUTHOR</h2>
<p>Steffen Winkler</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2012 - 2015, Steffen Winkler &quot;&lt;steffenw at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
