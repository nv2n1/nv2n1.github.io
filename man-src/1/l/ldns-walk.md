---

title: "ldns-walk(1)"
name: "ldns-walk"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-walk/"
description: "ldns-walk – Retrieve the contents of a DNSSEC signed zone"
---

<p>ldns-walk – Retrieve the contents of a DNSSEC signed zone</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-walk [ OPTION ] ZONE</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-walk</b> is used to retrieve the contents of a DNSSEC signed zone. It does this through NSEC-walking (following the chain of NSEC records) and 'guessing' the next non-existent owner name for each NSEC.</p>
<p>Note that it might get stuck on some wildcard records when used through a caching forwarder. This problem can be circumvented by querying the authoritative nameserver directly (with the @ argument).</p>
<p>Of course the nameserver that is used must be DNSSEC-aware.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Use only IPv4.  </dd> 
<dt><b>-6</b></dt> 
<dd>Use only IPv6.  </dd> 
<dt><b>-f</b></dt> 
<dd>Do a 'full' zone walk; by default, ldns-walk will only show the names, and types present at those names. If this option is given, all resource records will be printed.  </dd> 
<dt><b>-s</b> <i>name</i></dt> 
<dd>Start the walk with this owner name. Useful when continuing the walk for a large zone.  </dd> 
<dt><b>-v</b> <i>verbosity</i></dt> 
<dd>Verbosity level [1-5].  </dd> 
<dt><b>@</b> <i>nameserver</i></dt> 
<dd>Send the queries to this nameserver.  </dd>
</dl> <h2>BUGS</h2>
<p>The full zone walk function is not complete yet, it does not correctly print delegation records</p>
 <h2>AUTHOR</h2>
<p>Written by Jelte Jansen as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
