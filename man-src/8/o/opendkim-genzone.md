---
title: "opendkim-genzone(8)"
name: "opendkim-genzone"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-genzone/"
description: "opendkim-genzone – DKIM public key zone file generation tool"
---

<p><b>opendkim-genzone</b> - DKIM public key zone file generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-genzone [-C address] [-d domain] [-D] [-M] [-E secs] [-F] [-N ns[,...]] [-o file] [-r secs] [-R secs] [-s] [-S] [-t secs] [-T secs] [-u] [-v] [-x conffile] [dataset]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-genzone</b> generates a file suitable for use with <i><a href="/docs/linux/man/8-named/">named</a>(8)</i> to publish a set of public keys.</p>
<p>The <i>dataset</i> parameter should specify a set of data as described in the <i>opendkim(8)</i> man page. It can currently refer to flat files, Sleepycat databases, comma-separated lists, LDAP directories or SQL databases. The <i>dataset</i> may be omitted if a configuration file (via the <i>-x</i> command line flag) is specified referring to a configuration file that sets a <i>KeyTable</i> parameter, in which case that value will be used.</p>
<p>The database contents should be formatted as described for the <i>KeyTable</i> parameter, described in the <i>opendkim.conf(5)</i> man page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-C contact</i></dt> 
<dd>Uses <i>contact</i> as the contact information to be used when an SOA record is generated (see <i>-S</i> below). If not specified, the userid of the executing user and the local hostname will be used; if the executing user can't be determined, &quot;hostmaster&quot; will be used.</dd> 
<dt><i>-d domain</i></dt> 
<dd>Restricts output to those records for which the domain field is the specified <i>domain.</i></dd> 
<dt><i>-D</i></dt> 
<dd>Adds a &quot;._domainkey&quot; suffix to selector names in the zone file.</dd> 
<dt><i>-M</i></dt> 
<dd>Restricts the keys for use in e-mail signing only. The default is to allow the keys to be used for any service.</dd> 
<dt><i>-E secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the default record expiration time. The default is 604800.</dd> 
<dt><i>-F</i></dt> 
<dd>Adds a &quot;._domainkey&quot; suffix and the domainname to selector names in the zone file.</dd> 
<dt><i>-N nslist</i></dt> 
<dd>Specifies a comma-separated list of nameservers, which will be output in NS records before the TXT records. The first nameserver in this list will also be used in the SOA record (if <i>-S</i> is also specified) as the authority hostname.</dd> 
<dt><i>-o file</i></dt> 
<dd>Sends output to the named <i>file</i> rather than standard output.</dd> 
<dt><i>-r secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the zone refresh time. The default is 10800.</dd> 
<dt><i>-R secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the zone retry time. The default is 1800.</dd> 
<dt><i>-s</i></dt> 
<dd>Extends the logic of &quot;-d&quot; to include subdomains.</dd> 
<dt><i>-S</i></dt> 
<dd>Asks for an SOA record to be generated at the top of the output. The content of this output can be controlled using the <i>-E,</i> <i>-r,</i> <i>-R,</i> <i>-T</i> options. The serial number will be generated based on the current time of day.</dd> 
<dt><i>-t ttl</i></dt> 
<dd>Puts a TTL (time-to-live) value of <i>ttl</i> on all records output. The units are in seconds.</dd> 
<dt><i>-T secs</i></dt> 
<dd>When generating an SOA record (see <i>-S</i> below), use <i>secs</i> as the default record TTL time. The default is 86400.</dd> 
<dt><i>-u</i></dt> 
<dd>Produce output suitable for use as input to <b>nsupdate(8).</b></dd> 
<dt><i>-v</i></dt> 
<dd>Increases the verbosity of debugging output written to standard error.</dd> 
<dt><i>-x conffile</i></dt> 
<dd>Names an <i>opendkim.conf(5)</i> file to be read for LDAP-specific parameters when an LDAP dataset is given on the command line. Not required for other dataset types. The default is <i>/etc/opendkim.conf.</i></dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-genzone</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010, 2012, 2014, 2015, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>nsupdate(8),</i> <i>opendkim(8),</i> <i>opendkim.conf(5)</i></p>
