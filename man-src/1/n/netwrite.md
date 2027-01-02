---
title: "netwrite(1)"
name: "netwrite"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netwrite/"
description: "netwrite – write data transported over network for reading using netread"
---

<p>netwrite – write data transported over network for reading using netread</p> <h2>SYNOPSIS</h2>
<p>netwrite [udp] [-f host ] [-c] [-C algorithm ] [-o file ] [-s] [-b] [-h &lt;n&gt; ] [-H] &lt;n&gt; ] [-q] [-v] [-vv] [-V] [-vV]</p><pre><code>netwrite is part of the netrw package. It is a simple (but powerful) tool for transporting data over the internet, in conjunction with netread(1)</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of <b>netrw</b> is to simplify and speed up file transfers to hosts without an FTP server. It can also be used for uploading data to some other user. It is something like one-way netcat (nc) with some nice features concerning data transfers. Netrw can compute and check message digest (MD5, SHA-1, and some others) of all the data being transferred, it can also print information on progress and average speed. At the end it sums up the transfer.</p> <h2>OPTIONS</h2>
<dl> 
<dt>udp</dt> 
<dd>Changes the default TCP protocol can be changed to UDP.</dd> 
<dt>-f <i>host</i></dt> 
<dd>Works in the firewall mode; connection is initiated by netwrite.</dd> 
<dt>-c</dt> 
<dd>This option is ignored. Transmission checksum is activated by default.</dd> 
<dt>-C <i>algorithm</i></dt> 
<dd>Uses the specified algorithm for checksum. This option also implies <b>-c</b> <br/> . Supported algorithms (the first is default): <i>sha1</i> <i>md5</i> <i>rmd160</i> <i>none</i></dd> 
<dt>-o <i>&lt;file&gt;</i></dt> 
<dd>Writes data to <i>file</i> instead of stdout.</dd> 
<dt>-s</dt> 
<dd>In case -o option is specified, open the file for synchronous I/O. Otherwise, this option has no effect.</dd> 
<dt>-b</dt> 
<dd>print speed in b/s instead of B/s</dd> 
<dt>-h <i>&lt;n&gt;</i></dt> 
<dd>Prints `#' after each <i>n</i> KiB transferred (def. 10485.76).</dd> 
<dt>-H <i>&lt;n&gt;</i></dt> 
<dd>Prints `#' after each <i>n</i> MiB transferred (def. 10.24).</dd> 
<dt>-q</dt> 
<dd>Be quiet.</dd> 
<dt>-v</dt> 
<dd>Be verbose.</dd> 
<dt>-vv</dt> 
<dd>Be very verbose.</dd> 
<dt>-V</dt> 
<dd>Show version.</dd> 
<dt>-vV</dt> 
<dd>Show verbose version.</dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt>0</dt> 
<dd>no errors.</dd> 
<dt>1</dt> 
<dd>some error occured.</dd> 
<dt>2</dt> 
<dd>checksum validation failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>netread</i>(1), /usr/share/doc/netrw/README</p> <h2>AUTHOR</h2>
<p>netwrite was written by Jiri Denemark &lt;jirka@ics.muni.cz&gt;. For more information, visit <i>http://www.fi.muni.cz/~xdenemar/netrw</i></p>
<p>This manual page was written by Kumar Appaiah &lt;akumar@ee.iitm.ac.in&gt;, for the Debian project (but may be used by others).</p>
