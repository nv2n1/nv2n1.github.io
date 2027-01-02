---
title: "ttycat(1)"
name: "ttycat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttycat/"
description: "ttycat – Serial Line Output Utility"
---

<p>ttycat – Serial Line Output Utility</p>
 <h2>SYNOPSIS</h2>
<p>ttycat [options] [file] [file] [&gt;stdout]</p><p>ttycat [options] [&lt;stdin] [&gt;stdout]</p><h2>DESCRIPTION</h2>
<p>Copy one or more files to a serial device. This program is similar to traditional <b>cat</b> utility but expects stdout to be a serial tty device. It will configure stdout before writing and will restore the original configuration afterwards. It can be used to send data to the local Atheros UART-enabled powerline device. If the remote powerline device is not UART-enabled, use program <b>edru</b> to capture and display arriving at the remote host and program <b>edsu</b> to send files in the opposite direction.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>COMMENTS</h2>
<p>This program only supports the <b>Linux</b> and <b>MacOSX</b> platforms, at present.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>s </b><i>speed</i></dt> 
<dd>The serial baud rate. Supported baud rates are <b>0</b>, <b>50</b>, <b>75</b>, <b>110</b>, <b>134</b>, <b>150</b>, <b>200</b>, <b>300</b>, <b>600</b>, <b>1200</b>, <b>1800</b>, <b>2400</b>, <b>4800</b>, <b>9600</b>, <b>19200</b>, <b>38400</b>, <b>57600</b>, <b>115200</b>, <b>230400</b>, <b>460800</b>, <b>500000</b> and <b>921600</b>.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an input file. No assumptions are made about the file based on the filename or extension. Input files are not modified.  </dd> 
<dt><i>stdout</i></dt> 
<dd>The name of a serial output device. A error will occur if the device is not a true tty device according as determined by the <b>isatty</b> function. Depending on the amount of input data and the baud rate, serial output may take several seconds or several minutes.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command copies files <b>abc.txt</b> and <b>def.bin</b> to stdout which must be an active serial device or an error will occur.</p>

<p> <br/> # ttycat abc.txt def.bin &gt; /dev/ttyUSB1</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>edru</b>(<b>1</b>), <b>edsu</b>(<b>1</b>), <b>int6kuart</b>(<b>1</b>),</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
