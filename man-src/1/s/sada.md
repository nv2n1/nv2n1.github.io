---
title: "sada(1)"
name: "sada"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sada/"
description: "sada – slave authorization/deauthorization"
---

<p>sada – slave authorization/deauthorization</p>
 <h2>SYNOPSIS</h2>
<pre><code>sada [options] [...]</code></pre> <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired. -<b>q</b> Suppresses status messages on stderr.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl>  <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>Powerline Firmware Technical Reference Manual</i> for more information about MDU powerline configuration.</p>
 <h2>DISCLAIMER</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>mdustats</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
