---
title: "buildd-update-chroots(1)"
name: "buildd-update-chroots"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildd-update-chroots/"
description: "sbuild-update – update, upgrade, and clean an sbuild chroot with apt-get"
---

<p>sbuild-update – update, upgrade, and clean an sbuild chroot with apt-get</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-update [-h|--help] [-V|--version] [--arch=architecture] [-u|--update] [-g|--upgrade] [-d|--dist-upgrade] [-c|--clean] [-a|--autoclean] [-r|--autoremove] [--chroot-mode=schroot|sudo] CHROOT1 [CHROOT2 [CHROOTn...]]
(DEPRECATED) sbuild-upgrade [-h|--help] [-V|--version] CHROOT1 [CHROOT2 [CHROOTn...]]
(DEPRECATED) sbuild-distupgrade [-h|--help] [-V|--version] CHROOT1 [CHROOT2 [CHROOTn...]]
(DEPRECATED) sbuild-clean [-h|--help] [-V|--version] [-c|--clean] [-a|--autoclean] [-r|--autoremove] CHROOT1 [CHROOT2 [CHROOTn...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-update</b> runs <b>apt-get</b> inside the specified chroot performing <b>update</b>, <b>upgrade</b>, <b>dist-upgrade</b>, <b>clean</b>, <b>autoclean</b>, and/or <b>autoremove</b> depending on the options specified on the command line.</p>
<p><b>sbuild-upgrade</b>, <b>sbuild-distupgrade</b>, and <b>sbuild-clean</b>, are deprecated. They now simply run <b>sbuild-update</b> with the appropriate options (<b>--upgrade</b> or <b>--dist-upgrade</b> for <b>sbuild-upgrade</b> or <b>sbuild-distupgrade</b> respectively) along with whatever arguments were passed in the scripts.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>--arch=<i>architecture</i></b></dt> 
<dd>Update chroot for the architecture specified.</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Perform an <b>apt-get update</b>.</dd> 
<dt><b>-g</b>, <b>--upgrade</b></dt> 
<dd>Perform an <b>apt-get upgrade</b>.</dd> 
<dt><b>-d</b>, <b>--dist-upgrade</b></dt> 
<dd>Perform an <b>apt-get dist-upgrade</b>.</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Perform an <b>apt-get clean</b>.</dd> 
<dt><b>-a</b>, <b>--autoclean</b></dt> 
<dd>Perform an <b>apt-get autoclean</b>.</dd> 
<dt><b>-r</b>, <b>--autoremove</b></dt> 
<dd>Perform an <b>apt-get autoremove</b>.</dd>
</dl> <h3>Chroot selection</h3>
<dl> 
<dt><b>--chroot-mode=<i>schroot|sudo</i></b></dt> 
<dd>The sbuild chroot backend of the chroot to update. The autopkgtest backend is not supported by this method because autopkgtest backends are always ephemeral and changes never persist. To update a chroot for schroot and sudo, sbuild-update must be executed with superuser privileges (for example by using sudo). If you are using the unshare mode, sbuild-update is without function - instead, recreate the tarball from scratch or let sbuild manage them for you. Defaults to 'schroot'.</dd> 
<dt><b>CHROOT</b></dt> 
<dd>The chroot to use. Note that ‘o’, ‘s’, ‘t’, ‘u’ and ‘e’ may be used as abbreviations for ‘oldstable’, ‘stable’, ‘testing’, ‘unstable’ and ‘experimental’, respectively.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To update the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-update --update unstable</b><b></b></p>
<p>To upgrade the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-update --upgrade unstable</b><b></b></p>
<p>To clean the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-update --clean unstable</b><b></b></p>
<p>To perform an update, dist-upgrade, autoclean, and autoremove for the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-update -udar unstable</b><b></b></p> <h2>AUTHORS</h2>
<pre>Roger Leigh.
Andres Mejia.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2006–2009 Roger Leigh &lt;rleigh@debian.org&gt;.
Copyright © 2010 Andres Mejia &lt;mcitadel@gmail.com&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-apt</b>(1),</p>
