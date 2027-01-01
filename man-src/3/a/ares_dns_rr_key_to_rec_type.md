---
title: "ares_dns_rr_key_to_rec_type(3)"
name: "ares_dns_rr_key_to_rec_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_dns_rr_key_to_rec_type/"
description: "ares_dns_rr_key_to_rec_type – Helper functions for converting dns record identifiers to and from their respective types, as well identifying datatypes for various records."
---

<p>ares_dns_class_fromstr, ares_dns_class_tostr, ares_dns_datatype_t, ares_dns_opcode_tostr, ares_dns_opt_datatype_t, ares_dns_opt_get_datatype, ares_dns_opt_get_name, ares_dns_rcode_tostr, ares_dns_rec_type_fromstr, ares_dns_rr_get_keys, ares_dns_rr_key_datatype, ares_dns_rr_key_to_rec_type, ares_dns_rr_key_tostr, ares_dns_section_tostr, ares_opt_param_t, ares_svcb_param_t - Helper functions for converting dns record identifiers to and from their respective types, as well identifying datatypes for various records.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
const char *ares_dns_rec_type_tostr(ares_dns_rec_type_t type);
const char *ares_dns_class_tostr(ares_dns_class_t qclass);
const char *ares_dns_opcode_tostr(ares_dns_opcode_t opcode);
const char *ares_dns_rr_key_tostr(ares_dns_rr_key_t key);
const char *ares_dns_section_tostr(ares_dns_section_t section);
const char *ares_dns_rcode_tostr(ares_dns_rcode_t rcode);
ares_bool_t ares_dns_class_fromstr(ares_dns_class_t *qclass, const char *str);
ares_bool_t ares_dns_rec_type_fromstr(ares_dns_rec_type_t *qtype,
                                      const char *str);
const ares_dns_rr_key_t *ares_dns_rr_get_keys(ares_dns_rec_type_t type,
                                              size_t *cnt);
ares_dns_datatype_t ares_dns_rr_key_datatype(ares_dns_rr_key_t key);
ares_dns_rec_type_t ares_dns_rr_key_to_rec_type(ares_dns_rr_key_t key);
ares_dns_opt_datatype_t ares_dns_opt_get_datatype(ares_dns_rr_key_t key,
                                                  unsigned short opt);
const char *ares_dns_opt_get_name(ares_dns_rr_key_t key, unsigned short opt);</code></pre><h2>ENUMERATIONS</h2>
<p><b>ares_dns_datatype_t -</b> Data types associated with <i>ares_dns_rr_key_t</i>:</p>
<p><b>ARES_DATATYPE_INADDR</b> - IPv4 address as <i>struct in_addr *</i>. Use <i>ares_dns_rr_set_addr(3)</i> to set and <i>ares_dns_rr_get_addr(3)</i> to get.
<br/>
<b>ARES_DATATYPE_INADDR6</b> - IPv6 address as <i>struct ares_in6_addr *</i>. Use <i>ares_dns_rr_set_addr6(3)</i> to set and <i>ares_dns_rr_get_addr6(3)</i> to get.
<br/>
<b>ARES_DATATYPE_U8</b> - 8bit unsigned integer. Use <i>ares_dns_rr_set_u8(3)</i> to set and <i>ares_dns_rr_get_u8(3)</i> to get.
<br/>
<b>ARES_DATATYPE_U16</b> - 16bit unsigned integer. Use <i>ares_dns_rr_set_u16(3)</i> to set and <i>ares_dns_rr_get_u16(3)</i> to get.
<br/>
<b>ARES_DATATYPE_U32</b> - 32bit unsigned integer. Use <i>ares_dns_rr_set_u32(3)</i> to set and <i>ares_dns_rr_get_u32(3)</i> to get.
<br/>
<b>ARES_DATATYPE_NAME</b> - Null-terminated string of a domain name (series of labels). Use <i>ares_dns_rr_set_str(3)</i> to set and <i>ares_dns_rr_get_str(3)</i> to get.
<br/>
<b>ARES_DATATYPE_STR</b> - Null-terminated string. Use <i>ares_dns_rr_set_str(3)</i> to set and <i>ares_dns_rr_get_str(3)</i> to get.
<br/>
<b>ARES_DATATYPE_BIN</b> - Binary Data. Use <i>ares_dns_rr_set_bin(3)</i> to set and <i>ares_dns_rr_get_bin(3)</i> to get.
<br/>
<b>ARES_DATATYPE_BINP</b> - Officially defined as binary data, but likely printable. Guaranteed to have a NULL terminator for convenience (not included in length). Use <i>ares_dns_rr_set_bin(3)</i> to set and <i>ares_dns_rr_get_bin(3)</i> to get.
<br/>
<b>ARES_DATATYPE_OPT</b> - Array of options. 16bit identifier, Binary data. Use <i>ares_dns_rr_set_opt(3)</i> to set and <i>ares_dns_rr_get_opt(3)</i> to get.
<br/>
<b>ARES_DATATYPE_ABINP</b> - Array of binary data, but likely printable. Guaranteed to have a NULL terminator for convenience (not included in length). Use <i>ares_dns_rr_add_abin(3)</i> to set and <i>ares_dns_rr_get_abin(3)</i> to get. Can also use <i>ares_dns_rr_set_bin(3)</i> and <i>ares_dns_rr_get_bin(3)</i> if only concatenated strings are desired.
</p>
<p><b>ares_dns_opt_datatype_t -</b> Data types associated with <i>ARES_DATATYPE_OPT</i> parameters if known as returned by <i>ares_dns_opt_get_datatype(3)</i>:</p>
<p><b>ARES_OPT_DATATYPE_NONE</b> - No value allowed for this parameter
<br/>
<b>ARES_OPT_DATATYPE_STR_LIST</b> - List of strings, each prefixed with a single octet representing the length as defined by RFC 1035. Can use <i><a href="/docs/linux/man/3-ares_expand_string/">ares_expand_string</a>(3)</i> until buffer is consumed.
<br/>
<b>ARES_OPT_DATATYPE_U8_LIST</b> - List of 8bit unsigned integers, concatenated
<br/>
<b>ARES_OPT_DATATYPE_U16</b> - 16bit unsigned integer in network byte order
<br/>
<b>ARES_OPT_DATATYPE_U16_LIST</b> - list of 16bit unsigned integers in network byte order, concatenated.
<br/>
<b>ARES_OPT_DATATYPE_U32</b> - 32bit unsigned integer in network byte order
<br/>
<b>ARES_OPT_DATATYPE_U32_LIST</b> - list of 16bit unsigned integers in network byte order, concatenated.
<br/>
<b>ARES_OPT_DATATYPE_INADDR4_LIST</b> - List of ipv4 addresses in network byte order, concatenated
<br/>
<b>ARES_OPT_DATATYPE_INADDR6_LIST</b> - List of ipv6 addresses in network byte order, concatenated
<br/>
<b>ARES_OPT_DATATYPE_BIN</b> - Binary Data
<br/>
<b>ARES_OPT_DATATYPE_NAME</b> - DNS Domain Name binary format as defined in RFC1035, can use <i><a href="/docs/linux/man/3-ares_expand_name/">ares_expand_name</a>(3)</i>
</p>
<p><b>ares_svcb_param_t -</b> SVCB (and HTTPS) RR known parameters as returned by <i>ares_dns_opt_get_datatype(3)</i> with <i>ARES_RR_SVCB_PARAMS</i> or <i>ARES_RR_HTTPS_PARAMS</i>:</p>
<p><b>ARES_SVCB_PARAM_MANDATORY</b> - Mandatory keys in this RR (RFC 9460 Section 8). Datatype: <i>ARES_OPT_DATATYPE_U16_LIST</i>
<br/>
<b>ARES_SVCB_PARAM_ALPN</b> - Additional supported protocols (RFC 9460 Section 7.1). Datatype: <i>ARES_OPT_DATATYPE_STR_LIST</i>
<br/>
<b>ARES_SVCB_PARAM_NO_DEFAULT_ALPN</b> - No support for default protocol (RFC 9460 Section 7.1). Datatype: <i>ARES_OPT_DATATYPE_NONE</i>
<br/>
<b>ARES_SVCB_PARAM_PORT</b> - Port for alternative endpoint (RFC 9460 Section 7.2). Datatype: <i>ARES_OPT_DATATYPE_U16</i>
<br/>
<b>ARES_SVCB_PARAM_IPV4HINT</b> - IPv4 address hints (RFC 9460 Section 7.3). Datatype: <i>ARES_OPT_DATATYPE_INADDR4_LIST</i>
<br/>
<b>ARES_SVCB_PARAM_ECH</b> - RESERVED (held for Encrypted ClientHello)
<br/>
<b>ARES_SVCB_PARAM_IPV6HINT</b> - IPv6 address hints (RFC 9460 Section 7.3). Datatype: <i>ARES_OPT_DATATYPE_INADDR6_LIST</i></p> <p><b>ares_opt_param_t -</b> OPT RR known parameters as returned by <i>ares_dns_opt_get_datatype(3)</i> with <i>ARES_RR_OPT_OPTIONS</i><b>:</b></p>
<p><b>ARES_OPT_PARAM_LLQ</b> - RFC 8764. Apple's DNS Long-Lived Queries Protocol. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
<br/>
<b>ARES_OPT_PARAM_UL</b> - http://files.dns-sd.org/draft-sekar-dns-ul.txt: Update Lease. Datatype: <i>ARES_OPT_DATATYPE_U32</i>
<br/>
<b>ARES_OPT_PARAM_NSID</b> - RFC 5001. Name Server Identification. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
<br/>
<b>ARES_OPT_PARAM_DAU</b> - RFC 6975. DNSSEC Algorithm Understood. Datatype: <i>ARES_OPT_DATATYPE_U8_LIST</i>
<br/>
<b>ARES_OPT_PARAM_DHU</b> - RFC 6975. DS Hash Understood. Datatype: <i>ARES_OPT_DATATYPE_U8_LIST</i>
<br/>
<b>ARES_OPT_PARAM_N3U</b> - RFC 6975. NSEC3 Hash Understood. Datatype: <i>ARES_OPT_DATATYPE_U8_LIST</i>
<br/>
<b>ARES_OPT_PARAM_EDNS_CLIENT_SUBNET</b> - RFC 7871. Client Subnet. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
<br/>
<b>ARES_OPT_PARAM_EDNS_EXPIRE</b> - RFC 7314. Expire Timer. Datatype: <i>ARES_OPT_DATATYPE_U32</i>
<br/>
<b>ARES_OPT_PARAM_COOKIE</b> - RFC 7873. Client and Server Cookies. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
<br/>
<b>ARES_OPT_PARAM_EDNS_TCP_KEEPALIVE</b> - RFC 7828. TCP Keepalive timeout. Datatype: <i>ARES_OPT_DATATYPE_U16</i>
<br/>
<b>ARES_OPT_PARAM_PADDING</b> - RFC 7830. Padding. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
<br/>
<b>ARES_OPT_PARAM_CHAIN</b> - RFC 7901. Chain query requests. Datatype: <i>ARES_OPT_DATATYPE_NAME</i>
<br/>
<b>ARES_OPT_PARAM_EDNS_KEY_TAG</b> - RFC 8145. Signaling Trust Anchor Knowledge in DNSSEC. Datatype: <i>ARES_OPT_DATATYPE_U16_LIST</i>
<br/>
<b>ARES_OPT_PARAM_EXTENDED_DNS_ERROR</b> - RFC 8914. Extended ERROR code and message. Datatype: <i>ARES_OPT_DATATYPE_BIN</i>
</p>
 <h2>DESCRIPTION</h2>
<p>The <i>ares_dns_rec_type_tostr(3)</i> function outputs a human readable DNS record type from its numeric form passed in <i>type</i>.</p>
<p>The <i>ares_dns_class_tostr(3)</i> function outputs a human readable DNS class from its numeric form passed in <i>qclass</i>.</p>
<p>The <i>ares_dns_opcode_tostr(3)</i> function outputs a human readable DNS opcode from its numeric form in <i>opcode</i>.</p>
<p>The <i>ares_dns_rr_key_tostr(3)</i> function outputs a human readable DNS Resource Record parameter name from its numeric form in <i>key</i>.</p>
<p>The <i>ares_dns_section_tostr(3)</i> function outputs a human readable DNS message section from its numeric form in <i>section</i>.</p>
<p>The <i>ares_dns_rcode_tostr(3)</i> function outputs a human readable DNS response code from its numeric form in <i>rcode</i>.</p>
<p>The <i>ares_dns_class_fromstr(3)</i> function outputs the DNS class in numeric from from its string representation in <i>str</i>. The result is stored into the variable pointed to by <i>qclass</i>.</p>
<p>The <i>ares_dns_rec_type_fromstr(3)</i> function outputs the DNS record type in numeric from from its string representation in <i>str</i>. The result is stored into the variable pointed to by <i>qtype</i>.</p>
<p>The <i>ares_dns_rr_get_keys(3)</i> function retrieves a list of parameters that may be set or retrieved for the provided <i>type</i>. The count of returned keys is stored into the variable pointed to by <i>cnt</i>.</p>
<p>The <i>ares_dns_rr_key_datatype(3)</i> function retrieves the associated datatype for an RR parameter specified by <i>key</i>.</p>
<p>The <i>ares_dns_rr_key_to_rec_type(3)</i> function dereferences the provided RR parameter specified by <i>key</i> to the DNS Record Type it belongs.</p>
<p>The <i>ares_dns_opt_get_datatype(3)</i> function is used in association with <i>ares_dns_rr_set_opt(3)</i> and <i>ares_dns_rr_get_opt(3)</i> to retrieve the datatype of an option record contained within an RR as specified in <i>key</i> if it is known. The raw option record identifier is provided by <i>opt</i>.</p>
<p>The <i>ares_dns_opt_get_name(3)</i> function is used in association with <i>ares_dns_rr_set_opt(3)</i> and <i>ares_dns_rr_get_opt(3)</i> to retrieve human readable parameter name of an option record contained within an RR as specified in <i>key</i> if it is known. The raw option record identifier is provided by <i>opt</i>.</p>
 <h2>RETURN VALUES</h2>
<p><i>ares_dns_rec_type_tostr(3)</i>, <i>ares_dns_class_tostr(3)</i>, <i>ares_dns_opcode_tostr(3)</i>, <i>ares_dns_rr_key_tostr(3)</i>, <i>ares_dns_section_tostr(3)</i>, <i>ares_dns_rcode_tostr(3)</i>, and <i>ares_dns_opt_get_name(3)</i> all return a human printable ASCII string, or NULL on error.</p>
<p><i>ares_dns_class_fromstr(3)</i> and <i>ares_dns_rec_type_fromstr(3)</i> return <b>ARES_TRUE</b> on successful conversion, otherwise <b>ARES_FALSE.</b></p>
<p><i>ares_dns_rr_get_keys(3)</i> returns an array of keys or NULL on failure.</p>
<p><i>ares_dns_rr_key_datatype(3)</i>, <i>ares_dns_rr_key_to_rec_type(3)</i>, and <i>ares_dns_opt_get_datatype(3)</i> return their respective integer values, or 0 on failure.</p>
 <h2>AVAILABILITY</h2>
<p>These functions were first introduced in c-ares version 1.22.0.</p> <h2>SEE ALSO</h2>
<p><b>ares_dns_record</b>(3), <b>ares_dns_rr</b>(3), <b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3)</p>
