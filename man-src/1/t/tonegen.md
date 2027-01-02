---
title: "tonegen(1)"
name: "tonegen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tonegen/"
description: "tonegen – Test the Voicetronix programmable tone generator"
---

<p>tonegen – Test the Voicetronix programmable tone generator</p> <h2>SYNOPSIS</h2>
<pre><code>tonegen [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tonegen</b> utility uses the programmable tone generator to send tones to some port.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the card being tested.</dd> 
<dt><b>--toneid</b> num</dt> 
<dd>Play a locale specific predefined tone, where 0 &lt;= num &lt; VPB_TONE_ID_MAX. The locale is decided according to the value of the <b>VPB_COUNTRY</b> environment variable.</dd> 
<dt><b>--tone</b> n freq mag</dt> 
<dd>Set a single component for a user defined tone. This option may be used more than once with different values of n to set the components of a multi-frequency tone. Legal values for the other parameters are 0 &lt; freq &lt;= 4000 (Hz), and -inf &lt; mag &lt; 0.0 (dB).</dd> 
<dt><b>--ontime</b> ms</dt> 
<dd>The number of milliseconds that a user defined tone should be on for.</dd> 
<dt><b>--offtime</b> ms</dt> 
<dd>The number of milliseconds that a user defined tone should be off for.</dd> 
<dt><b>--dial</b> digits</dt> 
<dd>Generates a dial string using the specified dtmf digits.</dd> 
<dt><b>--sync</b></dt> 
<dd>Play tones using the synchronous api functions. The default is to use the async api.</dd> 
<dt><b>--loop</b></dt> 
<dd>Loop cadenced tones continuously. Has no effect if a continuous tone has been specified.</dd> 
<dt><b>--recgain</b> db</dt> 
<dd>Set software record gain in dB. Default is 0.0</dd> 
<dt><b>--rec</b> file</dt> 
<dd>Record audio to a file while playing.</dd> 
<dt><b>--contest</b></dt> 
<dd>Do not wait for a tone to complete before starting the next one. This can be useful for stress testing the coherency of the tone generator.</dd> 
<dt><b>--help, -?</b></dt> 
<dd>Show summary of these options.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Ron Lee, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
