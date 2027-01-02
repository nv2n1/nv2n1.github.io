---
title: "pinot-label(1)"
name: "pinot-label"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinot-label/"
description: "pinot-label – Label files from the command-line"
---

<p>pinot-label – Label files from the command-line</p> <h2>SYNOPSIS</h2>
<pre><code>pinot-label [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>pinot-label - Label files from the command-line</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b>, <b>--get</b></dt> 
<dd>get the labels list for the given file</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>list known labels</dd> 
<dt><b>-r</b>, <b>--reload</b></dt> 
<dd>get the daemon to reload the configuration</dd> 
<dt><b>-s</b>, <b>--set</b></dt> 
<dd>set labels on the given file</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>pinot-label --get /home/fabrice/Documents/Bozo.txt</p>
<p>pinot-label --list</p>
<p>pinot-label --set &quot;[Clowns][Fun][My Hero]&quot; /home/fabrice/Documents/Bozo.txt</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to fabrice.colin@gmail.com</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
