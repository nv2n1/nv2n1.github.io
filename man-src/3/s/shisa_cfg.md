---
title: "shisa_cfg(3)"
name: "shisa_cfg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_cfg/"
description: "shisa_cfg – API function"
---

<p>shisa_cfg – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_cfg(Shisa * dbh, const char * option);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * option</dt> 
<dd>String with options to prime the Shisa library.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Configures the Shisa library from the specification <i>option</i>. This call expects a string declaration of the form &quot;db=VALUE&quot;, or &quot;db VALUE&quot;. Here VALUE is the same declaration as used by <b>shisa_cfg_db()</b>, i.e., of the form &quot;TYPE[ LOCATION[ PARAMETER]]&quot;.</p>
<p>The prefix &quot;db&quot;, mandatory in <i>option</i>, makes <b>shisa_cfg()</b> suited to a syntax with key-value pairs also in PARAMETER.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if <i>option</i> is valid.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
