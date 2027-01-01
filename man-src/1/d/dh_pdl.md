---
title: "dh_pdl(1)"
name: "dh_pdl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_pdl/"
description: "dh_pdl – calculates pdl dependencies"
---

<p>dh_pdl – calculates pdl dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dh_pdl [debhelper options] [-d] [library dirs ...]</code></pre><h2>DESCRIPTION</h2>
<p>dh_pdl is a debhelper program that is responsible for generating the ${pdl:Depends} substitutions and adding them to substvars files.</p>
<p>The program will look at perl scripts and modules in your package, and will use this information to generate a dependency on pdl or pdlapi. The dependency will be substituted into your package's control file wherever you place the token &quot;${pdl:Depends}&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>By default, scripts and architecture independent modules don't depend on any specific version of pdl. The -V option causes the current version of the pdl package to be specified.</dd> 
<dt><i>library dirs</i></dt> 
<dd>If your package installs perl modules in non-standard directories, you can make dh_perl check those directories by passing their names on the command line. It will only check the vendorlib and vendorarch directories by default.</dd>
</dl> <h2>CONFORMS TO</h2>
<p>Debian policy, version 3.8.3</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Henning Glawe &lt;glaweh@debian.org&gt;</p>
<p>Based on dh_perl by Brendan O'Dea &lt;bod@debian.org&gt;</p>
