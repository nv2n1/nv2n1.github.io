---
title: "gnutls_priority_init2(3)"
name: "gnutls_priority_init2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_init2/"
description: "gnutls_priority_init2 – API function"
---

<p>gnutls_priority_init2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_init2(gnutls_priority_t * priority_cache, const char * priorities, const char ** err_pos, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_priority_t * priority_cache</dt> 
<dd>is a <b>gnutls_priority_t</b> type.</dd> 
<dt>const char * priorities</dt> 
<dd>is a string describing priorities (may be <b>NULL</b>)</dd> 
<dt>const char ** err_pos</dt> 
<dd>In case of an error this will have the position in the string the error occurred</dd> 
<dt>unsigned flags</dt> 
<dd>zero or <b>GNUTLS_PRIORITY_INIT_DEF_APPEND</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets priorities for the ciphers, key exchange methods, and macs. The <i>priority_cache</i> should be deinitialized using <b>gnutls_priority_deinit()</b>.</p>
<p>The <b>priorities</b> option allows you to specify a colon separated list of the cipher priorities to enable. Some keywords are defined to provide quick access to common preferences.</p>
<p>When <i>flags</i> is set to <b>GNUTLS_PRIORITY_INIT_DEF_APPEND</b> then the <i>priorities</i> specified will be appended to the default options.</p>
<p>Unless there is a special need, use the &quot;NORMAL&quot; keyword to apply a reasonable security level, or &quot;NORMAL:%COMPAT&quot; for compatibility.</p>
<p>&quot;PERFORMANCE&quot; means all the &quot;secure&quot; ciphersuites are enabled, limited to 128 bit ciphers and sorted by terms of speed performance.</p>
<p>&quot;LEGACY&quot; the NORMAL settings for GnuTLS 3.2.x or earlier. There is no verification profile set, and the allowed DH primes are considered weak today.</p>
<p>&quot;NORMAL&quot; means all &quot;secure&quot; ciphersuites. The 256-bit ciphers are included as a fallback only. The ciphers are sorted by security margin.</p>
<p>&quot;PFS&quot; means all &quot;secure&quot; ciphersuites that support perfect forward secrecy. The 256-bit ciphers are included as a fallback only. The ciphers are sorted by security margin.</p>
<p>&quot;SECURE128&quot; means all &quot;secure&quot; ciphersuites of security level 128-bit or more.</p>
<p>&quot;SECURE192&quot; means all &quot;secure&quot; ciphersuites of security level 192-bit or more.</p>
<p>&quot;SUITEB128&quot; means all the NSA SuiteB ciphersuites with security level of 128.</p>
<p>&quot;SUITEB192&quot; means all the NSA SuiteB ciphersuites with security level of 192.</p>
<p>&quot;NONE&quot; means nothing is enabled. This disables everything, including protocols.</p>
<p>&quot;@KEYWORD1,KEYWORD2,...&quot; The system administrator imposed settings. The provided keyword(s) will be expanded from a configuration-time provided file - default is: /etc/gnutls/config. Any attributes that follow it, will be appended to the expanded string. If multiple keywords are provided, separated by commas, then the first keyword that exists in the configuration file will be used. At least one of the keywords must exist, or this function will return an error. Typical usage would be to specify an application specified keyword first, followed by &quot;SYSTEM&quot; as a default fallback. e.g., &quot; <i>LIBVIRT</i> ,SYSTEM:!-VERS-SSL3.0&quot; will first try to find a config file entry matching &quot;LIBVIRT&quot;, but if that does not exist will use the entry for &quot;SYSTEM&quot;. If &quot;SYSTEM&quot; does not exist either, an error will be returned. In all cases, the SSL3.0 protocol will be disabled. The system priority file entries should be formatted as &quot;KEYWORD=VALUE&quot;, e.g., &quot;SYSTEM=NORMAL:+ARCFOUR-128&quot;.</p>
<p>Special keywords are &quot;!&quot;, &quot;-&quot; and &quot;+&quot;. &quot;!&quot; or &quot;-&quot; appended with an algorithm will remove this algorithm. &quot;+&quot; appended with an algorithm will add this algorithm.</p>
<p>Check the GnuTLS manual section &quot;Priority strings&quot; for detailed information.</p> <h2>EXAMPLES</h2>
<p>&quot;NONE:+VERS-TLS-ALL:+MAC-ALL:+RSA:+AES-128-CBC:+SIGN-ALL:+COMP-NULL&quot;</p>
<p>&quot;NORMAL:+ARCFOUR-128&quot; means normal ciphers plus ARCFOUR-128.</p>
<p>&quot;SECURE128:-VERS-SSL3.0&quot; means that only secure ciphers are and enabled, SSL3.0 is disabled.</p>
<p>&quot;NONE:+VERS-TLS-ALL:+AES-128-CBC:+RSA:+SHA1:+COMP-NULL:+SIGN-RSA-SHA1&quot;,</p>
<p>&quot;NONE:+VERS-TLS-ALL:+AES-128-CBC:+ECDHE-RSA:+SHA1:+COMP-NULL:+SIGN-RSA-SHA1:+CURVE-SECP256R1&quot;,</p>
<p>&quot;SECURE256:+SECURE128&quot;,</p>
<p>Note that &quot;NORMAL:%COMPAT&quot; is the most compatible mode.</p>
<p>A <b>NULL</b> <i>priorities</i> string indicates the default priorities to be used (this is available since GnuTLS 3.3.0).</p> <h2>RETURNS</h2>
<p>On syntax error <b>GNUTLS_E_INVALID_REQUEST</b> is returned, <b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
