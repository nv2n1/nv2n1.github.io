---
title: "vpbecho(1)"
name: "vpbecho"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpbecho/"
description: "vpbecho – Perform an echo test on Voicetronix telephony hardware"
---

<p>vpbecho – Perform an echo test on Voicetronix telephony hardware</p> <h2>SYNOPSIS</h2>
<pre><code>vpbecho [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vpbecho</b> utility performs a simple test of Voicetronix hardware. It exercises the card base functions including the audio path, ring and hook detection.</p>
<p><i>FXS</i> (station) ports will record 4 seconds of audio when the handset is lifted, then play back what was recorded.</p>
<p><i>FXO</i> (trunk) ports will answer after the second ring, then record 4 seconds of audio and play back what was recorded.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Show a lot of extra detail about the hardware initialisation.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>measerl</b>(1), <b>ringstat</b>(1)</p> <h2>AUTHOR</h2>
<p>Ron Lee, Peter Wintulich, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
