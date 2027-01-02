---
title: "shishi_keys_for_localservicerealm_in_file(3)"
name: "shishi_keys_for_localservicerealm_in_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_keys_for_localservicerealm_in_file/"
description: "shishi_keys_for_localservicerealm_in_file – API function"
---

<p>shishi_keys_for_localservicerealm_in_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_key * shishi_keys_for_localservicerealm_in_file(Shishi * handle, const char * filename, const char * service, const char * realm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>const char * filename</dt> 
<dd>file to read keys from.</dd> 
<dt>const char * service</dt> 
<dd>service to get key for.</dd> 
<dt>const char * realm</dt> 
<dd>realm of server to get key for, or NULL for default realm.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get key for specified <i>service</i> and <i>realm</i> from <i>filename</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns the key for the server &quot;SERVICE/HOSTNAME@REALM&quot; (where HOSTNAME is the current system's hostname), read from the default host keys file (see <b>shishi_hostkeys_default_file()</b>), or NULL if no key could be found or an error encountered.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
