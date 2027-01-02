---
title: "v4l2-tracer(1)"
name: "v4l2-tracer"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v4l2-tracer/"
description: "v4l2-tracer – An application to trace and replay stateless video decoding."
---

<p>v4l2-tracer – An application to trace and replay stateless video decoding.</p> <h2>SYNOPSIS</h2>
<p>v4l2-tracer [options] trace &lt;tracee&gt;</p><p>v4l2-tracer [options] retrace &lt;trace_file&gt;.json</p><p>v4l2-tracer clean &lt;file&gt;.json</p><h2>DESCRIPTION</h2>
<p>The v4l2-tracer utility traces, records and replays userspace applications that implement the v4l2 memory-to-memory stateless video decoder interface.</p> <h3>Trace</h3>
<p>Trace system calls and video frame data passed by userspace application &lt;<i>tracee</i>&gt; to kernel driver. All stateless codec controls in user-space API can be traced. Outputs a JSON-formatted trace file.</p> <h3>Retrace</h3>
<p>Read the JSON-formatted &lt;<i>trace_file</i>&gt;<b>.json</b>. Replay the same system calls and pass the same video frame data to kernel driver. Outputs a JSON-formatted retrace file.</p>
 <h3>Clean</h3>
<p>Remove lines with irrelevant differences (e.g. file descriptors and memory addresses) from JSON files. Outputs a clean copy, not necessarily still in JSON-format.</p>
 <h2>OPTIONS</h2> <h3>Common Options</h3>
<dl> 
<dt><b>-c</b>, <b>--compact</b></dt> 
<dd>Write minimal whitespace in JSON file.</dd> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Turn on verbose reporting plus additional debug info.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this message.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Write decoded video frame data to JSON file.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose reporting.</dd> 
<dt><b>-y</b>, <b>--yuv</b></dt> 
<dd>Write decoded video frame data to yuv file.  </dd>
</dl> <h3>Retrace Options</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b> &lt;<i>dev</i>&gt;</dt> 
<dd>Use a different video device than specified in the trace file.</dd>
</dl>
<p>&lt;<i>dev</i>&gt; must be a digit corresponding to an existing /dev/video&lt;<i>dev</i>&gt;</p>
<dl> 
<dt><b>-m</b>, <b>--media</b> &lt;<i>dev</i>&gt;</dt> 
<dd>Use a different media device than specified in the trace file.</dd>
</dl>
<p>&lt;<i>dev</i>&gt; must be a digit corresponding to an existing /dev/media&lt;<i>dev</i>&gt;</p>
 <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return 1 or an error code.</p>
 <h2>EXAMPLE</h2>
<dl> 
<dt>Trace an application decoding VP8 video:</dt> 
<dd> <pre><i>v4l2-tracer trace gst-launch-1.0 -- filesrc location=test-25fps.vp8 ! parsebin ! v4l2slvp8dec ! videocodectestsink</i>
    </pre> </dd> 
<dt>A trace file is generated:</dt> 
<dd><i>71827_trace.json</i></dd> 
<dt>Retrace the trace file:</dt> 
<dd> <pre><i>v4l2-tracer retrace 71827_trace.json</i>
    </pre> </dd> 
<dt>Specify device nodes if retracing on a different driver:</dt> 
<dd> <pre><i>v4l2-tracer -d0 -m0 retrace 71827_trace.json</i>
    </pre> </dd> 
<dt>A retrace file is generated:</dt> 
<dd><i>71827_trace_retrace.json</i></dd> 
<dt>Remove file descriptors and addresses (optional):</dt> 
<dd> <pre><i>v4l2-tracer clean 71827_trace.json</i>
    </pre> <pre><i>v4l2-tracer clean 71827_trace_retrace.json</i>
    </pre> </dd> 
<dt>Clean files are generated for comparison:</dt> 
<dd> <pre><i>clean_71827_trace.json</i>
    </pre> <i>clean_71827_trace_retrace.json</i>  </dd>
</dl> <h2>BUGS</h2>
<p>Bug reports or questions about this utility should be sent to the linux-media@vger.kernel.org mailinglist.</p>
