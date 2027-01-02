---
title: "dnsjit.core.object.dns.q(3)"
name: "dnsjit-core-object-dns-q"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-dns-q/"
description: "dnsjit.core.object.dns.q – Container of a DNS question"
---

<p>dnsjit.core.object.dns.q – Container of a DNS question</p> <h2>DESCRIPTION</h2>
<p>The object that describes a DNS question.</p> <h3>Attributes</h3>
<dl> 
<dt>have_type</dt> 
<dd>Set if there is a type.</dd> 
<dt>have_class</dt> 
<dd>Set if there is a class.</dd> 
<dt>type</dt> 
<dd>The type.</dd> 
<dt>class</dt> 
<dd>The class.</dd> 
<dt>labels</dt> 
<dd>The number of labels found in the question.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Q.new</b>(size)</dt> 
<dd>Create a new question.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.dns</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
