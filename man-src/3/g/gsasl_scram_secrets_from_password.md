---
title: "gsasl_scram_secrets_from_password(3)"
name: "gsasl_scram_secrets_from_password"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_scram_secrets_from_password/"
description: "gsasl_scram_secrets_from_password – API function"
---

<p>gsasl_scram_secrets_from_password – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_scram_secrets_from_password(Gsasl_hash hash, const char * password, unsigned int iteration_count, const char * salt, size_t saltlen, char * salted_password, char * client_key, char * server_key, char * stored_key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_hash hash</dt> 
<dd>a <b>Gsasl_hash</b> element, e.g., <b>GSASL_HASH_SHA256</b>.</dd> 
<dt>const char * password</dt> 
<dd>input parameter with password.</dd> 
<dt>unsigned int iteration_count</dt> 
<dd>number of PBKDF2 rounds to apply.</dd> 
<dt>const char * salt</dt> 
<dd>input character array of <i>saltlen</i> length with salt for PBKDF2.</dd> 
<dt>size_t saltlen</dt> 
<dd>length of <i>salt</i> .</dd> 
<dt>char * salted_password</dt> 
<dd>pre-allocated output array with derived salted password.</dd> 
<dt>char * client_key</dt> 
<dd>pre-allocated output array with derived client key.</dd> 
<dt>char * server_key</dt> 
<dd>pre-allocated output array with derived server key.</dd> 
<dt>char * stored_key</dt> 
<dd>pre-allocated output array with derived stored key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Helper function to generate SCRAM secrets from a password. The <br/> <i>salted_password</i> , <i>client_key</i> , <i>server_key</i> , and <i>stored_key</i> buffers must have room to hold digest for given <i>hash</i> , use <b>GSASL_HASH_MAX_SIZE</b> which is sufficient for all hashes.</p>
<p>Return value: Returns <b>GSASL_OK</b> if successful, or error code.</p> <h2>SINCE</h2>
<p>1.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gsasl@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU SASL home page: https://www.gnu.org/software/gsasl/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gsasl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gsasl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gsasl</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/gsasl/manual/</b></dd>
</dl>
