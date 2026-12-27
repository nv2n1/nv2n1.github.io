---
title: "Test2::Util::Facets2Legacy(3)"
name: "test2-util-facets2legacy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-facets2legacy/"
description: "Test2::Util::Facets2Legacy – Convert facet data to the legacy event API."
---

<p>Test2::Util::Facets2Legacy – Convert facet data to the legacy event API.</p> <h2>DESCRIPTION</h2>
<p>This module exports several subroutines from the older event API (see Test2::Event). These subroutines can be used as methods on any object that provides a custom facet_data() method. These subroutines can also be used as functions that take a facet data hashref as arguments.</p> <h2>SYNOPSIS</h2>
<h3>AS METHODS</h3><pre><code>    package My::Event;
    use Test2::Util::Facets2Legacy ':ALL';
    sub facet_data { return { ... } }</code></pre><p>Then to use it:</p><pre><code>    my $e = My::Event-&gt;new(...);
    my $causes_fail = $e-&gt;causes_fail;
    my $summary     = $e-&gt;summary;
    ....</code></pre><h3>AS FUNCTIONS</h3><pre><code>    use Test2::Util::Facets2Legacy ':ALL';
    my $f = {
        assert =&gt; { ... },
        info =&gt; [{...}, ...],
        control =&gt; {...},
        ...
    };
    my $causes_fail = causes_fail($f);
    my $summary     = summary($f);</code></pre><h2>NOTE ON CYCLES</h2>
<p>When used as methods, all these subroutines call &quot;$e-&gt;facet_data()&quot;. The default facet_data() method in Test2::Event relies on the legacy methods this module emulates in order to work. As a result of this it is very easy to create infinite recursion bugs.</p>
<p>These methods have cycle detection and will throw an exception early if a cycle is detected. uuid() is currently the only subroutine in this library that has a fallback behavior when cycles are detected.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default. You must specify which methods to import, or use the ':ALL' tag.</p>
<dl> 
<dt>$bool = $e-&gt;<b>causes_fail()</b></dt> 
 
<dt>$bool = causes_fail($f)</dt> 
<dd>Check if the event or facets result in a failing state.</dd> 
<dt>$bool = $e-&gt;<b>diagnostics()</b></dt> 
 
<dt>$bool = diagnostics($f)</dt> 
<dd>Check if the event or facets contain any diagnostics information.</dd> 
<dt>$bool = $e-&gt;<b>global()</b></dt> 
 
<dt>$bool = global($f)</dt> 
<dd>Check if the event or facets need to be globally processed.</dd> 
<dt>$bool = $e-&gt;<b>increments_count()</b></dt> 
 
<dt>$bool = increments_count($f)</dt> 
<dd>Check if the event or facets make an assertion.</dd> 
<dt>$bool = $e-&gt;<b>no_display()</b></dt> 
 
<dt>$bool = no_display($f)</dt> 
<dd>Check if the event or facets should be rendered or hidden.</dd> 
<dt>($max, $directive, $reason) = $e-&gt;<b>sets_plan()</b></dt> 
 
<dt>($max, $directive, $reason) = sets_plan($f)</dt> 
<dd>Check if the event or facets set a plan, and return the plan details.</dd> 
<dt>$id = $e-&gt;<b>subtest_id()</b></dt> 
 
<dt>$id = subtest_id($f)</dt> 
<dd>Get the subtest id, if any.</dd> 
<dt>$string = $e-&gt;<b>summary()</b></dt> 
 
<dt>$string = summary($f)</dt> 
<dd>Get the summary of the event or facets hash, if any.</dd> 
<dt>$undef_or_int = $e-&gt;<b>terminate()</b></dt> 
 
<dt>$undef_or_int = terminate($f)</dt> 
<dd>Check if the event or facets should result in process termination, if so the exit code is returned (which could be 0). undef is returned if no termination is requested.</dd> 
<dt>$uuid = $e-&gt;<b>uuid()</b></dt> 
 
<dt>$uuid = uuid($f)</dt> 
<dd>Get the UUID of the facets or event. <p><b>Note:</b> This will fall back to &quot;$e-&gt;SUPER::uuid()&quot; if a cycle is detected and an event is used as the argument.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
