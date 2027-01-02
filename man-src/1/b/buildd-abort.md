---
title: "buildd-abort(1)"
name: "buildd-abort"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildd-abort/"
description: "sbuild-abort – abort the current sbuild build"
---

<p>sbuild-abort – abort the current sbuild build</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-abort [-h|--help | -V|--version]
buildd-abort [-h|--help | -V|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-abort</b> kills the currently running <i>dpkg-buildpackage</i> process. It will not kill if more than one process is found.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To abort the current build:</p>
<p>% <b>sbuild-abort</b><b>↵</b> <br/>
</p> <h2>AUTHORS</h2>
<pre>Roman Hodek.
Ryan Murray.
Roger Leigh.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 1998 Roman Hodek &lt;Roman.Hodek@informatik.uni-erlangen.de&gt;.
Copyright © 2003 Ryan Murray &lt;rmurray@debian.org&gt;.
Copyright © 2006–2008 Roger Leigh &lt;rleigh@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1).</p>
