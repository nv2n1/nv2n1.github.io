---
title: "shishi_as_check_crealm(3)"
name: "shishi_as_check_crealm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_as_check_crealm/"
description: "shishi_as_check_crealm – API function"
---

<p>shishi_as_check_crealm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_as_check_crealm(Shishi * handle, Shishi_asn1 asreq, Shishi_asn1 asrep);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 asreq</dt> 
<dd>Request of type AS-REQ.</dd> 
<dt>Shishi_asn1 asrep</dt> 
<dd>Reply structure of type AS-REP.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verifies that the fields <i>asreq</i>.req-body.realm and <i>asrep</i>.crealm contain identical realm names. This is one of the steps that has to be performed when processing an exchange of AS-REQ and AS-REP; see <b>shishi_kdc_process()</b> for more details.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, <b>SHISHI_REALM_MISMATCH</b> whenever the realm names differ, and an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
