---

title: "ldns_rdf_type(3)"
name: "ldns_rdf_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf_type/"
description: "ldns_rdf, ldns_rdf_type – rdata field type"
---

<p>ldns_rdf, ldns_rdf_type – rdata field type</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf</i> <br/> Resource record data field.</p>
<p>The data is a network ordered array of bytes, which size is specified by <br/> the (16-bit) size field. To correctly parse it, use the type <br/> specified in the (16-bit) type field with a value from \ref ldns_rdf_type. <br/> struct ldns_struct_rdf <br/> { <br/> <b>The size of the data (in octets):</b> <br/> size_t _size; <br/> <b>The type of the data:</b> <br/> ldns_rdf_type _type; <br/> <b>Pointer to the data (raw octets):</b> <br/> void *_data; <br/> }; <br/> typedef struct ldns_struct_rdf ldns_rdf;</p>
<p><i>ldns_rdf_type</i> <br/> The different types of RDATA fields. <br/> enum ldns_enum_rdf_type <br/> { <br/> <b>none:</b> <br/> LDNS_RDF_TYPE_NONE, <br/> <b>domain name:</b> <br/> LDNS_RDF_TYPE_DNAME, <br/> <b>8 bits:</b> <br/> LDNS_RDF_TYPE_INT8, <br/> <b>16 bits:</b> <br/> LDNS_RDF_TYPE_INT16, <br/> <b>32 bits:</b> <br/> LDNS_RDF_TYPE_INT32, <br/> <b>64 bits:</b> <br/> LDNS_RDF_TYPE_INT64, <br/> <b>A record:</b> <br/> LDNS_RDF_TYPE_A, <br/> <b>AAAA record:</b> <br/> LDNS_RDF_TYPE_AAAA, <br/> <b>txt string:</b> <br/> LDNS_RDF_TYPE_STR, <br/> <b>apl data:</b> <br/> LDNS_RDF_TYPE_APL, <br/> <b>b32 string:</b> <br/> LDNS_RDF_TYPE_B32_EXT, <br/> <b>b64 string:</b> <br/> LDNS_RDF_TYPE_B64, <br/> <b>hex string:</b> <br/> LDNS_RDF_TYPE_HEX, <br/> <b>nsec type codes:</b> <br/> LDNS_RDF_TYPE_NSEC, <br/> LDNS_RDF_TYPE_BITMAP = LDNS_RDF_TYPE_NSEC, <br/> <b>a RR type:</b> <br/> LDNS_RDF_TYPE_TYPE, <br/> <b>a class:</b> <br/> LDNS_RDF_TYPE_CLASS, <br/> <b>certificate algorithm:</b> <br/> LDNS_RDF_TYPE_CERT_ALG, <br/> <b>a key algorithm:</b> <br/> LDNS_RDF_TYPE_ALG, <br/> <b>unknown types:</b> <br/> LDNS_RDF_TYPE_UNKNOWN, <br/> <b>time (32 bits):</b> <br/> LDNS_RDF_TYPE_TIME, <br/> <b>period:</b> <br/> LDNS_RDF_TYPE_PERIOD, <br/> <b>tsig time 48 bits:</b> <br/> LDNS_RDF_TYPE_TSIGTIME, <br/> /** Represents the Public Key Algorithm, HIT and Public Key fields <br/> for the HIP RR types. A HIP specific rdf type is used because of <br/> the unusual layout in wireformat (see RFC 5205 Section 5) */ <br/> LDNS_RDF_TYPE_HIP, <br/> /** variable length any type rdata where the length <br/> is specified by the first 2 bytes */ <br/> LDNS_RDF_TYPE_INT16_DATA, <br/> <b>protocol and port bitmaps:</b> <br/> LDNS_RDF_TYPE_SERVICE, <br/> <b>location data:</b> <br/> LDNS_RDF_TYPE_LOC, <br/> <b>well known services:</b> <br/> LDNS_RDF_TYPE_WKS, <br/> <b>NSAP:</b> <br/> LDNS_RDF_TYPE_NSAP, <br/> <b>ATMA:</b> <br/> LDNS_RDF_TYPE_ATMA, <br/> <b>IPSECKEY:</b> <br/> LDNS_RDF_TYPE_IPSECKEY, <br/> <b>nsec3 hash salt:</b> <br/> LDNS_RDF_TYPE_NSEC3_SALT, <br/> <b>nsec3 base32 string (with length byte on wire:</b> <br/> LDNS_RDF_TYPE_NSEC3_NEXT_OWNER,</p>
<p>	/** 4 shorts represented as 4 * 16 bit hex numbers <br/> * separated by colons. For NID and L64. <br/> */ <br/> LDNS_RDF_TYPE_ILNP64,</p>
<p>	<b>6 * 8 bit hex numbers separated by dashes. For EUI48.:</b> <br/> LDNS_RDF_TYPE_EUI48, <br/> <b>8 * 8 bit hex numbers separated by dashes. For EUI64.:</b> <br/> LDNS_RDF_TYPE_EUI64,</p>
<p>	<b>Character string without quotes.:</b> <br/> LDNS_RDF_TYPE_UNQUOTED,</p>
<p>	/** A non-zero sequence of US-ASCII letters and numbers in lower case. <br/> * For CAA. <br/> */ <br/> LDNS_RDF_TYPE_TAG,</p>
<p>	/** A &lt;character-string&gt; encoding of the value field as specified <br/> * [RFC1035], Section 5.1., encoded as remaining rdata. <br/> * For CAA. <br/> */ <br/> LDNS_RDF_TYPE_LONG_STR,</p>
<p>	/** Since RFC7218 TLSA records can be given with mnemonics, <br/> * hence these rdata field types. But as with DNSKEYs, the output <br/> * is always numeric. <br/> */ <br/> LDNS_RDF_TYPE_CERTIFICATE_USAGE, <br/> LDNS_RDF_TYPE_SELECTOR, <br/> LDNS_RDF_TYPE_MATCHING_TYPE,</p>
<p>	<b>draft-ietf-mboned-driad-amt-discovery *:</b> <br/> LDNS_RDF_TYPE_AMTRELAY,</p>
<p>	<b>draft-ietf-dnsop-svcb-https *:</b> <br/> LDNS_RDF_TYPE_SVCPARAMS,</p>
<p>	<b>draft-johnson-dns-ipn-cla-07 *:</b> <br/> LDNS_RDF_TYPE_IPN <br/> }; <br/> typedef enum ldns_enum_rdf_type ldns_rdf_type;</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf_set_size</i>, <i>ldns_rdf_set_type</i>, <i>ldns_rdf_set_data</i>, <i>ldns_rdf_size</i>, <i>ldns_rdf_get_type</i>, <i>ldns_rdf_data</i>, <i>ldns_rdf_compare</i>, <i>ldns_rdf_new</i>, <i>ldns_rdf_clone</i>, <i>ldns_rdf_new_frm_data</i>, <i>ldns_rdf_new_frm_str</i>, <i>ldns_rdf_new_frm_fp</i>, <i>ldns_rdf_free</i>, <i>ldns_rdf_deep_free</i>, <i>ldns_rdf_print</i>, <i>ldns_native2rdf_int8</i>, <i>ldns_native2rdf_int16</i>, <i>ldns_native2rdf_int32</i>, <i>ldns_native2rdf_int16_data</i>, <i>ldns_rdf2native_int8</i>, <i>ldns_rdf2native_int16</i>, <i>ldns_rdf2native_int32</i>, <i>ldns_rdf2native_sockaddr_storage</i>, <i>ldns_rdf2native_time_t</i>, <i>ldns_native2rdf_int8</i>, <i>ldns_native2rdf_int16</i>, <i>ldns_native2rdf_int32</i>, <i>ldns_native2rdf_int16_data</i>, <i>ldns_rdf2native_int8</i>, <i>ldns_rdf2native_int16</i>, <i>ldns_rdf2native_int32</i>, <i>ldns_rdf2native_sockaddr_storage</i>, <i>ldns_rdf2native_time_t</i>, <i>ldns_native2rdf_int8</i>, <i>ldns_native2rdf_int16</i>, <i>ldns_native2rdf_int32</i>, <i>ldns_native2rdf_int16_data</i>, <i>ldns_rdf2native_int8</i>, <i>ldns_rdf2native_int16</i>, <i>ldns_rdf2native_int32</i>, <i>ldns_rdf2native_sockaddr_storage</i>, <i>ldns_rdf2native_time_t</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
