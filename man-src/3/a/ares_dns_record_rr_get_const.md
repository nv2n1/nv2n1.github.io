---
title: "ares_dns_record_rr_get_const(3)"
name: "ares_dns_record_rr_get_const"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_dns_record_rr_get_const/"
description: "ares_dns_record_rr_get_const – DNS Resource Record creating, reading, and writing functions."
---

<p>ares_dns_record_rr_add, ares_dns_record_rr_cnt, ares_dns_record_rr_del, ares_dns_record_rr_get, ares_dns_record_rr_get_const, ares_dns_rr_get_addr, ares_dns_rr_get_addr6, ares_dns_rr_get_bin, ares_dns_rr_get_abin_cnt, ares_dns_rr_get_abin, ares_dns_rr_get_class, ares_dns_rr_get_name, ares_dns_rr_get_opt, ares_dns_rr_get_opt_byid, ares_dns_rr_get_opt_cnt, ares_dns_rr_get_str, ares_dns_rr_get_ttl, ares_dns_rr_get_type, ares_dns_rr_get_u16, ares_dns_rr_get_u32, ares_dns_rr_get_u8, ares_dns_rr_key_t, ares_dns_rr_set_addr, ares_dns_rr_set_addr6, ares_dns_rr_set_bin, ares_dns_rr_add_abin, ares_dns_rr_del_abin, ares_dns_rr_set_opt, ares_dns_rr_set_str, ares_dns_rr_set_u16, ares_dns_rr_set_u32, ares_dns_rr_set_u8, ares_dns_section_t, ares_tlsa_match_t, ares_tlsa_selector_t, ares_tlsa_usage_t - DNS Resource Record creating, reading, and writing functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
size_t ares_dns_record_rr_cnt(const ares_dns_record_t *dnsrec,
                              ares_dns_section_t       sect);
ares_status_t ares_dns_record_rr_add(ares_dns_rr_t     **rr_out,
                                     ares_dns_record_t  *dnsrec,
                                     ares_dns_section_t  sect,
                                     const char         *name,
                                     ares_dns_rec_type_t type,
                                     ares_dns_class_t    rclass,
                                     unsigned int        ttl);
ares_dns_rr_t *ares_dns_record_rr_get(ares_dns_record_t *dnsrec,
                                      ares_dns_section_t sect,
                                      size_t             idx);
const ares_dns_rr_t *ares_dns_record_rr_get_const(const ares_dns_record_t *dnsrec,
                                                  ares_dns_section_t sect,
                                                  size_t idx);
ares_status_t ares_dns_record_rr_del(ares_dns_record_t *dnsrec,
                                     ares_dns_section_t sect,
                                     size_t             idx);
const char *ares_dns_rr_get_name(const ares_dns_rr_t *rr);
ares_dns_rec_type_t ares_dns_rr_get_type(const ares_dns_rr_t *rr);
ares_dns_class_t ares_dns_rr_get_class(const ares_dns_rr_t *rr);
unsigned int ares_dns_rr_get_ttl(const ares_dns_rr_t *rr);
ares_status_t ares_dns_rr_set_addr(ares_dns_rr_t        *dns_rr,
                                   ares_dns_rr_key_t     key,
                                   const struct in_addr *addr);
ares_status_t ares_dns_rr_set_addr6(ares_dns_rr_t              *dns_rr,
                                    ares_dns_rr_key_t           key,
                                    const struct ares_in6_addr *addr);
ares_status_t ares_dns_rr_set_str(ares_dns_rr_t    *dns_rr,
                                  ares_dns_rr_key_t key,
                                  const char       *val);
ares_status_t ares_dns_rr_set_u8(ares_dns_rr_t    *dns_rr,
                                 ares_dns_rr_key_t key,
                                 unsigned char     val);
ares_status_t ares_dns_rr_set_u16(ares_dns_rr_t    *dns_rr,
                                  ares_dns_rr_key_t key,
                                  unsigned short    val);
ares_status_t ares_dns_rr_set_u32(ares_dns_rr_t    *dns_rr,
                                  ares_dns_rr_key_t key,
                                  unsigned int      val);
ares_status_t ares_dns_rr_set_bin(ares_dns_rr_t       *dns_rr,
                                  ares_dns_rr_key_t    key,
                                  const unsigned char *val,
                                  size_t               len);
ares_status_t ares_dns_rr_add_abin(ares_dns_rr_t *dns_rr,
                                   ares_dns_rr_key_t key,
                                   const unsigned char *val,
                                   size_t len);
ares_status_t ares_dns_rr_del_abin(ares_dns_rr_t *dns_rr,
                                   ares_dns_rr_key_t key,
                                   size_t idx);
ares_status_t ares_dns_rr_set_opt(ares_dns_rr_t       *dns_rr,
                                  ares_dns_rr_key_t    key,
                                  unsigned short       opt,
                                  const unsigned char *val,
                                  size_t               val_len);
ares_status_t ares_dns_rr_del_opt_byid(ares_dns_rr_t       *dns_rr,
                                       ares_dns_rr_key_t    key,
                                       unsigned short       opt);
const struct in_addr *ares_dns_rr_get_addr(const ares_dns_rr_t *dns_rr,
                                           ares_dns_rr_key_t key);
const struct ares_in6_addr *ares_dns_rr_get_addr6(const ares_dns_rr_t *dns_rr,
                                                  ares_dns_rr_key_t key);
const char *ares_dns_rr_get_str(const ares_dns_rr_t *dns_rr,
                                ares_dns_rr_key_t    key);
unsigned char ares_dns_rr_get_u8(const ares_dns_rr_t *dns_rr,
                                 ares_dns_rr_key_t    key);
unsigned short ares_dns_rr_get_u16(const ares_dns_rr_t *dns_rr,
                                   ares_dns_rr_key_t    key);
unsigned int ares_dns_rr_get_u32(const ares_dns_rr_t *dns_rr,
                                 ares_dns_rr_key_t    key);
const unsigned char *ares_dns_rr_get_bin(const ares_dns_rr_t *dns_rr,
                                         ares_dns_rr_key_t key,
                                         size_t *len);
size_t ares_dns_rr_get_abin_cnt(const ares_dns_rr_t *dns_rr,
                                ares_dns_rr_key_t key);
const unsigned char *ares_dns_rr_get_abin(const ares_dns_rr_t *dns_rr,
                                          ares_dns_rr_key_t key, size_t idx,
                                          size_t *len);
size_t ares_dns_rr_get_opt_cnt(const ares_dns_rr_t *dns_rr,
                               ares_dns_rr_key_t    key);
unsigned short ares_dns_rr_get_opt(const ares_dns_rr_t  *dns_rr,
                                   ares_dns_rr_key_t     key,
                                   size_t                idx,
                                   const unsigned char **val,
                                   size_t               *val_len);
ares_bool_t ares_dns_rr_get_opt_byid(const ares_dns_rr_t  *dns_rr,
                                     ares_dns_rr_key_t     key,
                                     unsigned short        opt,
                                     const unsigned char **val,
                                     size_t *val_len);</code></pre><h2>ENUMERATIONS</h2>
<p><b>ares_dns_section_t -</b> DNS RR section types:</p>
<p><b>ARES_SECTION_ANSWER</b> - Answer section
<br/>
<b>ARES_SECTION_AUTHORITY</b> - Authority section
<br/>
<b>ARES_SECTION_ADDITIONAL</b> - Additional Information section
</p>
<p><b>ares_dns_rr_key_t -</b> Keys used for handling RR record parameters:</p>
<p><b>ARES_RR_A_ADDR</b> - A Record. Address. Datatype: <i>ARES_DATATYPE_INADDR</i>
<br/>
<b>ARES_RR_NS_NSDNAME</b> - NS Record. Name. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_CNAME_CNAME</b> - CNAME Record. CName. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_SOA_MNAME</b> - SOA Record. MNAME, Primary Source of Data. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_SOA_RNAME</b> - SOA Record. RNAME, Mailbox of person responsible. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_SOA_SERIAL</b> - SOA Record. Serial, version. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SOA_REFRESH</b> - SOA Record. Refresh, zone refersh interval. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SOA_RETRY</b> - SOA Record. Retry, failed refresh retry interval. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SOA_EXPIRE</b> - SOA Record. Expire, upper limit on authority. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SOA_MINIMUM</b> - SOA Record. Minimum, RR TTL. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_PTR_DNAME</b> - PTR Record. DNAME, pointer domain. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_HINFO_CPU</b> - HINFO Record. CPU. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_HINFO_OS</b> - HINFO Record. OS. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_MX_PREFERENCE</b> - MX Record. Preference. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_MX_EXCHANGE</b> - MX Record. Exchange, domain. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_TXT_DATA</b> - TXT Record. Data. Datatype: <i>ARES_DATATYPE_ABINP</i>
<br/>
<b>ARES_RR_SIG_TYPE_COVERED</b> - SIG Record. Type Covered. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SIG_ALGORITHM</b> - SIG Record. Algorithm. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_SIG_LABELS</b> - SIG Record. Labels. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_SIG_ORIGINAL_TTL</b> - SIG Record. Original TTL. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SIG_EXPIRATION</b> - SIG Record. Signature Expiration. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SIG_INCEPTION</b> - SIG Record. Signature Inception. Datatype: <i>ARES_DATATYPE_U32</i>
<br/>
<b>ARES_RR_SIG_KEY_TAG</b> - SIG Record. Key Tag. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SIG_SIGNERS_NAME</b> - SIG Record. Signer's Name. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_SIG_SIGNATURE</b> - SIG Record. Signature. Datatype: <i>ARES_DATATYPE_BIN</i>
<br/>
<b>ARES_RR_AAAA_ADDR</b> - AAAA Record. Address. Datatype: <i>ARES_DATATYPE_INADDR6</i>
<br/>
<b>ARES_RR_SRV_PRIORITY</b> - SRV Record. Priority. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SRV_WEIGHT</b> - SRV Record. Weight. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SRV_PORT</b> - SRV Record. Port. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SRV_TARGET</b> - SRV Record. Target domain. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_NAPTR_ORDER</b> - NAPTR Record. Order. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_NAPTR_PREFERENCE</b> - NAPTR Record. Preference. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_NAPTR_FLAGS</b> - NAPTR Record. Flags. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_NAPTR_SERVICES</b> - NAPTR Record. Services. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_NAPTR_REGEXP</b> - NAPTR Record. Regexp. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_NAPTR_REPLACEMENT</b> - NAPTR Record. Replacement. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_OPT_UDP_SIZE</b> - OPT Record. UDP Size. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_OPT_VERSION</b> - OPT Record. Version. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_OPT_FLAGS</b> - OPT Record. Flags. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_OPT_OPTIONS</b> - OPT Record. Options. See <i>ares_opt_param_t</i>. Datatype: <i>ARES_DATATYPE_OPT</i>
<br/>
<b>ARES_RR_TLSA_CERT_USAGE</b> - TLSA Record. Certificate Usage. See <i>ares_tlsa_usage_t</i>. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_TLSA_SELECTOR</b> - TLSA Record. Selector. See <i>ares_tlsa_selector_t</i>. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_TLSA_MATCH</b> - TLSA Record. Matching Type. See <i>ares_tlsa_match_t</i>. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_TLSA_DATA</b> - TLSA Record. Certificate Association Data. Datatype: <i>ARES_DATATYPE_BIN</i>
<br/>
<b>ARES_RR_SVCB_PRIORITY</b> - SVCB Record. SvcPriority. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_SVCB_TARGET</b> - SVCB Record. TargetName. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_SVCB_PARAMS</b> - SVCB Record. SvcParams. See <i>ares_svcb_param_t</i>. Datatype: <i>ARES_DATATYPE_OPT</i>
<br/>
<b>ARES_RR_HTTPS_PRIORITY</b> - HTTPS Record. SvcPriority. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_HTTPS_TARGET</b> - HTTPS Record. TargetName. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_HTTPS_PARAMS</b> - HTTPS Record. SvcParams. See <i>ares_svcb_param_t</i>. Datatype: <i>ARES_DATATYPE_OPT</i>
<br/>
<b>ARES_RR_URI_PRIORITY</b> - URI Record. Priority. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_URI_WEIGHT</b> - URI Record. Weight. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_URI_TARGET</b> - URI Record. Target domain. Datatype: <i>ARES_DATATYPE_NAME</i>
<br/>
<b>ARES_RR_CAA_CRITICAL</b> - CAA Record. Critical flag. Datatype: <i>ARES_DATATYPE_U8</i>
<br/>
<b>ARES_RR_CAA_TAG</b> - CAA Record. Tag/Property. Datatype: <i>ARES_DATATYPE_STR</i>
<br/>
<b>ARES_RR_CAA_VALUE</b> - CAA Record. Value. Datatype: <i>ARES_DATATYPE_BINP</i>
<br/>
<b>ARES_RR_RAW_RR_TYPE</b> - RAW Record. RR Type. Datatype: <i>ARES_DATATYPE_U16</i>
<br/>
<b>ARES_RR_RAW_RR_DATA</b> - RAW Record. RR Data. Datatype: <i>ARES_DATATYPE_BIN</i>
</p>
<p><b>ares_tlsa_usage_t -</b> TLSA Record <i>ARES_RR_TLSA_CERT_USAGE</i> known values</p>
<p><b>ARES_TLSA_USAGE_CA</b> - Certificate Usage 0. CA Constraint
<br/>
<b>ARES_TLSA_USAGE_SERVICE</b> - Certificate Usage 1. Service Certificate Constraint
<br/>
<b>ARES_TLSA_USAGE_TRUSTANCHOR</b> - Certificate Usage 2. Trust Anchor Assertion
<br/>
<b>ARES_TLSA_USAGE_DOMAIN</b> - Certificate Usage 3. Domain-issued certificate
</p>
<p><b>ares_tlsa_selector_t -</b> TLSA Record <i>ARES_RR_TLSA_SELECTOR</i> known values:</p>
<p><b>ARES_TLSA_SELECTOR_FULL</b> - Full Certificate
<br/>
<b>ARES_TLSA_SELECTOR_SUBJPUBKEYINFO</b> - DER-encoded SubjectPublicKeyInfo
</p>
<p><b>ares_tlsa_match_t -</b> TLSA Record <i>ARES_RR_TLSA_MATCH</i> known values:</p>
<p><b>ARES_TLSA_MATCH_EXACT</b> - Exact match
<br/>
<b>ARES_TLSA_MATCH_SHA256</b> - Sha256 match
<br/>
<b>ARES_TLSA_MATCH_SHA512</b> - Sha512 match
</p>

 <h2>DESCRIPTION</h2>
<p>The <i>ares_dns_record_rr_cnt(3)</i> function returns the number of resource records in the DNS record provided by the <i>dnsrec</i> parameter for the section provided in the <i>sect</i> parameter.</p>
<p>The <i>ares_dns_record_rr_add(3)</i> function adds a new resource record entry the the DNS record provided by the <i>dnsrec</i> parameter. The resulting resource record is stored into the variable pointed to by <i>rr_out.</i> The DNS section the resource record belongs to is specified by the <i>sect</i> parameter. The domain name associated with the resource record is specified by the <i>name</i> parameter, which can not be NULL but may be an empty string, or &quot;.&quot;. The resource record type is specified in the <i>type</i> parameter, along with the DNS record class in the <i>rclass</i> parameter, and the Time To Live (TTL) in the <i>ttl</i> parameter.</p>

<p>The <i>ares_dns_record_rr_get(3)</i> and <i>ares_dns_record_rr_get_const(3)</i> functions are used to retrieve the resource record pointer from the DNS record provided in the <i>dnsrec</i> parameter, for the resource record section provided in the <i>sect</i> parameter, for the specified index in the <i>idx</i> parameter. The index must be less than <i>ares_dns_record_rr_cnt(3)</i>. The former returns a writable pointer to the resource record, while the latter returns a read-only pointer to the resource record.</p>

<p>The <i>ares_dns_record_rr_del(3)</i> is used to delete a resource record from the DNS record specified in the <i>dnsrec</i> parameter. Its primary use is to remove a <i>ARES_REC_TYPE_OPT</i> record when needing to retry a query without EDNS support. The DNS RR section is specified via the <i>sect</i> parameter, and the index to remove is specified in the <i>idx</i> parameter. The index must be less than <i>ares_dns_record_rr_cnt(3)</i>.</p>

<p>The <i>ares_dns_rr_get_name(3)</i> function is used to retrieve the resource record domain name from the Resource Record pointer provided in the <i>rr</i> parameter.</p>
<p>The <i>ares_dns_rr_get_type(3)</i> function is used to retrieve the resource record type from the Resource Record pointer provided in the <i>rr</i> parameter.</p>
<p>The <i>ares_dns_rr_get_class(3)</i> function is used to retrieve the resource record class from the Resource Record pointer provided in the <i>rr</i> parameter.</p>
<p>The <i>ares_dns_rr_get_ttl(3)</i> function is used to retrieve the resource record class Time to Live (TTL) from the Resource Record pointer provided in the <i>rr</i> parameter.</p>
<p>The <i>ares_dns_rr_set_addr(3)</i> function is used to set an IPv4 address for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_INADDR</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>addr</i> parameter.</p>
<p>The <i>ares_dns_rr_set_addr6(3)</i> function is used to set an IPv6 address for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_INADDR6</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>addr</i> parameter.</p>
<p>The <i>ares_dns_rr_set_str(3)</i> function is used to set a string for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_STR</i> or <i>ARES_DATATYPE_NAME</i>. Most strings are limited to 255 bytes, however some records, such as a TXT record may allow longer as they are output as multiple strings. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter.</p>
<p>The <i>ares_dns_rr_set_u8(3)</i> function is used to set an 8bit unsigned value for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_U8</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter.</p>
<p>The <i>ares_dns_rr_set_u16(3)</i> function is used to set an 16bit unsigned value for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_U16</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter.</p>
<p>The <i>ares_dns_rr_set_u32(3)</i> function is used to set an 32bit unsigned value for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_U32</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter.</p>
<p>The <i>ares_dns_rr_set_bin(3)</i> function is used to set a binary value for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_BIN</i> or <i>ARES_DATATYPE_BINP</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter. And the associated value length is provided in the <i>len</i> parameter.</p>
<p>The <i>ares_dns_rr_add_abin(3)</i> function is used to append a binary value in the array for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_ABINP</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the value is provided in the <i>val</i> parameter. And the associated value length is provided in the <i>len</i> parameter.</p>
<p>The <i>ares_dns_rr_del_abin(3)</i> function is used to delete a binary value in the array for the associated resource record key/parameter when the datatype is <i>ARES_DATATYPE_ABINP</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter, the key/parameter is provided in the <i>key</i> parameter, and the index to remove is provided in the <i>idx</i> parameter.</p>
<p>The <i>ares_dns_rr_set_opt(3)</i> function is used to set option/parameter keys and values for the resource record when the datatype is <i>ARES_DATATYPE_OPT</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter. They key/parameter is provided in the <i>key</i> parameter. The option/parameter value specific to the resource record is provided in the <i>opt</i> parameter, and this is left to the user to determine the appropriate value to use. Some known values may be provided by <i>ares_svcb_param_t</i> and <i>ares_opt_param_t</i> enumerations. The value for the option is always provided in binary form in <i>val</i> with length provided in <i>val_len.</i></p>
<p>The <i>ares_dns_rr_del_opt_byid(3)</i> function is used to delete option/parameter keys and values for the resource record when the datatype is <i>ARES_DATATYPE_OPT</i>. The resource record to be modified is provided in the <i>dns_rr</i> parameter. They key/parameter is provided in the <i>key</i> parameter. The option/parameter value specific to the resource record is provided in the <i>opt</i> parameter. This function returns <i>ARES_SUCCESS</i> if the record is successfully removed, or <i>ARES_ENOTFOUND</i> if the record could not be found.</p>
<p>The <i>ares_dns_rr_get_addr(3)</i> function is used to retrieve the IPv4 address from the resource record when the datatype is <i>ARES_DATATYPE_INADDR</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_addr6(3)</i> function is used to retrieve the IPv6 address from the resource record when the datatype is <i>ARES_DATATYPE_INADDR6</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_str(3)</i> function is used to retrieve a string from the resource record when the datatype is <i>ARES_DATATYPE_STR</i> or <i>ARES_DATATYPE_NAME</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_u8(3)</i> function is used to retrieve an 8bit integer from the resource record when the datatype is <i>ARES_DATATYPE_U8</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_u16(3)</i> function is used to retrieve a 16bit integer from the resource record when the datatype is <i>ARES_DATATYPE_U16</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_u32(3)</i> function is used to retrieve a 32bit integer from the resource record when the datatype is <i>ARES_DATATYPE_U32</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_bin(3)</i> function is used to retrieve binary data from the resource record when the datatype is <i>ARES_DATATYPE_BIN</i> or <i>ARES_DATATYPE_BINP</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter, and length is stored into the variable pointed to by <i>len.</i></p>
<p>The <i>ares_dns_rr_get_abin_cnt(3)</i> function is used to retrieve the count of the array of stored binary values from the resource record when the datatype is <i>ARES_DATATYPE_ABINP</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter.</p>
<p>The <i>ares_dns_rr_get_abin(3)</i> function is used to retrieve binary data from the resource record array when the datatype is <i>ARES_DATATYPE_ABINP</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter, and the index to retrieve from the array is provided by the <i>idx</i> parameter, and length is stored into the variable pointed to by <i>len.</i></p>
<p>The <i>ares_dns_rr_get_opt_cnt(3)</i> function is used to retrieve the count of options/parameters associated with the resource record when the datatype is <i>ARES_DATATYPE_OPT</i>. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key.</i></p>
<p>The <i>ares_dns_rr_get_opt(3)</i> function is used to retrieve binary option data from the resource record when the datatype is <i>ARES_DATATYPE_OPT</i> for the specified index. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter, the index to retrieve the option data from is provided in the <i>idx</i> parameter. The value is stored into the variable pointed to by <i>val</i> and length is stored into the variable pointed to by <i>val_len.</i></p>
<p>The <i>ares_dns_rr_get_opt_byid(3)</i> function is used to retrieve binary option data from the resource record when the datatype is <i>ARES_DATATYPE_OPT</i> for the specified option identifier, if it exists. The resource record is provided in the <i>dns_rr</i> parameter and the key/parameter to retrieve is provided in the <i>key</i> parameter, the identifier to retrieve the option data from is provided in the <i>opt</i> parameter. The value is stored into the variable pointed to by <i>val</i> and length is stored into the variable pointed to by <i>val_len.</i></p>

 <h2>RETURN VALUES</h2>
<p><i>ares_dns_record_rr_cnt(3)</i> and <i>ares_dns_rr_get_opt_cnt(3)</i> return the respective counts.</p>
<p><i>ares_dns_record_rr_add(3)</i>, <i>ares_dns_record_rr_del(3)</i>, <i>ares_dns_rr_set_addr(3)</i>, <i>ares_dns_rr_set_addr6(3)</i>, <i>ares_dns_rr_set_str(3)</i>, <i>ares_dns_rr_set_u8(3)</i>, <i>ares_dns_rr_set_u16(3)</i>, <i>ares_dns_rr_set_u32(3)</i>, <i>ares_dns_rr_set_bin(3)</i>, <i>ares_dns_rr_add_abin(3)</i>, <i>ares_dns_rr_del_abin(3)</i>, and <i>ares_dns_rr_set_opt(3)</i> all return an <i>ares_status_t</i> error code. <b>ARES_SUCCESS</b> is returned on success, <b>ARES_ENOMEM</b> is returned on out of memory, <b>ARES_EFORMERR</b> is returned on misuse.</p>

<p><i>ares_dns_rr_get_name(3)</i>, <i>ares_dns_rr_get_type(3)</i>, <i>ares_dns_rr_get_class(3)</i>, <i>ares_dns_rr_get_ttl(3)</i>, <i>ares_dns_rr_get_addr(3)</i>, <i>ares_dns_rr_get_addr6(3)</i>, <i>ares_dns_rr_get_str(3)</i>, <i>ares_dns_rr_get_u8(3)</i>, <i>ares_dns_rr_get_u16(3)</i>, <i>ares_dns_rr_get_u32(3)</i>, <i>ares_dns_rr_get_bin(3)</i>, <i>ares_dns_rr_get_abin_cnt(3)</i>, <i>ares_dns_rr_get_abin(3)</i>, <i>ares_dns_rr_get_opt(3)</i> all return their prescribed datatype values and in general can't fail except for misuse cases, in which a 0 (or NULL) may be returned, however 0 can also be a valid return value for most of these functions.</p>
<p><i>ares_dns_record_rr_get(3)</i> and <i>ares_dns_record_rr_get_const(3)</i> will return the requested resource record pointer or NULL on failure (misuse).</p>
<p><i>ares_dns_rr_get_opt_byid(3)</i> will return ARES_TRUE if the option was found, otherwise ARES_FALSE if not found (or misuse).</p>
 <h2>AVAILABILITY</h2>
<p>These functions were first introduced in c-ares version 1.22.0.</p> <h2>SEE ALSO</h2>
<p><b>ares_dns_mapping</b>(3), <b>ares_dns_record</b>(3), <b><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a></b>(3)</p>
