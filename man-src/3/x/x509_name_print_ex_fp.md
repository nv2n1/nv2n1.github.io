---
title: "X509_NAME_print_ex_fp(3)"
name: "x509_name_print_ex_fp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_name_print_ex_fp/"
description: "X509_NAME_print_ex, X509_NAME_print_ex_fp, X509_NAME_print, X509_NAME_oneline – X509_NAME printing routines"
---

<p>X509_NAME_print_ex, X509_NAME_print_ex_fp, X509_NAME_print, X509_NAME_oneline – X509_NAME printing routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_NAME_print_ex(BIO *out, const X509_NAME *nm,
                        int indent, unsigned long flags);
 int X509_NAME_print_ex_fp(FILE *fp, const X509_NAME *nm,
                           int indent, unsigned long flags);
 char *X509_NAME_oneline(const X509_NAME *a, char *buf, int size);
 int X509_NAME_print(BIO *bp, const X509_NAME *name, int obase);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_NAME_print_ex()</b> prints a human readable version of <i>nm</i> to BIO <i>out</i>. Each line (for multiline formats) is indented by <i>indent</i> spaces. The output format can be extensively customised by use of the <i>flags</i> parameter.</p>
<p><b>X509_NAME_print_ex_fp()</b> is identical to <b>X509_NAME_print_ex()</b> except the output is written to FILE pointer <i>fp</i>.</p>
<p><b>X509_NAME_oneline()</b> prints an ASCII version of <i>a</i> to <i>buf</i>. This supports multi-valued RDNs and escapes <b>/</b> and <b>+</b> characters in values. If <i>buf</i> is <b>NULL</b> then a buffer is dynamically allocated and returned, and <i>size</i> is ignored. Otherwise, at most <i>size</i> bytes will be written, including the ending '\0', and <i>buf</i> is returned.</p>
<p><b>X509_NAME_print()</b> prints out <i>name</i> to <i>bp</i> on a single line. The <i>obase</i> parameter is ignored and retained only for API compatibility.</p> <h2>NOTES</h2>
<p>The functions <b>X509_NAME_oneline()</b> and <b>X509_NAME_print()</b> produce a non standard output form, they don't handle multi-character fields and have various quirks and inconsistencies. Their use is strongly discouraged in new applications and they could be deprecated in a future release.</p>
<p>Although there are a large number of possible flags for most purposes <b>XN_FLAG_ONELINE</b>, <b>XN_FLAG_MULTILINE</b> or <b>XN_FLAG_RFC2253</b> will suffice. As noted on the <b><a href="/docs/linux/man/3-asn1_string_print_ex/">ASN1_STRING_print_ex</a></b>(3) manual page for UTF8 terminals the <b>ASN1_STRFLGS_ESC_MSB</b> should be unset: so for example <b>XN_FLAG_ONELINE &amp; ~ASN1_STRFLGS_ESC_MSB</b> would be used.</p>
<p>The complete set of the flags supported by <b>X509_NAME_print_ex()</b> is listed below.</p>
<p>Several options can be ored together.</p>
<p>The options <b>XN_FLAG_SEP_COMMA_PLUS</b>, <b>XN_FLAG_SEP_CPLUS_SPC</b>, <b>XN_FLAG_SEP_SPLUS_SPC</b> and <b>XN_FLAG_SEP_MULTILINE</b> determine the field separators to use. Two distinct separators are used between distinct RelativeDistinguishedName components and separate values in the same RDN for a multi-valued RDN. Multi-valued RDNs are currently very rare so the second separator will hardly ever be used.</p>
<p><b>XN_FLAG_SEP_COMMA_PLUS</b> uses comma and plus as separators. <b>XN_FLAG_SEP_CPLUS_SPC</b> uses comma and plus with spaces: this is more readable that plain comma and plus. <b>XN_FLAG_SEP_SPLUS_SPC</b> uses spaced semicolon and plus. <b>XN_FLAG_SEP_MULTILINE</b> uses spaced newline and plus respectively.</p>
<p>If <b>XN_FLAG_DN_REV</b> is set the whole DN is printed in reversed order.</p>
<p>The fields <b>XN_FLAG_FN_SN</b>, <b>XN_FLAG_FN_LN</b>, <b>XN_FLAG_FN_OID</b>, <b>XN_FLAG_FN_NONE</b> determine how a field name is displayed. It will use the short name (e.g. CN) the long name (e.g. commonName) always use OID numerical form (normally OIDs are only used if the field name is not recognised) and no field name respectively.</p>
<p>If <b>XN_FLAG_SPC_EQ</b> is set then spaces will be placed around the '=' character separating field names and values.</p>
<p>If <b>XN_FLAG_DUMP_UNKNOWN_FIELDS</b> is set then the encoding of unknown fields is printed instead of the values.</p>
<p>If <b>XN_FLAG_FN_ALIGN</b> is set then field names are padded to 20 characters: this is only of use for multiline format.</p>
<p>Additionally all the options supported by <b>ASN1_STRING_print_ex()</b> can be used to control how each field value is displayed.</p>
<p>In addition a number options can be set for commonly used formats.</p>
<p><b>XN_FLAG_RFC2253</b> sets options which produce an output compatible with RFC2253. It is equivalent to: <br/> &quot;ASN1_STRFLGS_RFC2253 | XN_FLAG_SEP_COMMA_PLUS | XN_FLAG_DN_REV <br/> | XN_FLAG_FN_SN | XN_FLAG_DUMP_UNKNOWN_FIELDS&quot;</p>
<p><b>XN_FLAG_ONELINE</b> is a more readable one line format which is the same as: <br/> &quot;ASN1_STRFLGS_RFC2253 | ASN1_STRFLGS_ESC_QUOTE | XN_FLAG_SEP_CPLUS_SPC <br/> | XN_FLAG_SPC_EQ | XN_FLAG_FN_SN&quot;</p>
<p><b>XN_FLAG_MULTILINE</b> is a multiline format which is the same as: <br/> &quot;ASN1_STRFLGS_ESC_CTRL | ASN1_STRFLGS_ESC_MSB | XN_FLAG_SEP_MULTILINE <br/> | XN_FLAG_SPC_EQ | XN_FLAG_FN_LN | XN_FLAG_FN_ALIGN&quot;</p>
<p><b>XN_FLAG_COMPAT</b> uses a format identical to <b>X509_NAME_print()</b>: in fact it calls <b>X509_NAME_print()</b> internally.</p> <h2>RETURN VALUES</h2>
<p><b>X509_NAME_oneline()</b> returns a valid string on success or NULL on error.</p>
<p><b>X509_NAME_print()</b> returns 1 on success or 0 on error.</p>
<p><b>X509_NAME_print_ex()</b> and <b>X509_NAME_print_ex_fp()</b> return 1 on success or 0 on error if the <b>XN_FLAG_COMPAT</b> is set, which is the same as <b>X509_NAME_print()</b>. Otherwise, it returns -1 on error or other values on success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asn1_string_print_ex/">ASN1_STRING_print_ex</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
