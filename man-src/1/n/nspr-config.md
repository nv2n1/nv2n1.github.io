---

title: "nspr-config(1)"
name: "nspr-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nspr-config/"
description: "nspr-config – Return meta information about nspr libraries"
---

<p> nspr-config &#8211; Return meta information about nspr libraries </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>nspr-config</code> [<code>--prefix</code>] [<code>--exec-prefix</code>] [<code>--includedir</code>] [<code>--libs</code>] [<code>--cflags</code>] [<code>--libdir</code>] [<code>--version</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>nspr-config</code></p>
<dd>is a shell script which can be used to obtain gcc options for building client pacakges of nspr.</dd>
<h2>OPTIONS</h2>
<p> <code>--prefix</code></p>
<dl>
<dd> Returns the top level system directory under which the nspr libraries are installed.</dd></dl>
<p> <code>--exec-prefix</code></p>
<dl>
<dd> Returns the top level system directory under which any nspr binaries would be installed.</dd></dl>
<p> <code>--includedir</code> <i>count</i></p>
<dl>
<dd> Returns the path to the directory were the nspr headers are installed.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Returns the upstream version of nspr in the form major_version-minor_version-patch_version.</dd></dl>
<p> <code>--libs</code></p>
<dl>
<dd> Returns the compiler linking flags.</dd></dl>
<p> <code>--cflags</code></p>
<dl>
<dd> Returns the compiler include flags.</dd></dl>
<p> <code>--libdir</code></p>
<dl>
<dd> Returns the path to the directory were the nspr libraries are installed.</dd></dl>
<h2>EXAMPLES</h2>
<p> The following example will query for both include path and linkage flags: </p>
<dl>
<dd>
<pre>
        /usr/bin/nspr-config --cflags --libs
</pre>
</dd></dl>
<h2>FILES</h2>
<p> /usr/bin/nspr-config</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1)</p>
<h2>AUTHORS</h2>
<p> The NSPR liraries were written and maintained by developers with Netscape, Red Hat, Sun, Oracle, Mozilla, and Google. </p>
<p> Authors: Elio Maldonado &lt;emaldona [at] redhat.com&gt;.</p>
<h2>LICENSE</h2>
<p> Licensed under the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at <a rel="nofollow" href="http://mozilla.org/MPL/2.0/.">http://mozilla.org/MPL/2.0/.</a> </p>
