---
title: "dnsbulktest(1)"
name: "dnsbulktest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsbulktest/"
description: "dnsbulktest – A debugging tool for intermittent resolver failures"
---

<p>dnsbulktest – A debugging tool for intermittent resolver failures</p> <h2>SYNOPSIS</h2>
<pre><code>dnsbulktest [OPTION]... IPADDRESS PORT [LIMIT]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsbulktest</b> sends a large amount of different queries (for up to <i>LIMIT</i> different domains) to the nameserver at <i>IPADDRESS</i> on port <i>PORT</i>. It reads the domain names from STDIN in the Alexa topX format and outputs statistics on STDOUT.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help<i>,</i><b> -h</b></b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--quiet<b>,</b><b> -q</b></b></dt> 
<dd>Don't show information on individual queries.</dd> 
<dt><b>--type<b>,</b><b></b></b><i><b>-t</b></i><b><b> &lt;TYPE&gt;</b></b></dt> 
<dd>Query the nameserver for <i>TYPE</i>, A by default.</dd> 
<dt><b>--envoutput<i>,</i><b> -e</b></b></dt> 
<dd>Write results on STDOUT as shell environment variables</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version of dnsbulktest</dd>
</dl><h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
