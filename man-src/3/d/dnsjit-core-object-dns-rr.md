---
title: "dnsjit.core.object.dns.rr(3)"
name: "dnsjit-core-object-dns-rr"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-dns-rr/"
description: "dnsjit.core.object.dns.rr – Container of a DNS resource record"
---

<p>dnsjit.core.object.dns.rr – Container of a DNS resource record</p> <h2>DESCRIPTION</h2>
<p>The object that describes a DNS resource record.</p> <h3>Attributes</h3>
<dl> 
<dt>have_type</dt> 
<dd>Set if there is a type.</dd> 
<dt>have_class</dt> 
<dd>Set if there is a class.</dd> 
<dt>have_ttl</dt> 
<dd>Set if there is a ttl.</dd> 
<dt>have_rdlength</dt> 
<dd>Set if there is a rdlength.</dd> 
<dt>have_rdata</dt> 
<dd>Set if there is resource record data.</dd> 
<dt>have_rdata_labels</dt> 
<dd>Set if there are any labels within the rdata.</dd> 
<dt>have_padding</dt> 
<dd>Set if there is padding.</dd> 
<dt>type</dt> 
<dd>The type.</dd> 
<dt>class</dt> 
<dd>The class.</dd> 
<dt>ttl</dt> 
<dd>The TTL.</dd> 
<dt>rdlength</dt> 
<dd>The resource record data length.</dd> 
<dt>labels</dt> 
<dd>The number of labels found in the record.</dd> 
<dt>rdata_offset</dt> 
<dd>The offset within the payload for the resource record data.</dd> 
<dt>rdata_labels</dt> 
<dd>The number of labels found inside the resource record data.</dd> 
<dt>padding_offset</dt> 
<dd>The offset within the payload where the padding starts.</dd> 
<dt>padding_length</dt> 
<dd>The length of the padding.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Rr.new</b>()</dt> 
<dd>Create a new resource record.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.dns</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
