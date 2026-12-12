---

title: "cups-config(1)"
name: "cups-config"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cups-config/"
description: "cups-config – get cups api, compiler, directory, and link information."
---

<p> cups-config &#8211; get cups api, compiler, directory, and link information.</p>
<h2>SYNOPSIS</h2>
<p> <code>cups-config</code> --api-version<br/>
 <code>cups-config</code> --build<br/>
 <code>cups-config</code> --cflags<br/>
 <code>cups-config</code> --datadir<br/>
 <code>cups-config</code> --help<br/>
 <code>cups-config</code> --ldflags<br/>
 <code>cups-config</code> [ <i>--image</i> ] [ <i>--static</i> ] --libs<br/>
 <code>cups-config</code> --serverbin<br/>
 <code>cups-config</code> --serverroot<br/>
 <code>cups-config</code> --version </p>
<h2>DESCRIPTION</h2>
<p> <code>cups-config</code> is the CUPS program configuration utility. It should be used by application developers to determine the necessary command-line options for the compiler and linker, as well as determining installation directories for filters, configuration files, and drivers.</p>
<h2>OPTIONS</h2>
<dl>
<dt>--api-version</dt>
<dd>
 Displays the current API version (major.minor).</dd>
<dt>--build</dt>
<dd>
 Displays a system-specific build number.</dd>
<dt>--cflags</dt>
<dd>
 Displays the necessary compiler options.</dd>
<dt>--datadir</dt>
<dd>
 Displays the default CUPS data directory.</dd>
<dt>--help</dt>
<dd>
 Displays the program usage message.</dd>
<dt>--image</dt>
<dd>
 When used with <i>--libs</i>, adds the CUPS imaging library to the list of displayed libraries.</dd>
<dt>--ldflags</dt>
<dd>
 Displays the necessary linker options.</dd>
<dt>--libs</dt>
<dd>
 Displays the necessary librarys to link to.</dd>
<dt>--serverbin</dt>
<dd>
 Displays the default CUPS binary directory, where filters and backends are stored.</dd>
<dt>--serverroot</dt>
<dd>
 Displays the default CUPS configuration file directory.</dd>
<dt>--static</dt>
<dd>
 When used with <i>--libs</i>, shows the static libraries instead of the default (shared) libraries.</dd>
<dt>--version</dt>
<dd>
 Displays the full version number of the CUPS installation (major.minor.patch).</dd></dl>
<h2>SEE ALSO</h2>
<p> <a rel="nofollow" href="http://localhost:631/help">http://localhost:631/help</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright 2007-2013 by Apple Inc. </p>
