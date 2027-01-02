---
title: "lsmtd(8)"
name: "lsmtd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsmtd/"
description: "lsmtd – list memory technology devices"
---

<p>lsmtd – list memory technology devices</p> <h2>SYNOPSIS</h2>
<pre><code>lsmtd [options] [device...]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsmtd</b> lists information about all available or the specified MTD and UBI devices. The <b>lsmtd</b> command reads the <b>sysfs</b> filesystem to gather information. Alternatively, the <b>procfs</b> filesystem and ioctl interfaces are used, should the sysfs filesystem not be available.</p>
<p>The command prints all MTD and UBI devices in a pretty-printed list format by default.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> in environments where a stable output is required.</p>
<p>Use <b>lsmtd --help</b> to get a list of all available columns.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>,<b> --bytes</b></dt> 
<dd>Print columns with size quantities (e.g. erase block size) in bytes instead of a human-readable format.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display a help text and exit.</dd> 
<dt><b>-i</b>,<b> --ascii</b></dt> 
<dd>Only use ascii characters for pretty printing.</dd> 
<dt><b>-J</b>,<b> --json</b></dt> 
<dd>Use JSON output format. All potentially unsafe characters in string values are escaped with JSON escape sequences or hex-escaped (\u&lt;code&gt;).</dd> 
<dt><b>-l</b>,<b> --list</b></dt> 
<dd>Use a pretty-printed list output format (default).</dd> 
<dt><b>-m</b>,<b> --no-ubi</b></dt> 
<dd>Do not display information about UBI devices or volumes.</dd> 
<dt><b>-n</b>,<b> --noheadings</b></dt> 
<dd>Do not print column headings when using raw or list output format.</dd> 
<dt><b>-o</b>,<b> --output </b><i>list</i></dt> 
<dd>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns. <p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g. <b>lsmtd -o +EB-SIZE</b>).</p> </dd> 
<dt><b>-O</b>,<b> --output-all </b></dt> 
<dd>Output all available columns.</dd> 
<dt><b>-P</b>,<b> --pairs</b></dt> 
<dd>Produce output in the form of key=&quot;value&quot; pairs. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</dd> 
<dt><b>-r</b>,<b> --raw</b></dt> 
<dd>Produce output in raw format. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</dd> 
<dt><b>-u</b>,<b> --si-units</b></dt> 
<dd>Display human readable sizes as powers of ten rather than powers of two.</dd> 
<dt><b>-V</b>,<b> --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-x</b>,<b> --sort </b><i>column</i></dt> 
<dd>Sort output lines by <i>column</i>.</dd>
</dl> <h2>NOTES</h2>
<p>If the <b>--bytes</b> option is not specified, the JSON output format prints sizes as string values even if they do not have a suffix.</p> <h2>AUTHORS</h2>
<pre>David Oberhollenzer &lt;david.oberhollenzer@sigma-star.at&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report mtd-utils bugs to the Linux mtd mailing list.</p>
<dl> 
<dt>Linux mtd mailing list: &lt;linux-mtd@lists.infradead.org&gt;</dt> 
 
<dt>Linux mtd home page: &lt;http://www.linux-mtd.infradead.org/&gt;</dt> 

</dl> <h2>AVAILABILITY</h2>
<p>The lsmtd command is part of the mtd-utils package and is available from ftp://ftp.infradead.org/pub/mtd-utils/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 David Oberhollenzer - sigma star gmbh <br/> License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl2.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1)</p>
