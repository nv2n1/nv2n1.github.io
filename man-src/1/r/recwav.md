---
title: "recwav(1)"
name: "recwav"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recwav/"
description: "recwav – Record an audio file from a Voicetronix hardware port"
---

<p>recwav – Record an audio file from a Voicetronix hardware port</p> <h2>SYNOPSIS</h2>
<pre><code>recwav [options] file secs</code></pre><h2>DESCRIPTION</h2>
<p>The <b>recwav</b> utility records audio from a port for the specified number of <i>seconds</i> and saves it to <i>file</i>.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the specified card.</dd> 
<dt><b>--recgain</b> db</dt> 
<dd>Set the gain to use while recording.</dd> 
<dt><b>--onhook</b></dt> 
<dd>Do not take the port off hook before recording.</dd> 
<dt><b>--mode</b></dt> 
<dd><i>linear</i>|<i>alaw</i>|<i>mulaw</i>|<i>adpcm</i> <br/> Specifies the sample type to record. Default is 8kHz 16 bit linear.</dd> 
<dt><b>--dial</b> number</dt> 
<dd>Specifies a number to dial out the port before recording.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>playwav</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Ron Lee, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
