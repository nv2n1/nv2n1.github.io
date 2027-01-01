---
title: "gsasl_simple_getpass(3)"
name: "gsasl_simple_getpass"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_simple_getpass/"
description: "gsasl_simple_getpass – API function"
---

<p>gsasl_simple_getpass – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_simple_getpass(const char * filename, const char * username, char ** key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * filename</dt> 
<dd>filename of file containing passwords.</dd> 
<dt>const char * username</dt> 
<dd>username string.</dd> 
<dt>char ** key</dt> 
<dd>newly allocated output character array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve password for user from specified file. The buffer <i>key</i> contain the password if this function is successful. The caller is responsible for deallocating it.</p>
<p>The file should be on the UoW &quot;MD5 Based Authentication&quot; format, which means it is in text format with comments denoted by # first on the line, with user entries looking as &quot;usernameTABpassword&quot;. This function removes CR and LF at the end of lines before processing. TAB, CR, and LF denote ASCII values 9, 13, and 10, respectively.</p>
<p>Return value: Return <b>GSASL_OK</b> if output buffer contains the password, <b>GSASL_AUTHENTICATION_ERROR</b> if the user could not be found, or other error code.</p> <h2>REPORTING BUGS</h2>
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
