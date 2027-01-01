---
title: "Runtime_events.Type(3)"
name: "runtime_events-type"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runtime_events-type/"
description: "Runtime_events.Type – no description"
---

<p>Runtime_events.Type – no description</p> <h2>Module</h2>
<p>Module Runtime_events.Type</p> <h2>Documentation</h2>
<p>Module <b>Type</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>t</i></p>

<p>The type for a user event content type.</p>

<p><i>val unit</i> : <b>unit t</b></p>
<p>An event that has no data associated with it.</p>

<p><i>type span</i> = <br/> | Begin <br/> | End</p>

<p><i>val span</i> : <b>span t</b></p>
<p>An event that has a beginning and an end.</p>

<p><i>val int</i> : <b>int t</b></p>
<p>An event containing an integer value.</p>

<p><i>val register</i> : <b>encode:(bytes -&gt; 'a -&gt; int) -&gt;</b> <b>decode:(bytes -&gt; int -&gt; 'a) -&gt; 'a t</b></p>
<p>Registers a custom type by providing an encoder and a decoder. The encoder writes the value in the provided buffer and returns the number of bytes written. The decoder gets a slice of the buffer of specified length, and returns the decoded value.</p>
<p>The maximum value length is 1024 bytes.</p>
