---
title: "shishi_tkts_get_tgt(3)"
name: "shishi_tkts_get_tgt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_get_tgt/"
description: "shishi_tkts_get_tgt – API function"
---

<p>shishi_tkts_get_tgt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_tkt * shishi_tkts_get_tgt(Shishi_tkts * tkts, Shishi_tkts_hint * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkts * tkts</dt> 
<dd>ticket set handle as allocated by <b>shishi_tkts()</b>.</dd> 
<dt>Shishi_tkts_hint * hint</dt> 
<dd>structure with characteristics of ticket to begot.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get a ticket granting ticket (TGT) suitable for acquiring ticket matching the hint. I.e., get a TGT for the server realm in the hint structure (hint-&gt;serverrealm), or the default realm if the serverrealm field is NULL. Can result in AS exchange.</p>
<p>Currently this function do not implement cross realm logic.</p>
<p>This function is used by <b>shishi_tkts_get()</b>, which is probably what you really want to use unless you have special needs.</p> <h2>RETURN VALUE</h2>
<p>Returns a ticket granting ticket if successful, or NULL if this function is unable to acquire on.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
