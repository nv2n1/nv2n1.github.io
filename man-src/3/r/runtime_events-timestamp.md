---
title: "Runtime_events.Timestamp(3)"
name: "runtime_events-timestamp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runtime_events-timestamp/"
description: "Runtime_events.Timestamp – no description"
---

<p>Runtime_events.Timestamp – no description</p> <h2>Module</h2>
<p>Module Runtime_events.Timestamp</p> <h2>Documentation</h2>
<p>Module <b>Timestamp</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>Type for the int64 timestamp to allow for future changes.</p>

<p><i>val to_int64</i> : <b>t -&gt; int64</b></p>

<p><i>val get_current</i> : <b>unit -&gt; t</b></p>
<p>Access the current timestamp. The timestamp is incremented by one every nanosecond, but the starting point is unspecified.</p>

<p><b>Since</b> 5.4</p>
