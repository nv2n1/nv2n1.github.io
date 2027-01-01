---
title: "tinydns-edit(8)"
name: "tinydns-edit"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinydns-edit/"
description: "tinydns-edit – edit the (source form of the) database served by tinydns/axfrdns"
---

<p>tinydns-edit – edit the (source form of the) database served by tinydns/axfrdns</p>
 <h2>SYNOPSIS</h2>
<pre><code>tinydns-edit data data.tmp add type name address</code></pre><h2>DESCRIPTION</h2>
<p><b>tinydns-edit</b> edits the <i>data</i> file, which is the source form of the database that is compiled by <b>tinydns-data</b>(8) and that is served by <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) and <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8). The update to <i>data</i> is performed atomically, by first writing the updated database content to the file <i>data.tmp</i> and then renaming <i>data.tmp</i> to <i>data .</i> The two files must, of course, reside on the same volume in order that this can be achieved.</p>
<p>On success, <i>tinydns-edit</i> returns zero. If, for any reason, an error occurs it will exit with a non-zero code and <i>data</i> will not be changed.</p>
<p>With the &quot;add&quot; verb, <i>tinydns-edit</i> appends to the database a record whose type is determined by <i>type ,</i> with the fully-qualified name <i>name</i> and the IP address <i>address .</i> <i>type</i> can be one of:</p>
<dl> 
<dt>ns</dt> 
<dd>A '.' record is created. This record specifies that the domain <i>name</i> is published by a DNS content server that is listening on the IP address <i>address .</i></dd> 
 
<dd>The name of the DNS content server is not directly specifiable. Names are automatically assigned by <i>tinydns-edit</i> itself, following the pattern <i>[a-z].ns.name .</i> <i>tinydns-edit</i> will assign the first letter of the alphabet that is not already used in another '.' or '&amp;' record as the name of a DNS content server. If no letters of the alphabet remain unused, <i>tinydns-edit</i> will fail.</dd> 
 
<dd>If a '.' or '&amp;' record for the domain already exists, proxy DNS servers are allowed to cache the new record for the same length of time as they are allowed to cache the existing records. Otherwise, proxy DNS servers are allowed to cache the record for up to 3 days.</dd> 
<dt>childns</dt> 
<dd>A '&amp;' record is created. This record specifies that queries for names in the domain <i>name</i> should be referred to a (&quot;child&quot;) DNS content server that is listening on the IP address <i>address .</i></dd> 
 
<dd>The name of the DNS content server is not directly specifiable. Names are automatically assigned by <i>tinydns-edit</i> itself, following the pattern <i>[a-z].ns.name .</i> <i>tinydns-edit</i> will assign the first letter of the alphabet that is not already used in another '.' or '&amp;' record as the name of a DNS content server. If no letters of the alphabet remain unused, <i>tinydns-edit</i> will fail.</dd> 
 
<dd>If a '.' or '&amp;' record for the domain already exists, proxy DNS servers are allowed to cache the new record for the same length of time as they are allowed to cache the existing records. Otherwise, proxy DNS servers are allowed to cache the record for up to 3 days.</dd> 
<dt>mx</dt> 
<dd>A '@' record is created. This record specifies that mail to names in the domain <i>name</i> should be sent to an SMTP server that is listening on the IP address <i>address .</i></dd> 
 
<dd>The name of the SMTP server is not directly specifiable. Names are automatically assigned by <i>tinydns-edit</i> itself, following the pattern <i>[a-z].mx.name .</i> <i>tinydns-edit</i> will assign the first letter of the alphabet that is not already used in another '@' record as the name of an SMTP server. If no letters of the alphabet remain unused, <i>tinydns-edit</i> will fail.</dd> 
 
<dd>It is not possible to specify the <i>distance</i> value for the SMTP server. <i>tinydns-edit</i> will leave that field blank, meaning that <i>tinydns-data (8)</i> will use whatever the default value is.</dd> 
 
<dd>If a '@' record for the domain already exists, proxy DNS servers are allowed to cache the new record for the same length of time as they are allowed to cache the existing records. Otherwise, proxy DNS servers are allowed to cache the record for up to 1 day.</dd> 
<dt>host</dt> 
<dd>A '=' record is created, that proxy DNS servers are allowed to cache for up to 1 day. This record specifies that the name <i>name</i> maps to the IP address <i>address</i> and vice versa.</dd> 
 
<dd><i>tinydns-edit</i> will fail if a '=' record already exists that uses either <i>name</i> or <i>address .</i></dd> 
<dt>alias</dt> 
<dd>A '+' record is created, that proxy DNS servers are allowed to cache for up to 1 day. This record specifies that the name <i>name</i> maps to the IP address <i>address</i> but that there is no reverse mapping.</dd> 
 
<dd>Because this is an alias record, <i>tinydns-edit</i> will not fail if there happen to already be existing records that use <i>address .</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tinydns-data(8),</p>
<p>http://cr.yp.to/djbdns.html</p>
 <h2>AUTHOR AND MODIFICATIONS</h2>
<p>This manual page was created by Jonathan de Boyne Pollard on 2001-04-06.</p>
<p>2001-04-26: A new AUTHOR AND MODIFICATIONS section was added. <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8) is now mentioned. The description of how server names were auto-generated was clarified. A cut-and-paste error in the description of the &quot;mx&quot; type was corrected.</p>
