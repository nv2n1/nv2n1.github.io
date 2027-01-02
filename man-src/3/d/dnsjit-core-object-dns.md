---
title: "dnsjit.core.object.dns(3)"
name: "dnsjit-core-object-dns"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-object-dns/"
description: "dnsjit.core.object.dns – Container of a DNS message"
---

<p>dnsjit.core.object.dns – Container of a DNS message</p> <h2>SYNOPSIS</h2>
<h3>Parse DNS header and check if query or response</h3><p>local dns = require("dnsjit.core.object.dns").new(payload) if dns:parse_header() == 0 then if dns.qr == 0 then print(dns.id, dns.opcode_tostring(dns.opcode)) else print(dns.id, dns.rcode_tostring(dns.rcode)) end end</p><h3>Print a DNS payload</h3><pre><code>local dns = require("dnsjit.core.object.dns").new(payload)
dns:print()</code></pre><h3>Parse a DNS payload</h3><p>local dns = require("dnsjit.core.object.dns").new(payload) local qs, q_labels, rrs, rr_labels = dns:parse() if qs and q_labels then ... if rrs and rr_labels then ... end end</p><h2>DESCRIPTION</h2>
<p>The object that describes a DNS message.</p> <h3>Attributes</h3>
<dl> 
<dt>includes_dnslen</dt> 
<dd>If non-zero then this indicates that the DNS length is included in the payload (for example if the transport is TCP) and will affect parsing of it.</dd> 
<dt>have_dnslen</dt> 
<dd>Set if the dnslen was included in the payload and could be read.</dd> 
<dt>have_id</dt> 
<dd>Set if there is a DNS ID.</dd> 
<dt>have_qr</dt> 
<dd>Set if there is a QR flag.</dd> 
<dt>have_opcode</dt> 
<dd>Set if there is an OPCODE.</dd> 
<dt>have_aa</dt> 
<dd>Set if there is a AA flag.</dd> 
<dt>have_tc</dt> 
<dd>Set if there is a TC flag.</dd> 
<dt>have_rd</dt> 
<dd>Set if there is a RD flag.</dd> 
<dt>have_ra</dt> 
<dd>Set if there is a RA flag.</dd> 
<dt>have_z</dt> 
<dd>Set if there is a Z flag.</dd> 
<dt>have_ad</dt> 
<dd>Set if there is a AD flag.</dd> 
<dt>have_cd</dt> 
<dd>Set if there is a CD flag.</dd> 
<dt>have_rcode</dt> 
<dd>Set if there is a RCODE.</dd> 
<dt>have_qdcount</dt> 
<dd>Set if there is an QDCOUNT.</dd> 
<dt>have_ancount</dt> 
<dd>Set if there is an ANCOUNT.</dd> 
<dt>have_nscount</dt> 
<dd>Set if there is a NSCOUNT.</dd> 
<dt>have_arcount</dt> 
<dd>Set if there is an ARCOUNT.</dd> 
<dt>dnslen</dt> 
<dd>The DNS length found in the payload.</dd> 
<dt>id</dt> 
<dd>The DNS ID.</dd> 
<dt>qr</dt> 
<dd>The QR flag.</dd> 
<dt>opcode</dt> 
<dd>The OPCODE.</dd> 
<dt>aa</dt> 
<dd>The AA flag.</dd> 
<dt>tc</dt> 
<dd>The TC flag.</dd> 
<dt>rd</dt> 
<dd>The RD flag.</dd> 
<dt>ra</dt> 
<dd>The RA flag.</dd> 
<dt>z</dt> 
<dd>The Z flag.</dd> 
<dt>ad</dt> 
<dd>The AD flag.</dd> 
<dt>cd</dt> 
<dd>The CD flag.</dd> 
<dt>rcode</dt> 
<dd>The RCODE.</dd> 
<dt>qdcount</dt> 
<dd>The QDCOUNT.</dd> 
<dt>ancount</dt> 
<dd>The ANCOUNT.</dd> 
<dt>nscount</dt> 
<dd>The NSCOUNT.</dd> 
<dt>arcount</dt> 
<dd>The ARCOUNT.</dd>
</dl> <h3>Constants</h3>
<p>The following tables exists for DNS parameters, taken from <i>https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml</i> on the 2016-12-09.</p>
<p><i>CLASS</i>, <i>CLASS_STR</i>, <i>TYPE</i>, <i>TYPE_STR</i>, <i>OPCODE</i>, <i>OPCODE_STR</i>, <i>RCODE</i>, <i>RCODE_STR</i>, <i>AFSDB</i>, <i>AFSDB_STR</i>, <i>DHCID</i>, <i>DHCID_STR</i>, <i>ENDS0</i>, <i>ENDS0_STR</i></p>
<p>The <i>*_STR</i> tables can be used to get a textual representation of the numbers, see also <i>class_tostring()</i>, <i>type_tostring()</i>, <i>opcode_tostring()</i>, <i>rcode_tostring()</i>, <i>afsdb_tostring()</i>, <i>dhcid_tostring()</i> and <i>edns0_tostring()</i>.</p> <h3>Functions</h3>
<dl> 
<dt><b>Dns.new</b>(obj)</dt> 
<dd>Create a new DNS object, optionally on-top of another object.</dd> 
<dt><b>Dns:type</b>()</dt> 
<dd>Return the textual type of the object.</dd> 
<dt><b>Dns:prev</b>()</dt> 
<dd>Return the previous object.</dd> 
<dt><b>Dns:cast</b>()</dt> 
<dd>Cast the object to the underlining object module and return it.</dd> 
<dt><b>Dns:uncast</b>()</dt> 
<dd>Cast the object to the generic object module and return it.</dd> 
<dt><b>Dns:copy</b>()</dt> 
<dd>Make a copy of the object and return it.</dd> 
<dt><b>Dns:free</b>()</dt> 
<dd>Free the object, should only be used on copies or otherwise allocated.</dd> 
<dt><b>Dns:reset</b>()</dt> 
<dd>Reset the object readying it for reuse.</dd> 
<dt><b>Dns:log</b>()</dt> 
<dd>Return the Log object to control logging of this module.</dd> 
<dt><b>Dns:parse_header</b>()</dt> 
<dd>Begin parsing the underlaying object, first the header is parsed then optionally continue calling <i>parse_q</i>() for the number of questions (see <i>qdcount</i>). After that continue calling <i>parse_rr</i>() for the number of answers, authorities and additionals resource records (see <i>ancount</i>, <i>nscount</i> and <i>arcount</i>). Returns 0 on success or negative integer on error which can be for malformed or truncated DNS (-2) or if more space for labels is needed (-3).</dd> 
<dt><b>Dns:parse_q</b>(q, labels, num_labels)</dt> 
<dd>Parse the next resource record as a question. Returns 0 on success or negative integer on error which can be for malformed or truncated DNS (-2) or if more space for labels is needed (-3).</dd> 
<dt><b>Dns:parse_rr</b>(rr, labels, num_labels)</dt> 
<dd>Parse the next resource record. Returns 0 on success or negative integer on error which can be for malformed or truncated DNS (-2) or if more space for labels is needed (-3).</dd> 
<dt><b>Dns:parse</b>(num_labels)</dt> 
<dd>Begin parsing the underlaying object using <i>parse_header</i>(), <i>parse_q</i>() and <i>parse_rr</i>(). The optional <i>num_labels</i> can be used to set a specific number of labels used for each question and resource record (default 16). Returns result code, an array of questions, an array of question labels, an array of resource records and an array of resource records labels. Result code is 0 on success or negative integer on error which can be for malformed or truncated DNS (-2) or if more space for labels is needed (-3).</dd> 
<dt><b>Dns:print</b>(num_labels)</dt> 
<dd>Begin parsing the underlaying object using <i>parse_header</i>(), <i>parse_q</i>() and <i>parse_rr</i>(), and print it's content. The optional <i>num_labels</i> can be used to set a specific number of labels used for each question and resource record (default 16).</dd> 
<dt><b>Dns.class_tostring</b>(class)</dt> 
<dd>Return the textual name for a class. Unknown classes will be returned as &quot;CLASS&lt;NUM&gt;&quot;, as described in RFC 3597.</dd> 
<dt><b>Dns.type_tostring</b>(type)</dt> 
<dd>Return the textual name for a type. Unknown types will be returned as &quot;TYPE&lt;NUM&gt;&quot;, as described in RFC 3597.</dd> 
<dt><b>Dns.opcode_tostring</b>(opcode)</dt> 
<dd>Return the textual name for an opcode.</dd> 
<dt><b>Dns.rcode_tostring</b>(rcode)</dt> 
<dd>Return the textual name for a rcode.</dd> 
<dt><b>Dns.afsdb_tostring</b>(afsdb)</dt> 
<dd>Return the textual name for an afsdb subtype.</dd> 
<dt><b>Dns.dhcid_tostring</b>(dhcid)</dt> 
<dd>Return the textual name for a dhcid type.</dd> 
<dt><b>Dns.edns0_tostring</b>(edns0)</dt> 
<dd>Return the textual name for an EDNS0 OPT record.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object</b>(3), <b>dnsjit.core.object.payload</b>(3), <b>dnsjit.core.object.dns.label</b>(3), <b>dnsjit.core.object.dns.q</b>(3), <b>dnsjit.core.object.dns.rr</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
