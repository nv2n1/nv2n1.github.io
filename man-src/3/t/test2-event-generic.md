---
title: "Test2::Event::Generic(3)"
name: "test2-event-generic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-generic/"
description: "Test2::Event::Generic – Generic event type."
---

<p>Test2::Event::Generic – Generic event type.</p> <h2>DESCRIPTION</h2>
<p>This is a generic event that lets you customize all fields in the event API. This is useful if you have need for a custom event that does not make sense as a published reusable event subclass.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    sub send_custom_fail {
        my $ctx = shift;
        $ctx-&gt;send_event('Generic', causes_fail =&gt; 1, summary =&gt; 'The sky is falling');
        $ctx-&gt;release;
    }
    send_custom_fail();</code></pre><h2>METHODS</h2>
<dl> 
<dt>$e-&gt;facet_data($data)</dt> 
 
<dt>$data = $e-&gt;facet_data</dt> 
<dd>Get or set the facet data (see Test2::Event). If no facet_data is set then &quot;Test2::Event-&gt;facet_data&quot; will be called to produce facets from the other data.</dd> 
<dt>$e-&gt;callback($hub)</dt> 
<dd>Call the custom callback if one is set, otherwise this does nothing.</dd> 
<dt>$e-&gt;set_callback(sub { ... })</dt> 
<dd>Set the custom callback. The custom callback must be a coderef. The first argument to your callback will be the event itself, the second will be the Test2::Event::Hub that is using the callback.</dd> 
<dt>$bool = $e-&gt;causes_fail</dt> 
 
<dt>$e-&gt;set_causes_fail($bool)</dt> 
<dd>Get/Set the &quot;causes_fail&quot; attribute. This defaults to 0.</dd> 
<dt>$bool = $e-&gt;diagnostics</dt> 
 
<dt>$e-&gt;set_diagnostics($bool)</dt> 
<dd>Get/Set the &quot;diagnostics&quot; attribute. This defaults to 0.</dd> 
<dt>$bool_or_undef = $e-&gt;global</dt> 
 
<dt>@bool_or_empty = $e-&gt;global</dt> 
 
<dt>$e-&gt;set_global($bool_or_undef)</dt> 
<dd>Get/Set the &quot;diagnostics&quot; attribute. This defaults to an empty list which is undef in scalar context.</dd> 
<dt>$bool = $e-&gt;increments_count</dt> 
 
<dt>$e-&gt;set_increments_count($bool)</dt> 
<dd>Get/Set the &quot;increments_count&quot; attribute. This defaults to 0.</dd> 
<dt>$bool = $e-&gt;no_display</dt> 
 
<dt>$e-&gt;set_no_display($bool)</dt> 
<dd>Get/Set the &quot;no_display&quot; attribute. This defaults to 0.</dd> 
<dt>@plan = $e-&gt;sets_plan</dt> 
<dd>Get the plan if this event sets one. The plan is a list of up to 3 items: &quot;($count, $directive, $reason)&quot;. $count must be defined, the others may be undef, or may not exist at all.</dd> 
<dt>$e-&gt;set_sets_plan(\@plan)</dt> 
<dd>Set the plan. You must pass in an arrayref with up to 3 elements.</dd> 
<dt>$summary = $e-&gt;summary</dt> 
 
<dt>$e-&gt;set_summary($summary_or_undef)</dt> 
<dd>Get/Set the summary. This will default to the event package 'Test2::Event::Generic'. You can set it to any value. Setting this to &quot;undef&quot; will reset it to the default.</dd> 
<dt>$int_or_undef = $e-&gt;terminate</dt> 
 
<dt>@int_or_empty = $e-&gt;terminate</dt> 
 
<dt>$e-&gt;set_terminate($int_or_undef)</dt> 
<dd>This will get/set the &quot;terminate&quot; attribute. This defaults to undef in scalar context, or an empty list in list context. Setting this to undef will clear it completely. This must be set to a positive integer (0 or larger).</dd>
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
