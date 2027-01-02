---
title: "shishi_init_with_paths(3)"
name: "shishi_init_with_paths"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_init_with_paths/"
description: "shishi_init_with_paths – API function"
---

<p>shishi_init_with_paths – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_init_with_paths(Shishi ** handle, const char * tktsfile, const char * systemcfgfile, const char * usercfgfile);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi ** handle</dt> 
<dd>Pointer to a Shishi handle created by this call.</dd> 
<dt>const char * tktsfile</dt> 
<dd>Filename of ticket file, or <b>NULL</b>.</dd> 
<dt>const char * systemcfgfile</dt> 
<dd>Filename of system configuration, or <b>NULL</b>.</dd> 
<dt>const char * usercfgfile</dt> 
<dd>Filename of user configuration, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a Shishi library handle, using <b>shishi()</b>, and reads the system configuration file, user configuration file, and user tickets at the specified locations. If any of <i>usercfgfile</i> or <i>systemcfgfile</i> is <b>NULL</b>, the file is read from its default location, which for the system configuration is decided at compile time, and is $sysconfdir/shishi.conf, and for the user configuration it is $HOME/.shishi/config. If the ticket file name is <b>NULL</b>, a ticket file is not read at all.</p>
<p>The handle is allocated regardless of return value. The single exception being <b>SHISHI_HANDLE_ERROR</b>, which indicates a problem in allocating the handle. Other error conditions could arise while reading files.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
