---
title: "ringstat(1)"
name: "ringstat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ringstat/"
description: "ringstat – Perform a simple test of FXS (station) port ring and audio paths."
---

<p>ringstat – Perform a simple test of FXS (station) port ring and audio paths.</p> <h2>SYNOPSIS</h2>
<pre><code>ringstat [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ringstat</b> utility performs a simple test of FXS port ring circuits. It exercises the card base functions including the audio path, ring and hook detection. The ports will ring while on hook, play 10 seconds of dial tone if taken off hook, then ring again when they go back on hook.</p>
<p>Press any key (on the keyboard) to end this test.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--module</b> number</dt> 
<dd>Explicitly select the module of a card to test. Default assumes 8 ports on the card to test. Valid values here are presently 0 or 1. It also assumes all modules have 4 ports. This option may change in the future.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vpbecho</b>(1), <b>measerl</b>(1)</p> <h2>AUTHOR</h2>
<p>Ron Lee, Peter Wintulich, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
