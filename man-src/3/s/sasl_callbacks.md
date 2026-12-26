---
title: "sasl_callbacks(3)"
name: "sasl_callbacks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_callbacks/"
description: "sasl_callbacks – Cyrus SASL documentation"
---

<p>sasl_callbacks – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>sasl_callbacks</b> are used when the application needs some information from the application. Common reasons are getting for getting usernames and passwords. A client MUST specify what callbacks they support in the <a href="/docs/linux/man/3-sasl_client_init/">sasl_client_init</a>(3) &lt;#std-saslman-sasl_client_init-3&gt;/sasl_server_init(3) &lt;#std-saslman-sasl_server_init-3&gt; or <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;/sasl_server_new(3) &lt;#std-saslman-sasl_server_new-3&gt; calls. If an authentication mechanism needs a callback that the application does not state it supports it cannot be used.</p>
<p>If a callback has an id parameter that should be checked to make sure you are giving the appropriate value.</p>
<p>If an application is using the client side of the library functions to handle the callbacks are not necessary. Instead the application may deal with callbacks via SASL_INTERACT’s. See <a href="/docs/linux/man/3-sasl_client_start/">sasl_client_start</a>(3) &lt;#std-saslman-sasl_client_start-3&gt;/sasl_client_step(3) &lt;#std-saslman-sasl_client_step-3&gt; for more information.</p> <h3>Common Callbacks</h3> <dl> 
<dt><b>sasl_getopt_t</b></dt> 
<dd>Get an option value</dd> 
<dt><b>sasl_log_t</b></dt> 
<dd>Log message handler</dd> 
<dt><b>sasl_getpath_t</b></dt> 
<dd>Get path to search for plugins (e.g. SASL mechanisms)</dd> 
<dt><b>sasl_verifyfile_t</b></dt> 
<dd>Verify files for use by SASL</dd> 
<dt><b><a href="/docs/linux/man/3-sasl_canon_user_t/">sasl_canon_user_t</a>(3) &lt;#std-saslman-sasl_canon_user_t-3&gt;</b></dt> 
<dd>Username canonicalization function</dd>
</dl><h3>Client-only Callbacks</h3> <dl> 
<dt><b>sasl_getsimple_t</b></dt> 
<dd>Get user/language list</dd> 
<dt><b>sasl_getsecret_t</b></dt> 
<dd>Get authentication secret</dd> 
<dt><b><a href="/docs/linux/man/3-sasl_chalprompt_t/">sasl_chalprompt_t</a>(3) &lt;#std-saslman-sasl_chalprompt_t-3&gt;</b></dt> 
<dd>Display challenge and prompt for response</dd> 
<dt><b>sasl_getrealm_t</b></dt> 
<dd>Get the realm for authentication</dd>
</dl><h3>Server-only Callbacks</h3> <dl> 
<dt><b><a href="/docs/linux/man/3-sasl_authorize_t/">sasl_authorize_t</a>(3) &lt;#std-saslman-sasl_authorize_t-3&gt;</b></dt> 
<dd>Authorize policy callback</dd> 
<dt><b>sasl_server_userdb_checkpass_t</b></dt> 
<dd>verify plaintext password</dd> 
<dt><b>sasl_server_userdb_setpass_t</b></dt> 
<dd>set plaintext password</dd> 
<dt><b>sasl_getconfpath_t</b></dt> 
<dd>Get path to search for SASL configuration file (server side only). New in SASL 2.1.22.</dd>
</dl><h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; typically indicates success.</p> <h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_authorize_t/">sasl_authorize_t</a>(3) &lt;#std-saslman-sasl_authorize_t-3&gt;, <a href="/docs/linux/man/3-sasl_log_t/">sasl_log_t</a>(3) &lt;#std-saslman-sasl_log_t-3&gt;, <a href="/docs/linux/man/3-sasl_getpath_t/">sasl_getpath_t</a>(3) &lt;#std-saslman-sasl_getpath_t-3&gt;, <a href="/docs/linux/man/3-sasl_getconfpath_t/">sasl_getconfpath_t</a>(3) &lt;#std-saslman-sasl_getconfpath_t-3&gt;, <a href="/docs/linux/man/3-sasl_verifyfile_t/">sasl_verifyfile_t</a>(3) &lt;#std-saslman-sasl_verifyfile_t-3&gt;, <a href="/docs/linux/man/3-sasl_canon_user_t/">sasl_canon_user_t</a>(3) &lt;#std-saslman-sasl_canon_user_t-3&gt;, <a href="/docs/linux/man/3-sasl_getsimple_t/">sasl_getsimple_t</a>(3) &lt;#std-saslman-sasl_getsimple_t-3&gt;, <a href="/docs/linux/man/3-sasl_getsecret_t/">sasl_getsecret_t</a>(3) &lt;#std-saslman-sasl_getsecret_t-3&gt;, <a href="/docs/linux/man/3-sasl_chalprompt_t/">sasl_chalprompt_t</a>(3) &lt;#std-saslman-sasl_chalprompt_t-3&gt;, <a href="/docs/linux/man/3-sasl_getrealm_t/">sasl_getrealm_t</a>(3) &lt;#std-saslman-sasl_getrealm_t-3&gt;, <a href="/docs/linux/man/3-sasl_server_userdb_checkpass_t/">sasl_server_userdb_checkpass_t</a>(3) &lt;#std-saslman-sasl_server_userdb_checkpass_t-3&gt;, <a href="/docs/linux/man/3-sasl_server_userdb_setpass_t/">sasl_server_userdb_setpass_t</a>(3) &lt;#std-saslman-sasl_server_userdb_setpass_t-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
