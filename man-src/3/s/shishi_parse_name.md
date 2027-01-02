---
title: "shishi_parse_name(3)"
name: "shishi_parse_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_parse_name/"
description: "shishi_parse_name – API function"
---

<p>shishi_parse_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_parse_name(Shishi * handle, const char * name, char ** principal, char ** realm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>const char * name</dt> 
<dd>input principal name string, e.g. imap/mail.gnu.org\fIGNU<b>.ORG.</b></dd> 
<dt>char ** principal</dt> 
<dd>newly allocated output string with principal name.</dd> 
<dt>char ** realm</dt> 
<dd>newly allocated output string with realm name.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Split principal name (e.g., &quot;simon\fIJOSEFSSON<b>.ORG&quot;) into two</b> <b>newly allocated strings, the </b><i>principal</i><b> (&quot;simon&quot;), and the </b><i>realm</i><b></b> <b>(&quot;JOSEFSSON.ORG&quot;). If there is no realm part in </b><i>name</i><b>, </b><i>realm</i><b> is set</b> <b>to NULL.</b></p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_INVALID_PRINCIPAL_NAME if <i>name</i> is NULL or ends with the escape character &quot; successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
