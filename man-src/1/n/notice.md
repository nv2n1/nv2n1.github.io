---
title: "notice(1)"
name: "notice"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notice/"
description: "notice – a utility for writing license notices to source files."
---

<p>notice – a utility for writing license notices to source files.</p> <h2>SYNOPSIS</h2>
<pre><code>notice [OPTION...] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>The notice command is a simple way to add a boilerplate to a set of source-code files. It is a wrapper script for the <b>licensing</b> program.</p>
 <h2>EXAMPLES</h2>
<p>The notice command is most often used like so:</p>

<dl> 
 
<dd><b>$ licensing notice -c 'Yoyo, Inc. 2001' -l gpl -s c -n *.[ch]</b> <br/> <b>apply: foo.c -&gt; Boilerplate applied.</b> <br/> <b>apply: bar.c -&gt; Boilerplate applied.</b> <br/> <b>apply: qux.c -&gt; Boilerplate applied.</b> <br/> <b>apply: foo.h -&gt; Boilerplate applied.</b>  </dd>
</dl>
<dl> 
<dt>This example applies the license notice for the latest version of the GPL in the C-commenting style to all of the .c and .h files in the current directory. The copyright holder is Yoyo, Inc, in the year 2001.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Don't retain .bak backup files.</dd> 
<dt>-c <i>NAME-AND-YEAR</i></dt> 
<dd>Specify the copyright holder and years. The syntax for copyright years allows for years separated by a comma, and also ranges of years separated by a hyphen. In most shells, the argument for this option must be enclosed in single quotes.</dd> 
<dt>-l <i>LICENSE</i></dt> 
<dd>Specify the license notice to apply to the source-code files. The supported licenses are: gpl, gplv3+, gplv3, gplv2+, gplv2, gplv1+, gplv1, lgpl, lgplv3+, lgplv3, lgplv2+, lgplv2, lgplv1+, lgplv1, agpl, agplv3+, agplv3, fdl, fdlv13+, fdlv13, fdlv12+, fdlv12, fdlv11+, fdlv11, all-permissive, bsd, bsd3clause, bsd2clause, apache, apachev2, mit, isc, mpl, mplv2, mplv1.1 and openbsd.</dd> 
<dt>-s <i>COMMENTING-STYLE</i></dt> 
<dd>Specify the commenting style. The supported commenting styles are: c, c++, shell, scheme, texinfo, latex, m4, haskell, groff, gettext, fortran, and pascal.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give a list the available options.  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://sv.nongnu.org/bugs/?group=licenseutils&gt;.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>notice</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>licensing</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info licenseutils notice</b></dd>
</dl>
<p>will give you access to the complete documentation for the notice command.</p>
