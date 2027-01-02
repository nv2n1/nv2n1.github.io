---
title: "buildd-watcher(1)"
name: "buildd-watcher"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildd-watcher/"
description: "buildd-watcher – watch buildd activity"
---

<p>buildd-watcher – watch buildd activity</p> <h2>SYNOPSIS</h2>
<pre><code>buildd-watcher</code></pre><h2>VERSION</h2>
<p>This man page documents the packaged version of buildd-watcher. This version is maintained by the <b>buildd-tools</b> project developers on Alioth (https://alioth.debian.org/projects/buildd-tools/).</p>
<p>There is also a version maintained by Ryan Murray which is adapted to build daemon needs, with similar functionality. This version should be equally capable of working in a buildd setup, but has a number of enhancements aimed at making it suitable for use by end-users.</p> <h2>DESCRIPTION</h2>
<p><b>buildd-watcher</b> monitors the activity of the buildd daemon and restarts it if required. It additionally cleans up old files, and rotates and archives log files.</p> <h2>FILES</h2>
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
<p><b>buildd</b>(1).</p>
