---
title: "stream_ttyrec(1)"
name: "stream_ttyrec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stream_ttyrec/"
description: "stream_ttyrec – play a ttyrec to a termcast channel"
---

<p>stream_ttyrec – play a ttyrec to a termcast channel</p> <h2>VERSION</h2>
<p>version 0.13</p> <h2>SYNOPSIS</h2>
<pre><code>  stream_ttyrec [options] [ttyrec_file]</code></pre><h2>DESCRIPTION</h2>
<p>This program will stream a ttyrec file to the given termcast channel. The ttyrec file may be given on the command line, or it will be read from STDIN. See App::Termcast for options documentation.</p>
<p>This program also accepts some additional options:</p>
<dl> 
<dt>&quot;--speed &lt;n&gt;&quot;</dt> 
<dd>Set a multiplier for how fast the ttyrec should be played back (&quot;--speed 2&quot; means twice as fast).</dd> 
<dt>&quot;--clamp &lt;n&gt;&quot;</dt> 
<dd>Set the maximum delay between any two frames in the ttyrec. If unset, there is no maximum (the ttyrec will be streamed as written).</dd> 
<dt>&quot;--nowait&quot;</dt> 
<dd>Disable all delays between frames (equivalent to &quot;--clamp 0&quot;).</dd> 
<dt>&quot;--peek&quot;</dt> 
<dd>&quot;Peek&quot; at a ttyrec that is currently being written. This will seek to the end of the file and stream new ttyrec frames as they become available.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
