---
title: "atraceroute(1)"
name: "atraceroute"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atraceroute/"
description: "ripe-atlas – command-line client for RIPE Atlas"
---

<p>ripe-atlas – command-line client for RIPE Atlas</p> <h2>SYNOPSIS</h2>
<pre><code>ripe-atlas command arguments
adig arguments
ahttp arguments
antp arguments
aping arguments
asslcert arguments
atraceroute arguments</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ripe-atlas</b>,<b> adig</b>,<b> ahttp</b>,<b> antp</b>,<b> aping</b>,<b> asslcert </b>and<b> atraceroute</b> commands.</p>
<p><b>ripe-atlas</b> is the official command-line client for the <b>RIPE</b> <b>Atlas</b>[<i>1</i>] internet measurement system. <b>RIPE Atlas</b> uses a globally distributed network of probes to measure Internet connectivity and reachability, providing an overview of the state of the Internet in real time.</p>
<p><b>ripe-atlas</b> allows the creation of DNS, HTTP, NTP, Ping, SSL and traceroute measurements, retrieval of measurement results and reports and queries about probes. The <b>a</b><i>*</i> commands are convenience aliases:</p> <dl> 
<dt><b>adig</b></dt> 
<dd>is an alias for <b>ripe-atlas measure dns</b></dd> 
<dt><b>ahttp</b></dt> 
<dd>is an alias for <b>ripe-atlas measure http</b></dd> 
<dt><b>antp</b></dt> 
<dd>is an alias for <b>ripe-atlas measure ntp</b></dd> 
<dt><b>aping</b></dt> 
<dd>is an alias for <b>ripe-atlas measure ping</b></dd> 
<dt><b>asslcert</b></dt> 
<dd>is an alias for <b>ripe-atlas measure sslcert</b></dd> 
<dt><b>atraceroute</b></dt> 
<dd>is an alias for <b>ripe-atlas measure traceroute</b></dd>
</dl>  <h2>COMMANDS</h2>
<p><b>ripe-atlas</b> accepts the following commands:</p> <dl> 
<dt><b>measure</b> <i>dns</i>|<i>http</i>|<i>ntp</i>|<i>ping</i>|<i>sslcert</i>|<i>traceroute</i> [<i>options</i>]</dt> 
<dd>Create a new measurement of a specified type.</dd> 
<dt><b>measurement-search</b> [<i>options</i>]</dt> 
<dd>Fetch and print measurements fulfilling specified criteria.</dd> 
<dt><b>measurement-info</b> <i>id</i></dt> 
<dd>Return the metadata for a single measurement.</dd> 
<dt><b>configure</b> [<i>options</i>]</dt> 
<dd>Configure the ripe-atlas tool.</dd> 
<dt><b>probe-search</b> [<i>options</i>]</dt> 
<dd>Fetch and print probes fulfilling specified criteria.</dd> 
<dt><b>probe-info</b> <i>id</i></dt> 
<dd>Return the metadata for a single Atlas probe.</dd> 
<dt><b>go</b> <i>measurement_id</i></dt> 
<dd>Open a measurement's web page in a browser.</dd> 
<dt><b>report</b> <i>measurement_id</i> [<i>options</i>]</dt> 
<dd>Report the results of a measurement.</dd> 
<dt><b>stream</b> <i>measurement_id</i> [<i>options</i>]</dt> 
<dd>Report the results of a measurement in real time using a stream.</dd>
</dl> <p>To see the available options for each command, use:</p>
<dl> 
 
<dd><b>ripe-atlas</b> <i>command</i> <b>--help</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation of the RIPE Atlas tools is provided in HTML form in the <b>ripe-atlas-tools-doc</b> Debian package.</p>
 <h2>NOTES</h2>
<p><b>1.</b> RIPE Atlas: https://atlas.ripe.net/</p>
 <h2>AUTHOR</h2>
<p>The RIPE Atlas tools are developed by RIPE NCC.</p>
<p>This manpage was written by Apollon Oikonomopoulos &lt;apoikos@debian.org&gt; for the Debian project (but may be used by others).</p>
