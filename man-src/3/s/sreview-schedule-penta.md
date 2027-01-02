---
title: "SReview::Schedule::Penta(3)"
name: "sreview-schedule-penta"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-penta/"
description: "SReview::Schedule::Penta – sreview-import schedule parser for the Pentabarf XML format"
---

<p>SReview::Schedule::Penta – sreview-import schedule parser for the Pentabarf XML format</p> <h2>SYNOPSIS</h2>
<pre><code>  $schedule_format = "multi";
  $schedule_options = { url =&gt; "http://..." };</code></pre><h2>DESCRIPTION</h2>
<p>This module is a schedule parser for sreview-import that converts a Pentabarf XML schedule format into the objects expected by sreview-import.</p>
<p>Note that the Pentabarf XML files as created by the Wafer conference management tool is subtly different in ways that matter for SReview. To parse a Wafer file, see SReview::Schedule::Wafer.</p> <h2>OPTIONS</h2>
<p>&quot;SReview::Schedule::Penta&quot; only supports one option:</p> <h3>url</h3>
<p>The URL where the schedule can be found.</p> <h2>SEE ALSO</h2>
<p>SReview::Schedule::Multi, SReview::Schedule::Wafer</p>
