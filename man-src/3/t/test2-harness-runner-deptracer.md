---
title: "Test2::Harness::Runner::DepTracer(3)"
name: "test2-harness-runner-deptracer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-deptracer/"
description: "Test2::Harness::Runner::DepTracer – Tool for tracing module dependencies as they are loaded."
---

<p>Test2::Harness::Runner::DepTracer – Tool for tracing module dependencies as they are loaded.</p> <h2>DESCRIPTION</h2>
<p>This tool is used by Test2::Harness to build a graph of dependancies which can then be used to blacklist modified modules (and anything thatuses them) when they change under a preloaded runner.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Runner::DepTracer;
    my $dt = Test2::Harness::Runner::DepTracer-&gt;new();
    $dt-&gt;start();
    require Some::Thing;
    # You can always check for and retrieve an active DepTrace this way:
    my $dt_reference = Test2::Harness::Runner::DepTracer-&gt;ACTIVE;
    $dt-&gt;stop();
    my $dep_map = $dt-&gt;dep_map;
    my $loaded_by = $dep_map-&gt;{'Some/Thing.pm'};
    print "Some::Thing was directly or indirectly loaded by:\n" . join("\n" =&gt; @$loaded_by) . "\n";</code></pre><h2>ATTRIBUTES</h2>
<p>These can be specified at construction, and will be populated during use.</p>
<dl> 
<dt>$hashref = $dt-&gt;exclude</dt> 
<dd>A hashref of files/modules to exclude from dep tracking. By default &quot;strict&quot; and &quot;warnings&quot; are excluded.</dd> 
<dt>$hashref = $dt-&gt;dep_map</dt> 
<dd>Every file which is loaded while the tool is started will have an entry in this hash, each value is an array of all files which loaded the key file directly or indirectly.</dd> 
<dt>$hashref = $dt-&gt;loaded</dt> 
<dd>How many times each file was directly loaded.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dt-&gt;start</dt> 
<dd>Start tracking modules which are loaded.</dd> 
<dt>$dt-&gt;stop</dt> 
<dd>Stop tracking moduels that are loaded.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>$dt_or_undef = Test2::Harness::Runner::DepTracer-&gt;<b>ACTIVE()</b>;</dt> 
<dd>Get the currently active DepTracer, if any.</dd>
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
