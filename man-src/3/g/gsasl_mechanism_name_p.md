---
title: "gsasl_mechanism_name_p(3)"
name: "gsasl_mechanism_name_p"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_mechanism_name_p/"
description: "gsasl_mechanism_name_p – API function"
---

<p>gsasl_mechanism_name_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_mechanism_name_p(const char * mech);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * mech</dt> 
<dd>input variable with mechanism name string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check if the mechanism name string <i>mech</i> follows syntactical rules. It does not check that the name is registered with IANA. It does not check that the mechanism name is actually implemented and supported.</p>
<p>SASL mechanisms are named by strings, from 1 to 20 characters in length, consisting of upper-case letters, digits, hyphens, and/or underscores.</p> <h2>RETURNS</h2>
<p>non-zero when mechanism name string <i>mech</i> conforms to rules, zero when it does not meet the requirements.</p> <h2>SINCE</h2>
<p>2.0.0</p> <h2>REPORTING BUGS</h2>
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
