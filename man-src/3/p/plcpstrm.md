---
title: "plcpstrm(3)"
name: "plcpstrm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plcpstrm/"
description: "plcpstrm – Copy state parameters from the reference stream to the current stream"
---

<p><b>plcpstrm</b> - Copy state parameters from the reference stream to the current stream</p> <h2>SYNOPSIS</h2>
<pre><code>plcpstrm(iplsr, flags)</code></pre><h2>DESCRIPTION</h2>
<p>Copies state parameters from the reference stream to the current stream. Tell driver interface to map device coordinates unless <i>flags</i> == 1.</p>
<p>This function is used for making save files of selected plots (e.g. from the TK driver). After initializing, you can get a copy of the current plot to the specified device by switching to this stream and issuing a <b>plcpstrm</b>(3plplot) and a <b>plreplot</b>(3plplot), with calls to <b>plbop</b>(3plplot) and <b>pleop</b>(3plplot) as appropriate. The plot buffer must have previously been enabled (done automatically by some display drivers, such as X).</p>
<p>Redacted form: <b>plcpstrm(iplsr, flags)</b></p>
<p>This function is used in example 1,20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>iplsr</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of reference stream.</dd> 
<dt><i>flags</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>If <i>flags</i> is set to true the device coordinates are not copied from the reference to current stream.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
