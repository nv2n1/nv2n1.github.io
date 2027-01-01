---
title: "Runtime_events.User(3)"
name: "runtime_events-user"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runtime_events-user/"
description: "Runtime_events.User – no description"
---

<p>Runtime_events.User – no description</p> <h2>Module</h2>
<p>Module Runtime_events.User</p> <h2>Documentation</h2>
<p>Module <b>User</b> <br/> : <b>sig end</b></p>

<p>User events is a way for libraries to provide runtime events that can be consumed by other tools. These events can carry known data types or custom values. The current maximum number of user events is 8192.</p>
<p><i>type tag</i> = ..</p>

<p>The type for a user event tag. Tags are used to discriminate between user events of the same type.</p>

<p><i>type</i> <b>'value</b> <i>t</i></p>

<p>The type for a user event. User events describe their tag, carried data type and an unique string-based name.</p>

<p><i>val register</i> : <b>string -&gt;</b> <b>tag -&gt;</b> <b>'value Runtime_events.Type.t -&gt; 'value t</b></p>

<p><b>register name tag ty</b> registers a new event with an unique <b>name</b> , carrying a <b>tag</b> and values of type <b>ty</b> .</p>

<p><i>val write</i> : <b>'value t -&gt; 'value -&gt; unit</b></p>

<p><b>write t v</b> emits value <b>v</b> for event <b>t</b> .</p>

<p><i>val name</i> : <b>'a t -&gt; string</b></p>

<p><b>name t</b> is the unique identifying name of event <b>t</b> .</p>

<p><i>val tag</i> : <b>'a t -&gt; tag</b></p>

<p><b>tag t</b> is the associated tag of event <b>t</b> , when it is known. An event can be unknown if it was not registered in the consumer program.</p>
