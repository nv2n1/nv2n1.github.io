---
title: "shishi_kdc_process(3)"
name: "shishi_kdc_process"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdc_process/"
description: "shishi_kdc_process – API function"
---

<p>shishi_kdc_process – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdc_process(Shishi * handle, Shishi_asn1 kdcreq, Shishi_asn1 kdcrep, Shishi_key * key, int keyusage, Shishi_asn1 * enckdcreppart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>Input variable holding the transmitted KDC-REQ.</dd> 
<dt>Shishi_asn1 kdcrep</dt> 
<dd>Input variable holding the received KDC-REP.</dd> 
<dt>Shishi_key * key</dt> 
<dd>Input pointet to key for decrypting parts of <i>kdcrep</i>.</dd> 
<dt>int keyusage</dt> 
<dd>Kerberos key usage code.</dd> 
<dt>Shishi_asn1 * enckdcreppart</dt> 
<dd>Output pointer for the extracted EncKDCRepPart.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Processes a KDC client exchange and extracts a decrypted EncKDCRepPart, holding details about the received ticket. Use <b>shishi_kdcrep_get_ticket()</b> to extract the ticket itself. This function verifies the various conditions that must hold if the response is to be considered valid. In particular, it compares nonces (using <b>shishi_kdc_check_nonce()</b>), and if the exchange was an AS exchange, it also checks cname and crealm (using <b>shishi_as_check_cname()</b>, <b>shishi_as_check_crealm()</b>).</p>
<p>Usually <b>shishi_as_process()</b> and <b>shishi_tgs_process()</b> should be used instead of this call, since they simplify computation of the decryption key.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if the KDC client exchange was successful. Multiple failure conditions are possible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
