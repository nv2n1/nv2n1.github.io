---
title: "gen(1)"
name: "gen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gen/"
description: "gen – program to generate test files of radio transmission modulation"
---

<p>gen – program to generate test files of radio transmission modulation</p> <h2>SYNOPSIS</h2>
<pre><code>gen [options] output_file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gen</b> <br/> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>multimon</b> is a program that decodes radio transmissions, <b>gen</b> generates modulated files suitable for decoding with <b>multimon</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t &lt;type&gt;</b></dt> 
<dd>output file type (any other type than raw requires sox). <br/> allowed types: raw aiff au hcom sf voc cdr dat smp wav maud vwe</dd> 
<dt><b>-a &lt;ampl&gt;</b></dt> 
<dd>amplitude.</dd> 
<dt><b>-d &lt;str&gt;</b></dt> 
<dd>encode DTMF string.</dd> 
<dt><b>-z &lt;str&gt;</b></dt> 
<dd>encode ZVEI string.</dd> 
<dt><b>-s &lt;freq&gt;</b></dt> 
<dd>encode sine of given frequency.</dd> 
<dt><b>-p &lt;text&gt;</b></dt> 
<dd>encode hdlc packet using specified text.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a file /tmp/message.wav containing sound samples of packet radio message: <br/> gen -p &quot;This is a message.&quot; -t raw /tmp/message.wav</p>
<p>To dial a number directly to the sound card output: <br/> gen -d 8675309</p> <h2>SEE ALSO</h2>
<p><b>multimon</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by A. Maitland Bottoms &lt;bottoms@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
