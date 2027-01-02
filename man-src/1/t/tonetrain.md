---
title: "tonetrain(1)"
name: "tonetrain"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tonetrain/"
description: "tonetrain – Analyse telephony signal tones for the libvpb programmable detector"
---

<p>tonetrain – Analyse telephony signal tones for the libvpb programmable detector</p> <h2>SYNOPSIS</h2>
<pre><code>tonetrain [options] file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tonetrain</b> utility analyses a recorded signal from <i>file</i> to determine the best tone detector parameters for recognising it.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Be more verbose during execution.  </dd>
</dl> <h3>Input options</h3>
<dl> 
<dt><b>-w</b></dt> 
<dd>Use wav file format for input. This is the default.</dd> 
<dt><b>-v</b></dt> 
<dd>Use vox file format for input.</dd> 
<dt><b>-s</b> sec</dt> 
<dd>Skip the first <i>sec</i> seconds of the recording. Useful if the tone does not begin cleanly at the start of the recording.</dd> 
<dt><b>-t</b> sec</dt> 
<dd>Train using <i>sec</i> seconds of the recording. Useful if only a portion of the recording actually contains the desired to to train for.  </dd>
</dl> <h3>Output options</h3>
<dl> 
<dt><b>-p</b></dt> 
<dd>Output the results in plain english. This is the default.</dd> 
<dt><b>-e</b></dt> 
<dd>Output the results in a form suitable for use with the VPB_TONE enviroment variable for libvpb.</dd> 
<dt><b>-c</b></dt> 
<dd>Output the results as a C source code snippet.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tonedebug</b>(1)</p> <h2>AUTHOR</h2>
<p>Ron Lee, Ben Kramer, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
