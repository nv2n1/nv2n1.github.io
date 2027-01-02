---
title: "dtmfcheck(1)"
name: "dtmfcheck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtmfcheck/"
description: "dtmfcheck – Scan a wav file for DTMF tones"
---

<p>dtmfcheck – Scan a wav file for DTMF tones</p> <h2>SYNOPSIS</h2>
<pre><code>dtmfcheck [ --block size ] file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dtmfcheck</b> utility scans for valid DTMF in a test file. It may be used to analyse recordings of audio where DTMF tones have either failed to be detected or have been improperly detected.</p>
<p>In the latter case the <b>--block</b> option may be useful to zero in on the precise point in the file where the troublesome audio occurs.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--block</b> size</dt> 
<dd>Set the block size (in bytes) sent to the DTMF detector for processing. The default (and maximum) value is 32768 (2 seconds of audio), but smaller values may be given to more precisely locate where in a file a particular tone is detected.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Ron Lee, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
