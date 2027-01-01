---
title: "Runtime_events.Callbacks(3)"
name: "runtime_events-callbacks"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runtime_events-callbacks/"
description: "Runtime_events.Callbacks – no description"
---

<p>Runtime_events.Callbacks – no description</p> <h2>Module</h2>
<p>Module Runtime_events.Callbacks</p> <h2>Documentation</h2>
<p>Module <b>Callbacks</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>Type of callbacks.</p>

<p><i>val create</i> : <b>?runtime_begin:(int -&gt;</b> <b>Runtime_events.Timestamp.t -&gt;</b> <b>Runtime_events.runtime_phase -&gt; unit) -&gt;</b> <b>?runtime_end:(int -&gt;</b> <b>Runtime_events.Timestamp.t -&gt;</b> <b>Runtime_events.runtime_phase -&gt; unit) -&gt;</b> <b>?runtime_counter:(int -&gt;</b> <b>Runtime_events.Timestamp.t -&gt;</b> <b>Runtime_events.runtime_counter -&gt; int -&gt; unit) -&gt;</b> <b>?alloc:(int -&gt; Runtime_events.Timestamp.t -&gt; int array -&gt; unit) -&gt;</b> <b>?lifecycle:(int -&gt;</b> <b>Runtime_events.Timestamp.t -&gt;</b> <b>Runtime_events.lifecycle -&gt; int option -&gt; unit) -&gt;</b> <b>?lost_events:(int -&gt; int -&gt; unit) -&gt; unit -&gt; t</b></p>
<p>Create a <b>Callback</b> that optionally subscribes to one or more runtime events. The first int supplied to callbacks is the ring buffer index. Each domain owns a single ring buffer for the duration of the domain's existence. After a domain terminates, a newly spawned domain may take ownership of the ring buffer. A <b>runtime_begin</b> callback is called when the runtime enters a new phase (e.g a runtime_begin with EV_MINOR is called at the start of a minor GC). A <b>runtime_end</b> callback is called when the runtime leaves a certain phase. The <b>runtime_counter</b> callback is called when a counter is emitted by the runtime. <b>lifecycle</b> callbacks are called when the ring undergoes a change in lifecycle and a consumer may need to respond. <b>alloc</b> callbacks are currently only called on the instrumented runtime. <b>lost_events</b> callbacks are called if the consumer code detects some unconsumed events have been overwritten.</p>

<p><i>val add_user_event</i> : <b>'a Runtime_events.Type.t -&gt;</b> <b>(int -&gt; Runtime_events.Timestamp.t -&gt; 'a Runtime_events.User.t -&gt; 'a -&gt; unit) -&gt;</b> <b>t -&gt; t</b></p>

<p><b>add_user_event ty callback t</b> extends <b>t</b> to additionally subscribe to user events of type <b>ty</b> . When such an event happens, <b>callback</b> is called with the corresponding event and payload.</p>
