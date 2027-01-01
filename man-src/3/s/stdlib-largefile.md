---
title: "Stdlib.LargeFile(3)"
name: "stdlib-largefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-largefile/"
description: "Stdlib.LargeFile – Operations on large files."
---

<p>Stdlib.LargeFile – Operations on large files.</p> <h2>Module</h2>
<p>Module Stdlib.LargeFile</p> <h2>Documentation</h2>
<p>Module <b>LargeFile</b> <br/> : <b>sig end</b></p>

<p>Operations on large files. This sub-module provides 64-bit variants of the channel functions that manipulate file positions and file sizes. By representing positions and sizes by 64-bit integers (type <b>int64</b> ) instead of regular integers (type <b>int</b> ), these alternate functions allow operating on files whose sizes are greater than <b>max_int</b> .</p>

<p><i>val seek_out</i> : <b>out_channel -&gt; int64 -&gt; unit</b></p>

<p><i>val pos_out</i> : <b>out_channel -&gt; int64</b></p>

<p><i>val out_channel_length</i> : <b>out_channel -&gt; int64</b></p>

<p><i>val seek_in</i> : <b>in_channel -&gt; int64 -&gt; unit</b></p>

<p><i>val pos_in</i> : <b>in_channel -&gt; int64</b></p>

<p><i>val in_channel_length</i> : <b>in_channel -&gt; int64</b></p>
