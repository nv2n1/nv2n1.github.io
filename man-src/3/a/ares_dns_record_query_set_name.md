---
title: "ares_dns_record_query_set_name(3)"
name: "ares_dns_record_query_set_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_dns_record_query_set_name/"
description: "ares_dns_record_query_set_name – DNS Record parsing, writing, creating and destroying functions."
---

<p>ares_dns_class_t, ares_dns_flags_t, ares_dns_opcode_t, ares_dns_parse, ares_dns_rcode_t, ares_dns_record_create, ares_dns_record_destroy, ares_dns_record_get_flags, ares_dns_record_get_id, ares_dns_record_get_opcode, ares_dns_record_get_rcode, ares_dns_record_query_add, ares_dns_record_query_cnt, ares_dns_record_query_get, ares_dns_rec_type_t, ares_dns_write - DNS Record parsing, writing, creating and destroying functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_dns_record_destroy(ares_dns_record_t *dnsrec);
ares_status_t ares_dns_parse(const unsigned char *buf,
                             size_t buf_len, unsigned int flags,
                             ares_dns_record_t **dnsrec);
ares_status_t ares_dns_write(const ares_dns_record_t *dnsrec,
                             unsigned char **buf, size_t *buf_len);
ares_status_t ares_dns_record_create(ares_dns_record_t **dnsrec,
                                     unsigned short      id,
                                     unsigned short      flags,
                                     ares_dns_opcode_t   opcode,
                                     ares_dns_rcode_t    rcode);
ares_dns_record_t *ares_dns_record_duplicate(const ares_dns_record_t *dnsrec);
unsigned short ares_dns_record_get_id(const ares_dns_record_t *dnsrec);
ares_bool_t ares_dns_record_set_id(ares_dns_record_t *dnsrec,
                                   unsigned short id);
unsigned short ares_dns_record_get_flags(const ares_dns_record_t *dnsrec);
ares_dns_opcode_t ares_dns_record_get_opcode(const ares_dns_record_t *dnsrec);
ares_dns_rcode_t ares_dns_record_get_rcode(const ares_dns_record_t *dnsrec);
ares_status_t ares_dns_record_query_add(ares_dns_record_t  *dnsrec,
                                        const char         *name,
                                        ares_dns_rec_type_t qtype,
                                        ares_dns_class_t    qclass);
ares_status_t ares_dns_record_query_set_name(ares_dns_record_t  *dnsrec,
                                             size_t              idx,
                                             const char         *name);
ares_status_t ares_dns_record_query_set_type(ares_dns_record_t  *dnsrec,
                                             size_t              idx,
                                             ares_dns_rec_type_t qtype);
size_t ares_dns_record_query_cnt(const ares_dns_record_t *dnsrec);
ares_status_t ares_dns_record_query_get(const ares_dns_record_t *dnsrec,
                                        size_t idx, const char **name,
                                        ares_dns_rec_type_t *qtype,
                                        ares_dns_class_t *qclass);</code></pre><h2>ENUMERATIONS</h2>
<p><b>ares_dns_rec_type_t -</b> DNS Record types handled by c-ares. Some record types may only be valid on requests, and some may only be valid on responses:</p>
<p><b>ARES_REC_TYPE_A</b> - Host address
<br/>
<b>ARES_REC_TYPE_NS</b> - Authoritative server
<br/>
<b>ARES_REC_TYPE_CNAME</b> - Canonical name
<br/>
<b>ARES_REC_TYPE_SOA</b> - Start of authority zone
<br/>
<b>ARES_REC_TYPE_PTR</b> - Domain name pointer
<br/>
<b>ARES_REC_TYPE_HINFO</b> - Host information
<br/>
<b>ARES_REC_TYPE_MX</b> - Mail routing information
<br/>
<b>ARES_REC_TYPE_TXT</b> - Text strings
<br/>
<b>ARES_REC_TYPE_SIG</b> - RFC 2535. RFC 2931. SIG Record
<br/>
<b>ARES_REC_TYPE_AAAA</b> - RFC 3596. Ip6 Address
<br/>
<b>ARES_REC_TYPE_SRV</b> - RFC 2782. Server Selection
<br/>
<b>ARES_REC_TYPE_NAPTR</b> - RFC 3403. Naming Authority Pointer
<br/>
<b>ARES_REC_TYPE_OPT</b> - RFC 6891. EDNS0 option (meta-RR). Pseudo Record.
<br/>
<b>ARES_REC_TYPE_TLSA</b> - RFC 6698. DNS-Based Authentication of Named Entities (DANE) Transport Layer Security (TLS) Protocol: TLSA
<br/>
<b>ARES_REC_TYPE_SVCB</b> - RFC 9460. General Purpose Service Binding
<br/>
<b>ARES_REC_TYPE_HTTPS -</b> - RFC 9460. Service Binding type for use with HTTPS
<br/>
<b>ARES_REC_TYPE_ANY</b> - Wildcard match. Not response RR
<br/>
<b>ARES_REC_TYPE_URI</b> - RFC 7553. Uniform Resource Identifier
<br/>
<b>ARES_REC_TYPE_CAA</b> - RFC 6844. Certification Authority Authorization
<br/>
<b>ARES_REC_TYPE_RAW_RR</b> - Used as an indicator that the RR record is not parsed, but provided in wire format
</p>
<p><b>ares_dns_class_t -</b> DNS Classes for requests and responses:</p>
<p><b>ARES_CLASS_IN</b> - Internet
<br/>
<b>ARES_CLASS_CHAOS</b> - CHAOS
<br/>
<b>ARES_CLASS_HESIOD</b> - Hesoid [Dyer 87]
<br/>
<b>ARES_CLASS_NONE</b> - RFC 2136
<br/>
<b>ARES_CLASS_ANY</b> - Any class (requests only)
</p>
<p><b>ares_dns_opcode_t -</b> DNS Header Opcodes:</p>
<p><b>ARES_OPCODE_QUERY</b> - Standard query
<br/>
<b>ARES_OPCODE_IQUERY</b> - Inverse query. Obsolete
<br/>
<b>ARES_OPCODE_STATUS</b> - Name server status query
<br/>
<b>ARES_OPCODE_NOTIFY</b> - Zone change notification (RFC 1996)
<br/>
<b>ARES_OPCODE_UPDATE</b> - Zone update message (RFC 2136)
</p>
<p><b>ares_dns_flags_t -</b> DNS Header Flags:</p>
<p><b>ARES_FLAG_QR</b> - QR. If set, is a response
<br/>
<b>ARES_FLAG_AA</b> - Authoritative Answer. If set, is authoritative
<br/>
<b>ARES_FLAG_TC</b> - Truncation. If set, is truncated response
<br/>
<b>ARES_FLAG_RD</b> - Recursion Desired. If set, recursion is desired
<br/>
<b>ARES_FLAG_RA</b> - Recursion Available. If set, server supports recursion
<br/>
<b>ARES_FLAG_AD</b> - RFC 2065. Authentic Data bit indicates in a response that the data included has been verified by the server providing it
<br/>
<b>ARES_FLAG_CD</b> - RFC 2065. Checking Disabled bit indicates in a query that non-verified data is acceptable to the resolver sending the query
</p>
<p><b>ares_dns_rcode_t -</b> DNS Response codes from server:</p>
<p><b>ARES_RCODE_NOERROR</b> - Success
<br/>
<b>ARES_RCODE_FORMERR</b> - Format error. The name server was unable to interpret the query
<br/>
<b>ARES_RCODE_SERVFAIL</b> - Server Failure. The name server was unable to process this query due to a problem with the nameserver
<br/>
<b>ARES_RCODE_NXDOMAIN</b> - Name Error. Meaningful only for responses from an authoritative name server, this code signifies that the domain name referenced in the query does not exist.
<br/>
<b>ARES_RCODE_NOTIMP</b> - Not implemented. The name server does not support the requested kind of query
<br/>
<b>ARES_RCODE_REFUSED</b> - Refused. The name server refuses to perform the specified operation for policy reasons.
<br/>
<b>ARES_RCODE_YXDOMAIN</b> - RFC 2136. Some name that ought not to exist, does exist
<br/>
<b>ARES_RCODE_YXRRSET</b> - RFC 2136. Some RRset that ought to not exist, does exist
<br/>
<b>ARES_RCODE_NXRRSET</b> - RFC 2136. Some RRset that ought to exist, does not exist
<br/>
<b>ARES_RCODE_NOTAUTH</b> - RFC 2136. The server is not authoritative for the zone named in the Zone section.
<br/>
<b>ARES_RCODE_NOTZONE</b> - RFC 2136. A name used in the Prerequisite or Update Section is not within the zone denoted by the Zone Section.
<br/>
<b>ARES_RCODE_DSOTYPEI</b> - RFC 8409. DSO-TYPE Not implemented
<br/>
<b>ARES_RCODE_BADSIG</b> - RFC 8945. TSIG Signature Failure
<br/>
<b>ARES_RCODE_BADKEY</b> - RFC 8945. Key not recognized
<br/>
<b>ARES_RCODE_BADTIME</b> - RFC 8945. Signature out of time window
<br/>
<b>ARES_RCODE_BADMODE</b> - RFC 2930. Bad TKEY Mode
<br/>
<b>ARES_RCODE_BADNAME</b> - RFC 2930. Duplicate Key Name
<br/>
<b>ARES_RCODE_BADALG</b> - RFC 2930. Algorithm not supported
<br/>
<b>ARES_RCODE_BADTRUNC</b> - RFC 8945. Bad Truncation
<br/>
<b>ARES_RCODE_BADCOOKIE</b> - RFC 7973. Bad/missing Server Cookie
</p>
<p><b>ares_dns_parse_flags_t -</b> Flags for altering <i>ares_dns_parse(3)</i> behaviour:</p>
<p><b>ARES_DNS_PARSE_AN_BASE_RAW</b> - Parse Answer Section from RFC 1035 that allow name compression as RAW RR type
<br/>
<b>ARES_DNS_PARSE_NS_BASE_RAW</b> - Parse Authority Section from RFC 1035 that allow name compression as RAW RR type
<br/>
<b>ARES_DNS_PARSE_AR_BASE_RAW</b> - Parse Additional Section from RFC 1035 that allow name compression as RAW RR type
<br/>
<b>ARES_DNS_PARSE_AN_EXT_RAW</b> - Parse Answer Section from later RFCs (no name compression) as RAW RR type
<br/>
<b>ARES_DNS_PARSE_NS_EXT_RAW</b> - Parse Authority Section from later RFCs (no name compression) as RAW RR type
<br/>
<b>ARES_DNS_PARSE_AR_EXT_RAW</b> - Parse Additional Section from later RFCs (no name compression) as RAW RR type
</p>
 <h2>DESCRIPTION</h2>
<p>The <i>ares_dns_record_destroy(3)</i> function destroys the memory associated with the dns record created by either <i>ares_dns_record_create(3)</i> or <i>ares_dns_parse(3)</i> passed in via <i>dnsrec</i>.</p>
<p>The <i>ares_dns_parse(3)</i> function parses the buffer provided in <i>buf</i> with length provided in <i>buf_len.</i> The <i>flags</i> parameter can be one or more <i>ares_dns_parse_flags_t</i>, or zero if no flags are needed. The resulting dns record data structure is stored into the variable pointed to by <i>dnsrec</i> and must be destroyed using <i>ares_dns_record_destroy(3)</i>.</p>
<p>The <i>ares_dns_write(3)</i> function takes a populated DNS record structure in <i>dnsrec</i> and writes a wire-format DNS message into the variable pointed to by <i>buf</i> and writes the length of the buffer into the variable pointed to by <i>buf_len.</i> The buffer must be destroyed using <i><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a>(3)</i>.</p>
<p>The <i>ares_dns_record_create(3)</i> function creates an empty DNS record structure in the variable pointed to by <i>dnsrec.</i> The <i>id</i> parameter is the DNS message id, however if passing to <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> this identifier will be overwritten, so should typically be 0. The <i>flags</i> parameter is one or more <i>ares_dns_flags_t</i>. The opcode is passed in the <i>opcode</i> parameter and should typically be <i>ARES_OPCODE_QUERY</i>. The response code is meant mostly for responses and is passed in the <i>rcode</i> parameter and is typically <i>ARES_RCODE_NOERROR</i>.</p>
<p>The <i>ares_dns_record_duplicate(3)</i> function duplicates an existing DNS record structure. This may be useful if needing to save a result as retrieved from <i>ares_send_dnsrec(3)</i> or <i>ares_search_dnsrec(3)</i>. The structure to be duplicated is passed in the <i>dnsrec</i> parameter, and the duplicated copy is returned, or NULL on error such as out of memory.</p>
<p>The <i>ares_dns_record_get_id(3)</i> function is used to retrieve the DNS message id from the DNS record provided in the <i>dnsrec</i> parameter.</p>
<p>The <i>ares_dns_record_set_id(3)</i> function is used to set the DNS message id in the <i>id</i> parameter from the DNS record provided in the <i>dnsrec</i> parameter. This id will be overwritten when passing the record to c-ares, so mostly exists for external purposes.</p>
<p>The <i>ares_dns_record_get_flags(3)</i> function is used to retrieve the DNS message flags from the DNS record provided in the <i>dnsrec</i> parameter.</p>
<p>The <i>ares_dns_record_get_opcode(3)</i> function is used to retrieve the DNS message flags from the DNS record provided in the <i>dnsrec</i> parameter.</p>
<p>The <i>ares_dns_record_get_rcode(3)</i> function is used to retrieve the DNS message response code from the DNS record provided in the <i>dnsrec</i> parameter.</p>

<p>The <i>ares_dns_record_query_add(3)</i> function is used to add a question to the DNS record provided in the <i>dnsrec</i> parameter. The domain name specified for the question is provided in the <i>name</i> parameter, along with the question type in the <i>qtype</i> parameter and the question class (typically <i>ARES_CLASS_IN</i>) in the <i>qclass</i> parameter.</p>
<p>The <i>ares_dns_record_query_set_name(3)</i> function is used to modify the question name in the DNS record provided in the <i>dnsrec</i> parameter. The index of the query, which must be less than <i>ares_dns_record_query_cnt(3)</i>, is provided in the <i>idx</i> parameter. The new domain name is provided in the <i>name</i> parameter. Care should be taken as this will cause invalidation of any <i>name</i> pointer retrieved from <i>ares_dns_Record_query_get(3)</i>. This function is useful if sending multiple similar queries without re-creating the entire DNS query.</p>
<p>The <i>ares_dns_record_query_set_type(3)</i> function is used to modify the question type in the DNS record provided in the <i>dnsrec</i> parameter. The index of the query, which must be less than <i>ares_dns_record_query_cnt(3)</i>, is provided in the <i>idx</i> parameter. The new query type is provided in the <i>qtype</i> parameter.</p>
<p>The <i>ares_dns_record_query_cnt(3)</i> function is used to retrieve the number of DNS questions in the DNS record provided in the <i>dnsrec</i> parameter.</p>
<p>The <i>ares_dns_record_query_get(3)</i> function is used to retrieve the details of a single DNS question in the provided <i>dnsrec</i> parameter. The index provided in the <i>idx</i> parameter must be less than the value returned from <i>ares_dns_record_query_cnt(3)</i>. The DNS question name will be returned in the variable pointed to by the <i>name</i> parameter, this may be provided as NULL if the name is not needed. This pointer will be invalided by any call to <i>ares_dns_record_query_set_name(3)</i>. The DNS question type will be returned in the variable pointed to by the <i>qtype</i> parameter, this may be provided as NULL if the type is not needed. The DNS question class will be returned in the variable pointed to by the <i>qclass</i> parameter, this may be provided as NULL if the class is not needed.</p>

 <h2>RETURN VALUES</h2>
<p><i>ares_dns_parse(3)</i>, <i>ares_dns_write(3)</i>, <i>ares_dns_record_create(3)</i>, <i>ares_dns_record_query_add(3)</i>, and <i>ares_dns_record_query_get(3)</i> all return an <i>ares_status_t</i> error code. <b>ARES_SUCCESS</b> is returned on success, <b>ARES_ENOMEM</b> is returned on out of memory, <b>ARES_EFORMERR</b> is returned on misuse.</p>
<p><i>ares_dns_record_get_id(3)</i>, <i>ares_dns_record_set_id(3)</i>, <i>ares_dns_record_get_flags(3)</i>, <i>ares_dns_record_get_opcode(3)</i>, <i>ares_dns_record_get_rcode(3)</i>, and <i>ares_dns_record_query_cnt(3)</i> all returned their prescribed datatype values and in general can't fail except for misuse cases, in which a 0 may be returned, however 0 can also be a valid return value for most of these functions.</p>

 <h2>AVAILABILITY</h2>
<p>These functions were first introduced in c-ares version 1.22.0.</p> <h2>SEE ALSO</h2>
<p><b>ares_dns_mapping</b>(3), <b>ares_dns_rr</b>(3), <b><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a></b>(3)</p>
