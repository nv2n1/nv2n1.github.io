---
title: "buildd(1)"
name: "buildd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildd/"
description: "buildd – package autobuilder daemon"
---

<p>buildd – package autobuilder daemon</p> <h2>SYNOPSIS</h2>
<pre><code>buildd</code></pre><h2>VERSION</h2>
<p>This man page documents the packaged version of buildd. This version is maintained by the <b>buildd-tools</b> project developers on Alioth (https://alioth.debian.org/projects/buildd-tools/).</p> <h2>DESCRIPTION</h2>
<p><b>buildd</b> is a daemon used to automatically build Debian packages from source. wanna-build is used to find and claim packages for building, while sbuild is used to build the packages. The helper programs buildd-mail, buildd-uploader and buildd-watcher are used to perform various housekeeping tasks to keep the system running.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/buildd/buildd.conf</i></dt> 
<dd>Configuration, maintained by the system administrator. This may be used to override the defaults.</dd> 
<dt><i>~/.builddrc</i></dt> 
<dd>User-specific configuration.</dd>
</dl> <h2>AUTHORS</h2>
<p>Roman Hodek &lt;Roman.Hodek@informatik.uni-erlangen.de&gt;.</p>
<p><b>sbuild</b> is based on debbuild, written by James Troup &lt;james@nocrew.org&gt; and has been modified by</p>
<pre>Ben Collins &lt;bcollins@debian.org&gt;,
Ryan Murray &lt;rmurray@debian.org&gt;,
Francesco Paolo Lovergine &lt;frankie@debian.org&gt;,
Michael Banck &lt;mbanck@debian.org&gt;, and
Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 1998-2000 Roman Hodek &lt;roman@hodek.net&gt;
Copyright © 1998-1999 James Troup &lt;troup@debian.org&gt;
Copyright © 2003-2006 Ryan Murray &lt;rmurray@debian.org&gt;
Copyright © 2001-2003 Rick Younie &lt;younie@debian.org&gt;
Copyright © 2003-2004 Francesco Paolo Lovergine &lt;frankie@debian.org&gt;
Copyright © 2005      Michael Banck &lt;mbanck@debian.org&gt;
Copyright © 2005-2008 Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>SEE ALSO</h2>
<p><b>buildd.conf</b>(5), <b>buildd-mail</b>(1), <b>buildd-uploader</b>(1), <b>buildd-watcher</b>(1), <b>buildd-mail</b>(1), <b>wanna-build</b>(1), <b>sbuild</b>(1).</p>
