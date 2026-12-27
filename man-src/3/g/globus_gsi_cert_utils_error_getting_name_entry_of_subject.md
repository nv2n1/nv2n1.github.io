---
title: "globus_gsi_cert_utils_error_getting_name_entry_of_subject(3)"
name: "globus_gsi_cert_utils_error_getting_name_entry_of_subject"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_cert_utils_error_getting_name_entry_of_subject/"
description: "globus_gsi_cert_utils_constants – Cert Utils Constants"
---

<p>globus_gsi_cert_utils_constants – Cert Utils Constants</p>
<p> <br/> - Cert Utils Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef enum globus_gsi_cert_utils_cert_type_e globus_gsi_cert_utils_cert_type_t</code></pre><h3>Enumerations</h3><p>enum globus_gsi_cert_utils_error_t { GLOBUS_GSI_CERT_UTILS_ERROR_SUCCESS = 0, GLOBUS_GSI_CERT_UTILS_ERROR_GETTING_NAME_ENTRY_OF_SUBJECT = 1, GLOBUS_GSI_CERT_UTILS_ERROR_COPYING_SUBJECT = 2, GLOBUS_GSI_CERT_UTILS_ERROR_GETTING_CN_ENTRY = 3, GLOBUS_GSI_CERT_UTILS_ERROR_ADDING_CN_TO_SUBJECT = 4, GLOBUS_GSI_CERT_UTILS_ERROR_OUT_OF_MEMORY = 5, GLOBUS_GSI_CERT_UTILS_ERROR_UNEXPECTED_FORMAT = 6, GLOBUS_GSI_CERT_UTILS_ERROR_NON_COMPLIANT_PROXY = 7, GLOBUS_GSI_CERT_UTILS_ERROR_DETERMINING_CERT_TYPE = 8, GLOBUS_GSI_CERT_UTILS_ERROR_LAST = 9 } enum globus_gsi_cert_utils_cert_type_e { GLOBUS_GSI_CERT_UTILS_TYPE_DEFAULT = 0, GLOBUS_GSI_CERT_UTILS_TYPE_EEC = (1 &lt;&lt; 0), GLOBUS_GSI_CERT_UTILS_TYPE_CA = (1 &lt;&lt; 1), GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2 = (1 &lt;&lt; 2), GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3 = (1 &lt;&lt; 3), GLOBUS_GSI_CERT_UTILS_TYPE_RFC = (1 &lt;&lt; 4), GLOBUS_GSI_CERT_UTILS_TYPE_FORMAT_MASK, GLOBUS_GSI_CERT_UTILS_TYPE_IMPERSONATION_PROXY = (1 &lt;&lt; 5), GLOBUS_GSI_CERT_UTILS_TYPE_LIMITED_PROXY = (1 &lt;&lt; 6), GLOBUS_GSI_CERT_UTILS_TYPE_RESTRICTED_PROXY = (1 &lt;&lt; 7), GLOBUS_GSI_CERT_UTILS_TYPE_INDEPENDENT_PROXY = (1 &lt;&lt; 8), GLOBUS_GSI_CERT_UTILS_TYPE_PROXY_MASK, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_IMPERSONATION_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_INDEPENDENT_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_LIMITED_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_RESTRICTED_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2_LIMITED_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_RFC_IMPERSONATION_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_RFC_INDEPENDENT_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_RFC_LIMITED_PROXY, GLOBUS_GSI_CERT_UTILS_TYPE_RFC_RESTRICTED_PROXY }</p><h2>Detailed Description</h2>
<p>Cert Utils Constants.</p>

 <h2>Typedef Documentation</h2> <h3>typedef enum <b>globus_gsi_cert_utils_cert_type_e</b> <b>globus_gsi_cert_utils_cert_type_t</b></h3>
<p>Certificate Types.</p>

<p>These certificate types are used to describe some properties of a certificate and to specify what type of proxy should be generated in the proxy core code. There are two non-proxy types of certificates understood by Globus: EEC (End-Entity Certificate) and CA (Certificate Authority Certificates), three proxy formats (GSI 2 &quot;legacy&quot; proxies, GSI 3 &quot;Draft&quot; proxies, and RFC 3820-compliant proxies), and four types of proxy (limited, impersonation &quot;full&quot;, restricted, and independent). The latter two types are not expressible in the GSI 2 format.</p>

<p>In addition to enumerations for the concrete renderings of certificate format and type combined, there are default, formats-without-types and types-without-formats so that application logic which uses the proxy library can request default proxy formats which are compatible with the issuing certificate.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_cert_utils_cert_type_e</b></h3>
<p>Certificate Types.</p>

<p>These certificate types are used to describe some properties of a certificate and to specify what type of proxy should be generated in the proxy core code. There are two non-proxy types of certificates understood by Globus: EEC (End-Entity Certificate) and CA (Certificate Authority Certificates), three proxy formats (GSI 2 &quot;legacy&quot; proxies, GSI 3 &quot;Draft&quot; proxies, and RFC 3820-compliant proxies), and four types of proxy (limited, impersonation &quot;full&quot;, restricted, and independent). The latter two types are not expressible in the GSI 2 format.</p>

<p>In addition to enumerations for the concrete renderings of certificate format and type combined, there are default, formats-without-types and types-without-formats so that application logic which uses the proxy library can request default proxy formats which are compatible with the issuing certificate.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_DEFAULT </i></b></dt> 
<dd>Default proxy type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_EEC </i></b></dt> 
<dd>A end entity certificate</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_CA </i></b></dt> 
<dd>A CA certificate</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2 </i></b></dt> 
<dd>Legacy Proxy Format</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3 </i></b></dt> 
<dd>X.509 Proxy Certificate Profile (draft) Proxy Format</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RFC </i></b></dt> 
<dd>X.509 Proxy Certificate Profile Compliant Proxy Format</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_FORMAT_MASK </i></b></dt> 
<dd>Proxy certificate formats mask</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_IMPERSONATION_PROXY </i></b></dt> 
<dd>Impersonation proxy type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_LIMITED_PROXY </i></b></dt> 
<dd>Limited proxy type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RESTRICTED_PROXY </i></b></dt> 
<dd>Restricted proxy type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_INDEPENDENT_PROXY </i></b></dt> 
<dd>Independent proxy type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_PROXY_MASK </i></b></dt> 
<dd>Proxy types mask</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_IMPERSONATION_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile (pre-RFC) compliant impersonation proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_INDEPENDENT_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile (pre-RFC) compliant independent proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_LIMITED_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile (pre-RFC) compliant limited proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_3_RESTRICTED_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile (pre-RFC) compliant restricted proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2_PROXY </i></b></dt> 
<dd>A legacy Globus impersonation proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_GSI_2_LIMITED_PROXY </i></b></dt> 
<dd>A legacy Globus limited impersonation proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RFC_IMPERSONATION_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile RFC compliant impersonation proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RFC_INDEPENDENT_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile RFC compliant independent proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RFC_LIMITED_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile RFC compliant limited proxy</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_TYPE_RFC_RESTRICTED_PROXY </i></b></dt> 
<dd>A X.509 Proxy Certificate Profile RFC compliant restricted proxy</dd>
</dl> <h3>enum <b>globus_gsi_cert_utils_error_t</b></h3>
<p>Cert Utils Error Codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_GETTING_NAME_ENTRY_OF_SUBJECT </i></b></dt> 
<dd>Failed to retrieve a subcomponent of the subject</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_COPYING_SUBJECT </i></b></dt> 
<dd>A error occurred while trying to copy a X.509 subject</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_GETTING_CN_ENTRY </i></b></dt> 
<dd>Failed to retrieve a CN subcomponent of the subject</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_ADDING_CN_TO_SUBJECT </i></b></dt> 
<dd>Failed to add a CN component to a X.509 subject name</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_OUT_OF_MEMORY </i></b></dt> 
<dd>Out of memory</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_UNEXPECTED_FORMAT </i></b></dt> 
<dd>Something unexpected happen while converting a string subject to a X509_NAME structure</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_NON_COMPLIANT_PROXY </i></b></dt> 
<dd>Proxy does not comply with the expected format</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_DETERMINING_CERT_TYPE </i></b></dt> 
<dd>Couldn't dtermine the certificate type</dd> 
<dt><b><i>GLOBUS_GSI_CERT_UTILS_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_cert_utils from the source code.</p>
