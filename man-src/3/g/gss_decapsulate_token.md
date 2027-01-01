---
title: "gss_decapsulate_token(3)"
name: "gss_decapsulate_token"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_decapsulate_token/"
description: "gss_decapsulate_token – API function"
---

<p>gss_decapsulate_token – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_decapsulate_token(gss_const_buffer_t input_token, gss_const_OID token_oid, gss_buffer_t output_token);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gss_const_buffer_t input_token</dt> 
<dd>(buffer, opaque, read) Buffer with GSS-API context token.</dd> 
<dt>gss_const_OID token_oid</dt> 
<dd>(Object ID, read) Expected object identifier of token.</dd> 
<dt>gss_buffer_t output_token</dt> 
<dd>(buffer, opaque, modify) Decapsulated token data; <br/> caller must release with <b>gss_release_buffer()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Remove the mechanism-independent token header from an initial GSS-API context token. Unwrap a buffer in the mechanism-independent token format. This is the reverse of <b>gss_encapsulate_token()</b>. The translation is loss-less, all data is preserved as is. This function is standardized in RFC 6339.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Indicates successful completion, and that output parameters holds correct information.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: Means that the token failed consistency checks (e.g., OID mismatch or ASN.1 DER length errors).</p>
<p>`GSS_S_FAILURE`: Indicates that decapsulation failed for reasons unspecified at the GSS-API level.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
