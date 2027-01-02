---
title: "hab_log_parser(1)"
name: "hab_log_parser"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hab_log_parser/"
description: "hab_log_parser – read and parse HAB audit events from NXP i.MX processors"
---

<p>hab_log_parser – read and parse HAB audit events from NXP i.MX processors</p> <h2>SYNOPSIS</h2>
<pre><code>hab_log_parser [--sdp device | --input-bin file | --input-ascii file] [--output file] [--verbose]</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>hab_log_parser</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.8 for usage, and to the High Assurance Boot Version 4 API Reference Manual RM00298 section 4 for structures contained in <i>image</i>. The user guide and the reference manual can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>hab_log_parser</b> is a tool to read HAB persisntent memory dumps from OCRAM of NXP i.MX SoCs through USB or files and print the parsed HAB events.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--sdp</b> <i>device</i></dt> 
<dd>Select Serial Downloader Protocol (SDP) mode for download over USB. Requires specifying the device type. Can be one of <b>imx6s</b>, <b>imx6dl</b>, <b>imx6q</b>, <b>imx6d</b>, <b>imx6qp</b>, <b>imx6dp</b>, <b>imx6sl</b>, <b>imx6sll</b>, <b>imx6sx</b>, <b>imx6ul</b>, <b>imx6ull</b>, <b>imx7s</b>, <b>imx7d</b>, <b>imx7ulpa7</b>, <b>imx7ulpm4</b>, <b>imx8mq</b>, <b>imx8mm</b>, <b>imx8mn</b>, <b>imx8mp</b>.</dd> 
<dt><b>-b</b>, <b>--input-bin</b> <i>file</i></dt> 
<dd>Read HAB4 persistent memory content dump from binary file.</dd> 
<dt><b>-a</b>, <b>--input-ascii</b> <i>file</i></dt> 
<dd>Read HAB4 persistent memory content dump from ASCII file.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>file</i></dt> 
<dd>Specify file where to save parsed output. If not provided, logs will be printed to stdout.</dd> 
<dt><b>-b</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Parsing memory dumps</h3>
<p>Memory dumps may for example be retrieved from u-boot console with the md.b command, or by using JTAG debubggers.</p>
<p>To read persistant memory from an i.MX 6s SoC over USB and save parsed logs to text file.</p>

<pre>  hab_log_parser -s imx6s -o hab_log_parsed.txt
</pre>
<p>To read binary file containing a memory dump and save parsed logs to text file:</p>

<pre>  hab_log_parser -b hab4_pers.bin -o hab_log_parsed.txt
</pre>
