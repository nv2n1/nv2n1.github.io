---
title: "shishi_tkts_default_ccache_guess(3)"
name: "shishi_tkts_default_ccache_guess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_default_ccache_guess/"
description: "shishi_tkts_default_ccache_guess – API function"
---

<p>shishi_tkts_default_ccache_guess – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_tkts_default_ccache_guess(Shishi * handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Guesses the default ccache ticket filename; it is the contents of the environment variable KRB5CCNAME or /tmp/krb5cc_UID where UID is the user's identity in decimal, as returned by <b>getuid()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns default ccache filename as a string that has to be deallocated with <b>free()</b> by the caller.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
