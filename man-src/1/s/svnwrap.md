---
title: "svnwrap(1)"
name: "svnwrap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svnwrap/"
description: "svnwrap – Umask wrapper for subversion client commands"
---

<p>svnwrap – Umask wrapper for subversion client commands</p> <h2>SYNOPSIS</h2>
<pre><code>svnwrap {program} [args...]</code></pre><h2>DESCRIPTION</h2>
<p><b>svnwrap</b> is a simple shell script to work around permission problems when sharing Subversion repositories between multiple local users. <b>svnwrap</b> can be used either by specifying a particular <b>subversion</b> client command on the command line, or by invoking it by the same name as the desired client command, via a symlink.</p>
<p><b>svnwrap</b> sets the <i>umask</i> to 002, then launches the appropriate <b>subversion</b> client command. For complicated reasons, this is needed when using the clients with <i>BDB</i>-format repositories, but not for <i>FSFS</i>-format ones.</p> <h2>EXAMPLES</h2>
<p>To create a new BDB-format shared repository (note that FSFS-format shared repositories should also be created this way):</p>
<p>svnwrap svnadmin create --fs-type=bdb <i>/path/to/repo</i> <br/> chgrp -R <i>shared_group /path/to/repo</i></p>
<p>The following line in <i>/etc/inetd.conf</i> can be used to serve <i>svn://</i> URLs:</p>
<p>svn stream tcp nowait <i>my_svn_user</i> /usr/bin/svnwrap svnserve svnserve -i -r <i>/srv/svn</i></p>
<p>The following commands enable use of <b>svnwrap</b> for local <i>file:///</i> and remote <i>svn+ssh://</i> URLs:</p>
<p>ln -s /usr/bin/svnwrap /usr/local/bin/svn <br/> ln -s /usr/bin/svnwrap /usr/local/bin/svnserve</p>
<p><b>svn</b> is used for local <i>file:///</i> URLs, and <b>svnserve</b> is invoked by remote users of <i>svn+ssh://</i> URLs.</p> <h2>BUGS</h2>
<p>If you symlink the <b>svn</b> binary to <b>svnwrap</b>, as shown in one of the examples, <i>all local users' working copies will also use the new</i> <i>umask</i>. Be sure to warn your users about this, as security-related surprises are rarely pleasant.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-svnserve/">svnserve</a></b>(8), <b><a href="/docs/linux/man/1-svn/">svn</a></b>(1), <b><a href="/docs/linux/man/1-svnlook/">svnlook</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>svnwrap</b> and this manual were written by Peter Samuelson for the Debian Project (but may be used by others).</p>
