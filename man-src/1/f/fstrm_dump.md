---
title: "fstrm_dump(1)"
name: "fstrm_dump"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstrm_dump/"
description: "fstrm_dump – Display metadata and contents of Frame Streams file."
---

<p>fstrm_dump – Display metadata and contents of Frame Streams file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fstrm_dump input-file [output-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>fstrm_dump</b> opens <i>input-file</i> and prints its framing metadata to <i>stderr</i> and frame data to <i>stdout</i>. The <i>input-file</i> may be &quot;-&quot; to read Frame Streams data from standard input.</p>
<p>Frame data is printed as a single line quoted string with non-printable characters replaced by backslash-prefixed hex escape sequences. For example, a frame containing &quot;Hello, world\n&quot; would have its data printed as:</p>
<p>	 &quot;Hello, world\x0a&quot;</p>
<p>The only framing metadata expected in a Frame Streams file are the start frame with a content type field, the data frame lengths, and the stop frame. These are printed, respectively, as:</p>
<p>	FSTRM_CONTROL_START</p>
<p>	FSTRM_CONTROL_FIELD_CONTENT_TYPE (<i>N</i> bytes) <br/> &quot;<i>content-type</i>&quot;</p>
<p>	Data frame (<i>N</i>) bytes</p>
<p>	FSTRM_CONTROL_STOP</p>
<p>If <b>fstrm_dump</b> is given the second <i>output-file</i> parameter, input frames are additionally written to <i>output-file.</i> This is mainly useful for regression testing of the <i>fstrm_file_writer</i> code.</p>
 <h2>SEE ALSO</h2>
<p><b>fstrm_capture</b>(1), <b>fstrm_replay</b>(1), <br/> Frame Streams C Library <b>https://farsightsec.github.io/fstrm</b></p>
