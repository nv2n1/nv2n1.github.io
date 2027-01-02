---
title: "comedi_config(8)"
name: "comedi_config"
section: "8"
letter: "c"
url: "/docs/linux/man/8-comedi_config/"
description: "comedi_config – COMEDI configuration utility"
---

<p>comedi_config – COMEDI configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>comedi_config [OPTION]... /dev/comediN driver [param1[,param2]...]
comedi_config [OPTION]... -r /dev/comediN</code></pre><h2>DESCRIPTION</h2>
<p><b>comedi_config</b> is used to configure <b>comedi</b> drivers. You must have <b>comedi</b> support compiled into your kernel or loaded as a separate module in order to use this utility. Each control and measurement device is associated with a particular <b>comedi</b> device file <b>/dev/comedi</b>N, where N is 0,1,2,3, etc. <b>comedi_config</b> allows you to associate a particular driver and device with a <b>comedi</b> device file, and also configure driver parameters for the particular device.</p>
<p><b>comedi_config</b> can be used with optional parameters which are driver dependent. Parameters are specified by comma-delimited list of integers. The integers may be expressed as decimal, hexadecimal (starting with 0x) or octal (stating with 0). In addition, a parameter may be left blank, indicating 0. PCI-based devices typically require no parameters, although some allow you to specify the bus and slot of the card to configure as the first two parameters. ISA-based devices typically use the first and second parameters to indicate I/O base address and interrupt level.</p>
<p>More information about the parameters required by individual drivers can be found in the <b>comedi</b> documentation, in the file <b>drivers.txt</b>, and in the <a href="http://www.comedi.org/doc/lowleveldrivers.html">Kernel drivers</a> section of the <a href="http://www.comedi.org/doc/index.html"><b>Comedilib</b> manual</a>.</p>

 <h2>OPTIONS</h2>
<p><b>comedi_config</b> recognizes the following options:</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print output while running.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose output while running.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>Remove (unconfigure) previously configured device.</dd> 
<dt><b>--read-buffer</b> <i>size</i></dt> 
<dd>Set read buffer size to <i>size</i> kilobytes. The default size is 64k.</dd> 
<dt><b>--write-buffer</b> <i>size</i></dt> 
<dd>Set write buffer size to <i>size</i> kilobytes. The default size is 64k.</dd> 
<dt><b>--subdevice-buffer</b> <i>num</i>,<i>size</i>[,<i>num</i>,<i>size</i>]...</dt> 
<dd>Set subdevice <i>num</i> buffer size to <i>size</i> kilobytes. More than one <i>num</i>,<i>size</i> pair may be specified, and the option may be used several times.</dd> 
<dt><b>-i</b>, <b>--init-data</b>, <b>--init-data0</b> <i>file</i></dt> 
<dd>Upload initialization data (typically firmware) from <i>file</i> to board.</dd> 
<dt><b>--init-data1</b> <i>file</i></dt> 
 
<dt><b>--init-data2</b> <i>file</i></dt> 
 
<dt><b>--init-data3</b> <i>file</i></dt> 
<dd>Some drivers require more than one file for initialization data. Use these options to specify additional initialization data files. See the driver-specific documentation for further details.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>[This section has not been implemented yet.]</p>
<p>A list of device configurations can be put into the file <b>/etc/comedi.conf</b>. This file takes the form:</p>

<pre>&lt;device&gt; &lt;driver&gt; &lt;param1&gt;,&lt;param2&gt;,...
</pre>
<p>These configurations will be read and performed when the switch <b>-a</b> is used. This is potentially useful when run from an initialization script.</p>
 <h2>EXAMPLES</h2>
<p>A National Instruments PCI-MIO E series board can be configured to use /dev/comedi0 using the command:</p>

<pre>comedi_config /dev/comedi0 ni_pcimio
</pre>
<p>A National Instruments AT-MIO E series board can be configured to use /dev/comedi3 using the command:</p>

<pre>comedi_config /dev/comedi3 ni_atmio 0x220,3
</pre>
<p>This tells the driver that the board is configured for I/O base 0x220 and IRQ 3.</p>
 <h2>ADDITIONAL INFORMATION</h2>
<p>Additional documentation may be found in the <a href="http://www.comedi.org/doc/install.html">Configuration section</a> of the <a href="http://www.comedi.org/doc/index.html"><b>Comedilib</b> manual</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>comedi</b>(7)</p>
 <h2>VERSION</h2>
<p>0.11.x</p>
 <h2>AUTHOR</h2>
<p><a href="mailto:ds@schleef.org">David Schleef</a></p>
