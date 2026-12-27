---
title: "Test2::Event::V2(3)"
name: "test2-event-v2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-v2/"
description: "Test2::Event::V2 – Second generation event."
---

<p>Test2::Event::V2 – Second generation event.</p> <h2>DESCRIPTION</h2>
<p>This is the event type that should be used instead of Test2::Event or its legacy subclasses.</p> <h2>SYNOPSIS</h2>
<h3>USING A CONTEXT</h3><pre><code>    use Test2::API qw/context/;
    sub my_tool {
        my $ctx = context();
        my $event = $ctx-&gt;send_ev2(info =&gt; [{tag =&gt; 'NOTE', details =&gt; "This is a note"}]);
        $ctx-&gt;release;
        return $event;
    }</code></pre><h3>USING THE CONSTRUCTOR</h3><pre><code>    use Test2::Event::V2;
    my $e = Test2::Event::V2-&gt;new(
        trace =&gt; {frame =&gt; [$PKG, $FILE, $LINE, $SUBNAME]},
        info  =&gt; [{tag =&gt; 'NOTE', details =&gt; "This is a note"}],
    );</code></pre><h2>METHODS</h2>
<p>This class inherits from Test2::Event.</p>
<dl> 
<dt>$fd = $e-&gt;<b>facet_data()</b></dt> 
<dd>This will return a hashref of facet data. Each facet hash will be a shallow copy of the original.</dd> 
<dt>$about = $e-&gt;<b>about()</b></dt> 
<dd>This will return the 'about' facet hashref. <p><b>NOTE:</b> This will return the internal hashref, not a copy.</p> </dd> 
<dt>$trace = $e-&gt;<b>trace()</b></dt> 
<dd>This will return the 'trace' facet, normally blessed (but this is not enforced when the trace is set using set_trace(). <p><b>NOTE:</b> This will return the internal trace, not a copy.</p> </dd>
</dl> <h3>MUTATION</h3>
<dl> 
<dt>$e-&gt;add_amnesty({...})</dt> 
<dd>Inherited from Test2::Event. This can be used to add 'amnesty' facets to an existing event. Each new item is added to the <b>END</b> of the list. <p><b>NOTE:</b> Items <b>ARE</b> blessed when added.</p> </dd> 
<dt>$e-&gt;add_hub({...})</dt> 
<dd>Inherited from Test2::Event. This is used by hubs to stamp events as they pass through. New items are added to the <b>START</b> of the list. <p><b>NOTE:</b> Items <b>ARE NOT</b> blessed when added.</p> </dd> 
<dt>$e-&gt;set_uuid($UUID)</dt> 
<dd>Inherited from Test2::Event, overridden to also vivify/mutate the 'about' facet.</dd> 
<dt>$e-&gt;set_trace($trace)</dt> 
<dd>Inherited from Test2::Event which allows you to change the trace. <p><b>Note:</b> This method does not bless/clone the trace for you. Many things will expect the trace to be blessed, so you should probably do that.</p> </dd>
</dl> <h3>LEGACY SUPPORT METHODS</h3>
<p>These are all imported from Test2::Util::Facets2Legacy, see that module or Test2::Event for documentation on what they do.</p>
<dl> 
<dt>causes_fail</dt> 
 
<dt>diagnostics</dt> 
 
<dt>global</dt> 
 
<dt>increments_count</dt> 
 
<dt>no_display</dt> 
 
<dt>sets_plan</dt> 
 
<dt>subtest_id</dt> 
 
<dt>summary</dt> 
 
<dt>terminate</dt> 

</dl> <h2>THIRD PARTY META-DATA</h2>
<p>This object consumes Test2::Util::ExternalMeta which provides a consistent way for you to attach meta-data to instances of this class. This is useful for tools, plugins, and other extensions.</p> <h2>SOURCE</h2>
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
