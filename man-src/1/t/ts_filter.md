---
title: "ts_filter(1)"
name: "ts_filter"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_filter/"
description: "ts_filter – extract a single stream from a multiplexed TS"
---

<p>ts_filter – extract a single stream from a multiplexed TS</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts_filter &lt;pid&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_filter</b> is a simple filter to extract a single MPEG stream from a multiplexed MPEG Transport stream. It may be used with <b>dvbstream</b> and other MPEG programs to extract a single stream for display.</p>
<p><b>ts_filter</b> takes the PID of the stream to extract on the command line, and filters the standard input, outputting to standard output.</p>
 <h2>SEE ALSO</h2>
<p><b>mpegtools(1),</b> and <b>dvbstream(1).</b></p>
 <h2>AUTHORS</h2>
<p><b>dvbstream</b> was written by Dave Chapman &lt;dave@dchapman.com&gt; 2001, 2002. and is made available under the GNU General Public License.</p>
<p>This man page was written by Alastair McKinstry, &lt;mckinstry@computer.org&gt;.</p>
