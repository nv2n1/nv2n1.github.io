---
title: "gss_userok(3)"
name: "gss_userok"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_userok/"
description: "gss_userok – API function"
---

<p>gss_userok – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
int gss_userok(const gss_name_t name, const char * username);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gss_name_t name</dt> 
<dd>(gss_name_t, read) Name to be compared.</dd> 
<dt>const char * username</dt> 
<dd>Zero terminated string with username.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Compare the username against the output from <b>gss_export_name()</b> invoked on <i>name</i>, after removing the leading OID. This answers the question whether the particular mechanism would authenticate them as the same principal</p> <h2>WARNING</h2>
<p>This function is a GNU GSS specific extension, and is not part of the official GSS API.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if the names match, non-0 otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
