---
title: "ttysig(1)"
name: "ttysig"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttysig/"
description: "ttysig – Serial Line Signal Controller"
---

<p>ttysig – Serial Line Signal Controller</p>
 <h2>SYNOPSIS</h2>
<pre><code>ttysig [options]</code></pre><h2>DESCRIPTION</h2>
<p>Interactively control serial line output signals (Request To Send, Data Terminal Ready), and read the current value of all control signals (Request To Send, Clear To Send, Data Set Ready, Data Terminal Ready, Data Carrier Detect, Ring Indicator).</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>s </b><i>device</i></dt> 
<dd>Specify the serial device used. The default is serial console device &quot;/dev/ttyS0&quot;.  </dd> 
<dt>-<b>D </b><i>value</i></dt> 
<dd>Set the serial control line DTR high if value is non-zero, low otherwise.  </dd> 
<dt>-<b>I</b></dt> 
<dd>Interactive mode.  </dd> 
<dt>-<b>R </b><i>value</i></dt> 
<dd>Set the serial control line RTS high if value is non-zero, low otherwise.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Print serial control line status on stdout. This is performed after -<b>R</b> and -<b>D</b>.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example sets DTR high and RTS low at program start. The user then interactively prints the current control signal values, and then sets DTR low. Since no serial devices are specified, program defaults are used.</p>

<p> <br/> $ ./ttysig -I -D 1 -R 0 <br/> command (D #, R #, r, q): r <br/> RTS: -V <br/> CTS: -V <br/> DSR: -V <br/> DTR: +V <br/> DCD: -V <br/> RI : -V <br/> command (D #, R #, r, q): D 0 <br/> command (D #, R #, r, q):</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kdetect</b>(<b>1</b>), <b>int6kuart</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton</p>
