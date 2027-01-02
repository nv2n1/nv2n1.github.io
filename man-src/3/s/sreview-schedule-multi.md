---
title: "SReview::Schedule::Multi(3)"
name: "sreview-schedule-multi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-multi/"
description: "SReview::Schedule::Multi – system to duplicate event parsing into a main and a shadow one."
---

<p>SReview::Schedule::Multi – system to duplicate event parsing into a main and a shadow one.</p> <h2>SYNOPSIS</h2>
<pre><code>  $schedule_format = "multi";
  $schedule_options = { url =&gt; "http://...", base_type =&gt; "penta", base_options =&gt; {},
      shadows =&gt; [{ talk_prefix =&gt; "Video for talk '", talk_suffix =&gt; "'",
                    event_prefix =&gt; "Videos for event '", event_suffix =&gt; "'", talk_opts =&gt; {} }]};</code></pre><h2>DESCRIPTION</h2>
<p>SReview::Schedule::Multi is a schedule parser for sreview-import that creates &quot;shadow&quot; events based on a base event. This can be used when multiple events are required in SReview for an upstream event (e.g., one for preprocessing, and one for postprocessing).</p> <h2>OPTIONS</h2>
<p>SReview::Schedule::Multi takes the following options:</p> <h3>base_type</h3>
<p>The type of the parser of the base event. Must be another &quot;SReview::Schedule::&quot; parser. Required.</p> <h3>base_options</h3>
<p>Any options, other than the &quot;url&quot; option, to be passed to the base parser to configure it. Optional.</p> <h3>url</h3>
<p>The URL of the schedule. Passed on, unmodified, to the base parser.</p> <h3>shadows</h3>
<p>An array of hashes, one for each shadow event that is to be created.</p>
<p>Each hash can have the following options:</p>
<p><i>event_prefix</i></p>
<p>A string that will be prepended to the event's name.</p>
<p><i>event_suffix</i></p>
<p>A string that will be appended to the event's name.</p>
<p><i>talk_prefix</i></p>
<p>A string that will be prepended to each and every talk's title.</p>
<p><i>talk_suffix</i></p>
<p>A string that will be appended to each and every talk's title.</p>
<p><i>talk_opts</i></p>
<p>Extra properties to be sent to the SReview::Schedule::&lt;base_type&gt;::Talk object at creation time. This can be used to override certain properties of the talk, e.g., the flags.</p> <h2>SEE ALSO</h2>
<p>SReview::Schedule::Penta, SReview::Schedule::Wafer</p>
