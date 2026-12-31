---

title: "gss_inquire_saslname_for_mech(3)"
name: "gss_inquire_saslname_for_mech"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_saslname_for_mech/"
description: "gss_inquire_saslname_for_mech – API function"
---

<p>gss_inquire_saslname_for_mech – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_saslname_for_mech(OM_uint32 * minor_status, const gss_OID desired_mech, gss_buffer_t sasl_mech_name, gss_buffer_t mech_name, gss_buffer_t mech_description);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_OID desired_mech</dt> 
<dd>(OID, read) Identifies the GSS-API mechanism to query.</dd> 
<dt>gss_buffer_t sasl_mech_name</dt> 
<dd>(buffer, character-string, modify, optional) <br/> Buffer to receive SASL mechanism name. The application must free <br/> storage associated with this name after use with a call to <br/> <b>gss_release_buffer()</b>.</dd> 
<dt>gss_buffer_t mech_name</dt> 
<dd>(buffer, character-string, modify, optional) Buffer to <br/> receive human readable mechanism name. The application must free <br/> storage associated with this name after use with a call to <br/> <b>gss_release_buffer()</b>.</dd> 
<dt>gss_buffer_t mech_description</dt> 
<dd>(buffer, character-string, modify, optional) <br/> Buffer to receive description of mechanism. The application must <br/> free storage associated with this name after use with a call to <br/> <b>gss_release_buffer()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Output the SASL mechanism name of a GSS-API mechanism. It also returns a name and description of the mechanism in a user friendly form.</p> <h2>RETURNS</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_MECH`: The <i>desired_mech</i> OID is unsupported.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
