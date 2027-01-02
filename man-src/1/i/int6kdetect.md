---
title: "int6kdetect(1)"
name: "int6kdetect"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6kdetect/"
description: "int6kdetect – Qualcomm Atheros UART Device Detector"
---

<p>int6kdetect – Qualcomm Atheros UART Device Detector</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6kdetect [options] [...]</code></pre><h2>DESCRIPTION</h2>
<p>None.</p>
 <h2>COMMENTS</h2>
<p>None.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b></dt> 
<dd>Assume device is in command mode. This reduces the amount of time needed to detect serial device settings.  </dd> 
<dt>-<b>l </b><i>tty</i></dt> 
<dd>Communicate with the local powerline device over the named serial interface on the local host. The program default is &quot;/dev/ttyUSB0&quot; for Linux and &quot;com1:&quot; for Windows. The program default is replaced if environment variable <b>PLCUART</b> is defined. This option over-rides those default settings.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppress progress and error information on stderr.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Display actual serial line commands and responses on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros serial line commands are proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify command line syntax or command functionality in future firmware releases without any obligation to notify or compensate product or program users.</p>
 <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kbaud</b>(<b>1</b>), <b>int6kuart</b>(<b>1</b>), <b>ttysig</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton</p>
