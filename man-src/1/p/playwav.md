---
title: "playwav(1)"
name: "playwav"
section: "1"
letter: "p"
url: "/docs/linux/man/1-playwav/"
description: "playwav – Play an audio file to a Voicetronix hardware port"
---

<p>playwav – Play an audio file to a Voicetronix hardware port</p> <h2>SYNOPSIS</h2>
<pre><code>playwav [options] file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>playwav</b> utility sends audio data from a wav file to a port.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the specified card.</dd> 
<dt><b>--playgain</b> db</dt> 
<dd>Set the playback gain.</dd> 
<dt><b>--recgain</b> db</dt> 
<dd>Set the recording gain. Only useful with the <b>--rec</b> option.</dd> 
<dt><b>--dial</b> digits</dt> 
<dd>Dial the given digits during playback.</dd> 
<dt><b>--ring</b></dt> 
<dd>Wait for the line to ring before playing. Only useful for FXO ports.</dd> 
<dt><b>--rec</b> outfile</dt> 
<dd>Record the incoming signal while playing. Useful for cut-through testing.</dd> 
<dt><b>--loop</b></dt> 
<dd>Enable tx-&gt;rx loopback. Useful for echo testing, but not supported for all hardware types.</dd> 
<dt><b>--hostecho</b></dt> 
<dd>Enable the host based echo canceller.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>recwav</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Ron Lee, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
