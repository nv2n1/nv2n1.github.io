---
title: "whob(8)"
name: "whob"
section: "8"
letter: "w"
url: "/docs/linux/man/8-whob/"
description: "whob – display whois-type information of interest to Internet operators"
---

<p><code>whob</code> – display whois-type information of interest to Internet operators</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>whob</code></td> <td>[<code>-AaCcgNnOopPRrstuVv</code>] [<code>-h</code> <var>server</var>] [<code>-w</code> <var>server</var>] [<code>-f</code> <var>file</var>] <var>query</var> | <var>me</var> | <var>whoami</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>whob</code> queries various sources of whois information for data of interest to network operators and their tracing and debugging tools.</p>
<p><code>whob</code> output is designed to be easily parsed, or better yet, its functionality can be added directly into your programs (see whois.h).</p>
<p>The only mandatory parameter is the target host name or IP address. Options toggle the display of additional data or change the sources used to obtain it.</p>
<p>One key advantage of <code>whob</code> is its lookup of ASN information derived from the global Internet routing table itself, as opposed to relying solely on what has been registered in the RADB/IRR (see below). This data is, by default, sourced from the global pWhoIs service. See www.pwhois.org.</p>
<p>Options:</p>
<dl> 
<dt><code>-A</code> <var>ASN</var></dt> 
<dd>Display all routing advertisements transiting the respective ASN. The ASN may be supplied as the target argument, or a hostname or IP address may be supplied and <code>whob</code> will resolve the ASN automatically.</dd> 
<dt><code>-a</code> <var>ASN</var></dt> 
<dd>Display all routing advertisements made by the respective Origin-AS. The Origin-AS may be supplied as the target argument, or a hostname or IP address may be supplied and <code>whob</code> will resolve the ASN automatically.</dd> 
<dt><code>-P</code> <var>prefix</var></dt> 
<dd>Display all routing advertisements related to the CIDR prefix supplied.</dd> 
<dt><code>-N</code> <var>ASN</var></dt> 
<dd>Display all networks registered to the ASN supplied.</dd> 
<dt><code>-O</code> <var>ASN</var></dt> 
<dd>Display all contact information on file for the ASN supplied.</dd> 
<dt><code>-g</code></dt> 
<dd>Disable GIGO mode. By popular request, <code>whob</code> takes input directly from the command line and passes it without modification to pWhoIs or whatever whois server is requested (<code>-h</code>). The exact output is returned without any parsing. To enable parsing and the other useful options, disable GIGO mode with <code>-g</code>.</dd> 
<dt><code>-R</code></dt> 
<dd>Display the Origin-AS on record at the RADB/IRR (Routing Arbiter Database/Internet Routing Registry) in addition to the Origin-AS provided by the prefix-based whois data source.</dd> 
<dt><code>-n</code></dt> 
<dd>Display the network name on record with the IP network allocation registry (ARIN, RIPE, APNIC, etc.).</dd> 
<dt><code>-o</code></dt> 
<dd>Suppress display of the organization name on file at the registrar. By default the organization name is shown; this flag hides it.</dd> 
<dt><code>-p</code></dt> 
<dd>Display the AS-Path from the perspective of the current pWhoIs server. The pWhoIs server may automatically exclude the initial, least-specific ASN received from the operator of the network to which it is connected (unless that ASN is the only/origin ASN or has multiple peers). This AS-Path is subjective. If you rely on it and want AS-Paths that correspond to your own network infrastructure, consider running your own pWhoIs server. See the <code>-w</code> option and www.pwhois.org.</dd> 
<dt><code>-t</code></dt> 
<dd>Display the date the route was last cached by the pWhoIs server.</dd> 
<dt><code>-u</code></dt> 
<dd>Display dates in UTC/GMT instead of local time. Implies <code>-t</code> (enables cache-date display as a side effect).</dd> 
<dt><code>-h</code> <var>server</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-w</code> <var>server</var></dt> 
<dd>Override the source of prefix-based whois data. Both flags are equivalent: each sets the pWhoIs-compatible server to query instead of the default pWhoIs host. Accepts a hostname or IP address.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Read from <var>file</var> and submit its contents as bulk input to pWhoIs. Pass ‘-’ as <var>file</var> to read from stdin. Input is buffered and subject to the constraints of the current pWhoIs server. Output is written to stdout (which may be redirected) and will not be parsed. Additional instructions to pWhoIs may be placed at the beginning of the file, but will only apply to the first buffer of input. The first (left-most) field on each line must be the IP address; lines may be up to 255 characters long.</dd> 
<dt><code>-c</code></dt> 
<dd>Use Cymru's whois server instead of pWhoIs for interactive queries. When used with <code>-f</code>, uses Cymru for bulk file resolution. See www.cymru.com for details.</dd> 
<dt><code>-C</code></dt> 
<dd>Use Cymru's whois server for bulk file resolution (implies <code>-f</code>). This is the explicit bulk-Cymru mode; interactive queries are unaffected.</dd> 
<dt><code>-r</code></dt> 
<dd>Use RIPE NCC RIS instead of pWhoIs. When used with <code>-f</code>, uses RIPE NCC riswhois for bulk file resolution. See www.ripe.net/projects/ris/.</dd> 
<dt><code>-s</code></dt> 
<dd>Display the version and status of the pWhoIs server and exit.</dd> 
<dt><code>-V</code></dt> 
<dd>Display verbose/debug output. Repeat for additional verbosity (<code>-VV</code>, <code>-VVV</code>).</dd> 
<dt><code>-v</code></dt> 
<dd>Display version information and exit.</dd> 
<dt><var>me</var> | <var>whoami</var></dt> 
<dd>Display this host's public IP address and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Basic query returning ASN, prefix, net name, and org name:</p>

<p><code>whob 1.2.3.4</code></p>
<p>Query with AS-Path and net name displayed, GIGO mode disabled:</p>

<p><code>whob -gnp 1.2.3.4</code></p>
<p>Bulk file resolution using Cymru:</p>

<p><code>whob -Cf iplist.txt</code></p>
<p>Display this host's public IP:</p>

<p><code>whob me</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-whois/">whois</a>(1), lft(8)</p> <h2>HISTORY</h2>
<p>The <code>whob</code> command first appeared in 2004. This whois framework has been a component of LFT since 2002.</p> <h2>AUTHORS</h2>
<p>Victor Oppleman and <br/> Eugene Antsilevitch.</p> <h2>BUGS</h2>
<p>To report bugs, send e-mail to ⟨whob@oppleman.com⟩.</p>
