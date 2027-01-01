---
title: "gfs2_trace(8)"
name: "gfs2_trace"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_trace/"
description: "gfs2_trace – can enable trace events, disable trace events, and capture data from GFS2 trace events."
---

<p>gfs2_trace – can enable trace events, disable trace events, and capture data from GFS2 trace events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfs2_trace [-dqEN] [-e trace event name] [-n trace event name] [-o output filename]</code></pre><h2>DESCRIPTION</h2>
<p><i>gfs2_trace</i> can enabled and disable trace events on all trace events or selected trace events. <i>gfs2_trace</i> can capture the output of the trace events and write the output to a file. When capturing trace events, the script will exit when control-c is pressed. The trace events will be then written to the selected file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints out a short usage message and exits.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enables debug logging.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>disables logging to console.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>lists the enabled state and filters for the GFS2 trace events</dd> 
<dt><b>-E, --enable_all_trace_events</b></dt> 
<dd>enables all trace_events for GFS2</dd> 
<dt><b>-e </b><i>&lt;trace event name&gt;, </i><b>----enable_trace_event</b>=<i>&lt;trace event name&gt;</i></dt> 
<dd>selected trace_events that will be enabled for GFS2</dd> 
<dt><b>-N, --disable_all_trace_events</b></dt> 
<dd>disables all trace_events for GFS2</dd> 
<dt><b>-n </b><i>&lt;trace event name&gt;, </i><b>----disable_trace_event</b>=<i>&lt;trace event name&gt;</i></dt> 
<dd>selected trace_events that will be enabled for GFS2</dd> 
<dt><b>-c </b><i>&lt;output filename&gt;, </i><b>--capture</b>=<i>&lt;output filename&gt;</i></dt> 
<dd>enables capturing of trace events and will save the data to a file</dd>
</dl>
