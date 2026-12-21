---

title: "lsb_release(1)"
name: "lsb_release"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsb_release/"
description: "lsb_release – print distribution-specific information (minimal implementation)."
---

<p>lsb_release – print distribution-specific information (minimal implementation).</p> <h2>SYNOPSIS</h2>
<pre><code>lsb_release [options]</code></pre><h2>DESCRIPTION</h2>
<p>This is a bare-bones version of the <b>lsb_release</b> command, implemented as a tiny POSIX shell script (less than 100 lines of commented code).</p>
<p>Instead of using LSB packages, this version of <b>lsb_release</b> uses the information in <i>/etc/os-release</i> and <i>/usr/lib/os-release</i>. Nevertheless, the output of this version is byte-for-byte compatible with the Python-based version provided by Debian and its derivatives.</p>
<p>Using this implementation it is possible to avoid installing Python in a base OS image while still retaining compatibility with older scripts that expect <b>lsb_release</b> to exist.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (&quot;--&quot;). A summary of options are included below.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message with a list of options and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show LSB modules this system supports.</dd> 
<dt><b>-i</b>, <b>--id</b></dt> 
<dd>Show distributor ID.</dd> 
<dt><b>-d</b>, <b>--description</b></dt> 
<dd>Show description of this distribution.</dd> 
<dt><b>-r</b>, <b>--release</b></dt> 
<dd>Show release number of this distribution.</dd> 
<dt><b>-c</b>, <b>--codename</b></dt> 
<dd>Show code name of this distribution.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Show all of the above information.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Show requested information in short format.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/os-release</i></dt> 
<dd>Distribution-provided file with operating system identification data.</dd> 
<dt><i>/etc/os-release</i></dt> 
<dd>Machine-specific file with operating system identification data. If present, <i>/etc/os-release</i> is read instead of <i>/usr/lib/os-release</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Gioele Barabucci &lt;https://gioele.io&gt;</p> <h2>LICENSE</h2>
<p>This implementation of <b>lsb_release</b> is free software released under the terms of the ISC license.</p>
