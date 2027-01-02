---
title: "shishi_realm_default_guess(3)"
name: "shishi_realm_default_guess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_realm_default_guess/"
description: "shishi_realm_default_guess – API function"
---

<p>shishi_realm_default_guess – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_realm_default_guess();</code></pre><h2>DESCRIPTION</h2>
<p>Guesses a realm based on <b>getdomainname()</b>, which really responds with a NIS/YP domain, but if set properly, it might be a good first guess. If this NIS query fails, call <b>gethostname()</b>, and on its failure, fall back to returning the artificial string &quot;could-not-guess-default-realm&quot;.</p>
<p>Note that the hostname is not trimmed off of the string returned by <b>gethostname()</b>, thus pretending the local host name is a valid realm name. The resulting corner case could merit a check that the suggested realm is distinct from the fully qualifies host, and if not, simply strip the host name from the returned string before it is used in an application. One reason for sticking with the present behaviour, is that some systems respond with a non-qualified host name as reply from <b>gethostname()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns a guessed realm for the running host, containing a string that has to be deallocated with <b>free()</b> by the caller.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
