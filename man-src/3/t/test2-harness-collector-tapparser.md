---
title: "Test2::Harness::Collector::TapParser(3)"
name: "test2-harness-collector-tapparser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-collector-tapparser/"
description: "Test2::Harness::Collector::TapParser – Produce EventFacets from a line of TAP."
---

<p>Test2::Harness::Collector::TapParser – Produce EventFacets from a line of TAP.</p> <h2>DESCRIPTION</h2>
<p>This module is responsible for reading and processing any TAP output from tests. Lines of TAP output are processed into Test2::Event facet data. Note that &quot;Test2 -&gt; TAP -&gt; Test2&quot; is lossy at the &quot;Test2 -&gt; TAP&quot; step.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Collector::TapParser qw/parse_tap_line/;
    my $facet_data = parse_tap_line("1..1");
    is(
        $facet_data,
        {
            trace =&gt; {nested =&gt; 0},
            hubs  =&gt; [{nested =&gt; 0}],
            plan  =&gt; {
                details =&gt; '',
                count   =&gt; 1,
                skip    =&gt; 0,
            },
        },
        "Parsed the plan"
    );
    $facet_data = parse_tap_line("# foo");
    is(
        $facet_data,
    {
              trace =&gt; { nested =&gt; 0 },
              hubs =&gt; [ { nested =&gt; 0 } ],
              info =&gt; [
                          {
                            tag =&gt; 'NOTE',
                            details =&gt; 'foo',
                            debug =&gt; 0,
                          },
                        ],
            },
        "Parsed the note"
    );
    $facet_data = parse_tap_line("ok 1");
    is(
        $facet_data,
        {
            trace  =&gt; {nested =&gt; 0},
            hubs   =&gt; [{nested =&gt; 0}],
            assert =&gt; {
                no_debug =&gt; 1,
                pass     =&gt; 1,
                number   =&gt; '1',
                details  =&gt; '',
            },
        },
        "Parsed the assertion"
    );</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$facet_data = parse_tap_line($line)</dt> 
<dd>Parse a line of TAP. It is assumed to be STDOUT thus all comments are turned into notes. Using this export will <b>NOT</b> add the usual &quot;from_tap&quot; facet. It is better to use one of the other 2 exports.</dd> 
<dt>$facet_data = parse_stdout_tap($line)</dt> 
<dd>Parse a line of TAP from stdout.</dd> 
<dt>$facet_data = parse_stderr_tap($line)</dt> 
<dd>Parse a line of TAP from stderr. This will <b>ONLY</b> parse comment lines (ones that start with a &quot;#&quot;, which may be indented). All comments will be treated as diag's, all other lines will be ignored.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
