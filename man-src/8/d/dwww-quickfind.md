---
title: "dwww-quickfind(8)"
name: "dwww-quickfind"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-quickfind/"
description: "dwww-quickfind – find quickly which package a program belongs to."
---

<p>dwww-quickfind – find quickly which package a program belongs to.</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-quickfind --build [dbfile]
dwww-quickfind argument [dbfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-quickfind</b> is part of the dwww package, which provides access to on-line documentation on a Debian system via WWW.</p>
<p><b>dwww-quickfind</b> searches for a package or program named in <i>argument</i> using the database file <i>dbfile</i>. The output consists of names of packages installed in the system, which contain given program, or which name is same as given in <i>argument</i> Each package name is printed in a separate line. Each package name can be optionally followed by a colon and a space-separated list of names of related packages (i.e. built from the same source package).</p>
<p>If used with <b>--build</b>, <b>dwww-quickfind</b> builds programs database and stores it in the <i>dbfile</i>, basing on data passed on standard input. This is used internally by <b>dwww-refresh-cache</b>(8).</p> <h2>EXAMPLES</h2>
<p>1. `id' is a part of `coreutils' package</p>
<pre>  $ /usr/sbin/dwww-quickfind id
  coreutils</pre>
<p>2. `apt-get' can be found in `apt' package, and there are a few other packages built from the same source:</p>
<pre>  $ /usr/sbin/dwww-quickfind apt-get
  apt: apt-transport-https apt-utils libapt-pkg6.0</pre> <h2>FILES</h2>
<dl> 
<dt><i>/var/cache/dwww/quickfind.dat</i></dt> 
<dd>Default file used as the database file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-find</b>(8), <b>dwww-refresh-cache</b>(8).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>
