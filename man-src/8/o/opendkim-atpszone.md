---
title: "opendkim-atpszone(8)"
name: "opendkim-atpszone"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-atpszone/"
description: "opendkim-atpszone – DKIM ATPS zone file generation tool"
---

<p><b>opendkim-atpszone</b> - DKIM ATPS zone file generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-atpszone [-A] [-C address] [-E secs] [-h hash] [-N ns[,...]] [-o file] [-r secs] [-R secs] [-S] [-t secs] [-T secs] [-u domain] [-v] [dataset]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-atpszone</b> generates a file suitable for use with <i><a href="/docs/linux/man/8-named/">named</a>(8)</i> to publish a set of domains authorized as third-party signers for a local domain.</p>
<p>The <i>dataset</i> parameter should specify a set of data as described in the <i>opendkim(8)</i> man page. It can currently refer to flat files, Sleepycat databases, comma-separated lists, LDAP directories or SQL databases. The keys in the named database are assumed to comprise a set of domains that are to be advertised using the experimental Authorized Third-Party Signers protocol as permitted to sign mail using DKIM on behalf of the local domain. Values in the database are not used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-A</i></dt> 
<dd>Adds a &quot;._atps&quot; suffix to records in the zone file.</dd> 
<dt><i>-C contact</i></dt> 
<dd>Uses <i>contact</i> as the contact information to be used when an SOA record is generated (see <i>-S</i> below). If not specified, the userid of the executing user and the local hostname will be used; if the executing user can't be determined, &quot;hostmaster&quot; will be used.</dd> 
<dt><i>-E secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the default record expiration time. The default is 604800.</dd> 
<dt><i>-h hash</i></dt> 
<dd>Specifies which SHA hash algorithm to use. Must be one of &quot;none&quot;, &quot;sha1&quot; and &quot;sha256&quot;, with &quot;sha256&quot; being the default if it is available.</dd> 
<dt><i>-N nslist</i></dt> 
<dd>Specifies a comma-separated list of nameservers, which will be output in NS records before the TXT records. The first nameserver in this list will also be used in the SOA record (if <i>-S</i> is also specified) as the authority hostname.</dd> 
<dt><i>-o file</i></dt> 
<dd>Sends output to the named <i>file</i> rather than standard output.</dd> 
<dt><i>-r secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the zone refresh time. The default is 10800.</dd> 
<dt><i>-R secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the zone retry time. The default is 1800.</dd> 
<dt><i>-S</i></dt> 
<dd>Asks for an SOA record to be generated at the top of the output. The content of this output can be controlled using the <i>-E,</i> <i>-r,</i> <i>-R,</i> <i>-T</i> options. The serial number will be generated based on the current time of day.</dd> 
<dt><i>-t ttl</i></dt> 
<dd>Puts a TTL (time-to-live) value of <i>ttl</i> on all records output. The units are in seconds.</dd> 
<dt><i>-T secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the default record TTL time. The default is 86400.</dd> 
<dt><i>-u domain</i></dt> 
<dd>Produce output suitable for use as input to <b>nsupdate(8)</b> to add ATPS records to the named <i>domain.</i></dd> 
<dt><i>-v</i></dt> 
<dd>Increases the verbosity of debugging output written to standard error.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-atpszone</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011, 2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>nsupdate(8),</i> <i>opendkim(8),</i> <i>opendkim.conf(5)</i></p>
