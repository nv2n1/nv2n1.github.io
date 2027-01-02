---
title: "dnsjit.core.object.dns.label(3)"
name: "dnsjit-core-object-dns-label"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-dns-label/"
description: "dnsjit.core.object.dns.label – Container of a DNS label"
---

<p>dnsjit.core.object.dns.label – Container of a DNS label</p> <h2>DESCRIPTION</h2>
<p>The object that describes a DNS label. To extract a domain name label first check that <i>have_dn</i> is set, then use <i>offset + 1</i> to indicate where in the payload the label start and <i>length</i> for how many bytes long it is.</p> <h3>Attributes</h3>
<dl> 
<dt>is_end</dt> 
 
<dt>have_length</dt> 
<dd>Set if there is a length.</dd> 
<dt>have_offset</dt> 
<dd>Set if there is an offset.</dd> 
<dt>have_extension_bits</dt> 
<dd>Set if there is extension bits.</dd> 
<dt>have_dn</dt> 
<dd>Set if the label contained a domain name.</dd> 
<dt>extension_bits</dt> 
<dd>The extension bits.</dd> 
<dt>length</dt> 
<dd>The length of the domain name.</dd> 
<dt>offset</dt> 
<dd>If <i>have_dn</i> is set then this contains the offset within the payload to where this label start otherwise it contains the offset to another label.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Label.new</b>(size)</dt> 
<dd>Create a new array of labels.</dd> 
<dt><b>Label.tostring</b>(dns, labels, num_labels, offset_labels)</dt> 
<dd>Returns labels as a string and an offset to the next label. Takes argument <i>labels</i>, an array of labels returned by any of the parse functions, and <i>num_labels</i>, number of labels in the array. Optional <i>offset_labels</i> can be used to skip labels at the start. The return string may be nil if the first label was an offset. The return offset may be nil if the last label was an extension bits or end marker.</dd> 
<dt><b>Label.torfc1035</b>(dns, labels, num_labels, offset_labels)</dt> 
<dd>Returns a RFC1035 domain name of the labels and an offset to the next label. Takes argument <i>labels</i>, an array of labels returned by any of the parse functions, and <i>num_labels</i>, number of labels in the array. Optional <i>offset_labels</i> can be used to skip labels at the start. The return string may be nil if the first label was an offset. The return offset may be nil if the last label was an extension bits or end marker.</dd> 
<dt><b>Label.tooffstr</b>(dns, labels, num_labels, offset_labels)</dt> 
<dd>Returns labels as a string which also includes a textual notation of the offset in the form of <i>&lt;offset&gt;label</i>. Takes argument <i>labels</i>, an array of labels returned by any of the parse functions, and <i>num_labels</i>, number of labels in the array. Optional <i>offset_labels</i> can be used to skip labels at the start.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.dns</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
