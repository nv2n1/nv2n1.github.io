---
title: "Test2::Harness::Event(3)"
name: "test2-harness-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-event/"
description: "Test2::Harness::Event – Subclass of Test2::Event used by Test2::Harness under the hood."
---

<p>Test2::Harness::Event – Subclass of Test2::Event used by Test2::Harness under the hood.</p> <h2>DESCRIPTION</h2>
<p>Test2 tests produce a sequence of events objects Test2::Event. This is a subclass of those events for use in Test2::Harness. Event non-test tests which produce TAP output will have the output parsed into these types of events.</p> <h2>SYNOPSIS</h2>
<p>In normal usage ou will never need to create one fo these events yourself. This documentation assumes you are operating on an existing event $event that the harness exposed to you via a plugin or similar.</p><pre><code>    my $facet_data = $event-&gt;facet_data;
    my $run_id     = $event-&gt;run_id;
    my $job_id     = $event-&gt;job_id;
    my $job_try    = $event-&gt;job_try;
    my $event_id   = $event-&gt;event_id;</code></pre><h2>METHODS</h2>
<p>See Test2::Event for methods provided by the base class.</p>
<dl> 
<dt>$hashref = $event-&gt;TO_JSON</dt> 
<dd>Used for json serialization.</dd> 
<dt>$json_string = $event-&gt;as_json</dt> 
<dd>This will return a json representation of the event. Note that this is a lossy conversion with some harness specific state removed by design. This may even be a cached copy of the json string that was decoded to produce the original object. If the string was not cached before it will be cached for all future calls ignoring any state change to the event. <p>The lossy/cached conversion is intended so that events get passed through the harness pipeline without modifications from one step translating to another. If you need something extra to go through you need to either replace the event or create an additional one.</p> </dd> 
<dt>$string = $event-&gt;event_id</dt> 
<dd>Usually a UUID, but not always!</dd> 
<dt>i$hashref = $event-&gt;facet_data</dt> 
<dd>Get the event facet data, this is the meat of the event that hold all the state.</dd> 
<dt>$string = $event-&gt;job_id</dt> 
<dd>Usually a UUID, but not always!</dd> 
<dt>$int = $event-&gt;job_try</dt> 
<dd>Integer, 0 or greater. Some jobs are run additional times if they fail, this says which attempt the event is for. The counter starts at 0.</dd> 
<dt>$bool = $event-&gt;processed</dt> 
<dd>This will be true if the event has been process by the harness. Note that this attibute is not serialized by &quot;TO_JSON&quot; or &quot;as_json&quot;.</dd> 
<dt>$string = $event-&gt;run_id</dt> 
<dd>The run id. This is usually a UUID, but not always!</dd> 
<dt>$ts = $event-&gt;stamp</dt> 
<dd>A unix timestamp for when the event was created.</dd> 
<dt>$id = $event-&gt;stream_id</dt> 
<dd>This is an implementation detail of Test2::Formatter::Stream, do not rely on it. This is used to prevent parsing errors when stream output is nested in other stream output, which can happen if you are writing tests for the stream formatter itself.</dd> 
<dt>$trace = $event-&gt;trace</dt> 
<dd>This si a shortcut for &quot;$event-&gt;facet_data-&gt;{trace}&quot;. The trace data is essential and used everywhere.</dd>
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
