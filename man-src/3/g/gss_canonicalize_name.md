---

title: "gss_canonicalize_name(3)"
name: "gss_canonicalize_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_canonicalize_name/"
description: "gss_canonicalize_name – API function"
---

<p>gss_canonicalize_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_canonicalize_name(OM_uint32 * minor_status, const gss_name_t input_name, const gss_OID mech_type, gss_name_t * output_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t input_name</dt> 
<dd>(gss_name_t, read) The name for which a canonical form <br/> is desired.</dd> 
<dt>const gss_OID mech_type</dt> 
<dd>(Object ID, read) The authentication mechanism for <br/> which the canonical form of the name is desired. The desired <br/> mechanism must be specified explicitly; no default is provided.</dd> 
<dt>gss_name_t * output_name</dt> 
<dd>(gss_name_t, modify) The resultant canonical name. <br/> Storage associated with this name must be freed by the <br/> application after use with a call to <b>gss_release_name()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Generate a canonical mechanism name (MN) from an arbitrary internal name. The mechanism name is the name that would be returned to a context acceptor on successful authentication of a context where the initiator used the input_name in a successful call to gss_acquire_cred, specifying an OID set containing <i>mech_type</i> as its only member, followed by a call to <b>gss_init_sec_context()</b>, specifying <i>mech_type</i> as the authentication mechanism.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
