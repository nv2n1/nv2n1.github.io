---
title: "NAME_CONSTRAINTS_check_CN(3)"
name: "name_constraints_check_cn"
section: "3"
letter: "n"
url: "/docs/linux/man/3-name_constraints_check_cn/"
description: "NAME_CONSTRAINTS_check, NAME_CONSTRAINTS_check_CN – check a certificate's names against a name constraints extension"
---

<p>NAME_CONSTRAINTS_check, NAME_CONSTRAINTS_check_CN – check a certificate's names against a name constraints extension</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int NAME_CONSTRAINTS_check(const X509 *x, NAME_CONSTRAINTS *nc);
 int NAME_CONSTRAINTS_check_CN(const X509 *x, NAME_CONSTRAINTS *nc);</code></pre><h2>DESCRIPTION</h2>
<p><b>NAME_CONSTRAINTS_check()</b> tests whether the names asserted by certificate <i>x</i> satisfy the name constraints <i>nc</i>. It implements the matching primitive of RFC 5280 section 4.2.1.10: given a constraint set (a <b>NAME_CONSTRAINTS</b> structure containing zero or more <b>permittedSubtrees</b> and <b>excludedSubtrees</b>) and a candidate certificate, decide whether the certificate's names fall within the permitted subtrees and outside the excluded subtrees.</p>
<p>The names considered by <b>NAME_CONSTRAINTS_check()</b> are:</p>
<ul> <li>The certificate's subject distinguished name, matched as a <b>directoryName</b> general-name type. The subject is considered only when it is nonempty.</li> <li>Each <b>emailAddress</b> attribute appearing within the subject distinguished name, matched as an <b>rfc822Name</b> general-name type. These attributes are the historical, pre-SAN way of expressing an email address in a certificate's subject, and RFC 5280 requires that they be subjected to name-constraint checking.</li> <li>Each entry in the certificate's subject alternative name extension, matched according to its declared general-name type.</li>
</ul>
<p><b>NAME_CONSTRAINTS_check()</b> implements matching for the following general-name types: <b>directoryName</b>, <b>dNSName</b>, <b>rfc822Name</b>, <b>uniformResourceIdentifier</b>, and <b>iPAddress</b>. The <b>otherName</b> form <b>id-on-SmtpUTF8Mailbox</b> (RFC 8398) is additionally matched against <b>rfc822Name</b> subtrees. Any other general-name type, including <b>x400Address</b>, <b>ediPartyName</b>, <b>registeredID</b>, and other <b>otherName</b> forms, yields <b>X509_V_ERR_UNSUPPORTED_CONSTRAINT_TYPE</b>.</p>
<p>For each name considered, the function evaluates two conditions:</p>
<ul> <li>If <i>nc</i> contains at least one <b>permittedSubtree</b> of the same general-name type as the name, the name must match at least one of those permitted subtrees. If <i>nc</i> contains no permitted subtrees of that type, no permitted-subtrees test is imposed on names of that type.</li> <li>The name must not match any <b>excludedSubtree</b> of the same general-name type in <i>nc</i>.</li>
</ul>
<p>The function returns at the first violation encountered; it does not collect or report multiple failures.</p>
<p>For <b>dNSName</b> entries, matching follows the byte/label algorithm of RFC 5280 section 4.2.1.10, which RFC 5280 mandates when no protocol-specific matching rules apply. Because this match is performed without awareness of any specific higher-level protocol, additional matching rules defined by later or more specific protocols must be applied independently of this function to the certificate chain.</p>
<p><b>NAME_CONSTRAINTS_check()</b> performs only the constraint match for a single certificate against a single constraint set. It does <b>not</b> perform the chain-wide enforcement of RFC 5280 section 6.1.4(g)-(j): callers wishing to enforce name constraints across an entire certification path must walk the chain themselves and apply each ancestor's constraint set to certificates lower in the chain, observing the usual exceptions (for example, self-issued intermediate certificates are exempt from constraints imposed by certificates above them, except when they are the leaf of the chain). For full RFC 5280 name-constraint enforcement integrated with chain validation, applications should use <b>X509_verify_cert</b>(3), which performs this internally.</p>
<p><b>NAME_CONSTRAINTS_check()</b> enforces an implementation limit on the product of the certificate's name count and the constraint set's subtree count, to prevent computationally expensive matching on pathological input. If that limit is exceeded the function returns <b>X509_V_ERR_UNSPECIFIED</b> without performing any matching. The current limit is 2**20 (1,048,576) on the product of the name count (subject DN entries plus <b>subjectAltName</b> entries) and the subtree count (<b>permittedSubtrees</b> plus <b>excludedSubtrees</b>).</p> <h2>RETURN VALUES</h2>
<p><b>NAME_CONSTRAINTS_check()</b> returns <b>X509_V_OK</b> if every name considered satisfies the constraints. Otherwise it returns one of the following <b>X509_V_ERR_*</b> codes:</p>
<dl> 
<dt><b>X509_V_ERR_PERMITTED_VIOLATION</b></dt> 
<dd>A name of a type for which <i>nc</i> contains at least one permitted subtree failed to match any of those subtrees.</dd> 
<dt><b>X509_V_ERR_EXCLUDED_VIOLATION</b></dt> 
<dd>A name matched an excluded subtree.</dd> 
<dt><b>X509_V_ERR_SUBTREE_MINMAX</b></dt> 
<dd>A subtree in <i>nc</i> specified a <b>minimum</b> other than 0 or a <b>maximum</b> at all. RFC 5280 requires that these <b>GeneralSubtree</b> fields not be used, and a constraint set that uses them cannot be processed.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_CONSTRAINT_TYPE</b></dt> 
<dd>A general-name type for which matching is not implemented was encountered. The list of supported types is given in the DESCRIPTION above.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_NAME_SYNTAX</b></dt> 
<dd>A name in the certificate is encoded in a way that cannot be matched (for example, an <b>emailAddress</b> attribute in the subject that is not encoded as an <b>IA5String</b>).</dd> 
<dt><b>X509_V_ERR_UNSPECIFIED</b></dt> 
<dd>The product of the certificate's name count and the constraint set's subtree count exceeded the implementation limit; no matching was performed.</dd>
</dl>
<p>Other <b>X509_V_ERR_*</b> codes may be returned by deeper name-matching helpers (for example, codes arising from individual general-name type comparisons). Callers should treat the return value as the authoritative success/failure signal and treat any value other than <b>X509_V_OK</b> as a failure, rather than enumerating the specific codes above.</p> <h2>NOTES</h2>
<p><b>NAME_CONSTRAINTS_check()</b> does not match the certificate's commonName against <b>dNSName</b> name constraints; that check is provided by a separate function, <b>NAME_CONSTRAINTS_check_CN</b>(). The commonName-as-DNS-identity practice is a legacy concern: modern certificates assert DNS identities through <b>dNSName</b> entries in the subject alternative name extension, which <b>NAME_CONSTRAINTS_check()</b> already covers. <b>NAME_CONSTRAINTS_check_CN()</b> is required only for older certificates that express a DNS identity through their commonName instead of, or in addition to, the SAN; for certificates conforming to modern profiles a call to <b>NAME_CONSTRAINTS_check()</b> alone is generally sufficient.</p> <h2>BUGS</h2>
<p>RFC 9525's wildcard semantics apply only to presented-identifier matching for TLS service identity, and explicitly call out they are not valid for any other purpose; they do not define wildcard handling for name-constraint matching. <b>NAME_CONSTRAINTS_check()</b> therefore follows RFC 5280's requirements for when this is undefined, and treats the <b>*</b> character in a <b>dNSName</b> as a literal label component, per the RFC 5280 algorithm, which is often contrary to caller expectation.</p>
<p>Even if specified in the future, due to the &quot;fallback implementation&quot; nature of matching wildcards in SAN <b>dNSName</b> entries specified by RFC 5280, name constraint behaviour in the presence of wildcards should not be strictly relied upon across implementations and protocols. This matters most for the use of <b>excluded names</b> constraints, which should not be relied upon to reliably constrain signing certificates for a PKI in a security dependent manner unless the consumers of these certificates are themselves known to be constrained by other means to only use implementations that provide different semantics, or the PKI can be constrained by other means to ensure that wildcards are never issued from such signing certificates.</p> <h2>SEE ALSO</h2>
<p><b>X509_verify_cert</b>(3), <b>X509_VERIFY_PARAM_set_flags</b>(3)</p> <h2>HISTORY</h2>
<p><b>NAME_CONSTRAINTS_check()</b> was added in OpenSSL 1.0.0.</p>
<p><b>NAME_CONSTRAINTS_check_CN()</b> was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
