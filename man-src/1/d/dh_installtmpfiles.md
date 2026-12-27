---
title: "dh_installtmpfiles(1)"
name: "dh_installtmpfiles"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installtmpfiles/"
description: "dh_installtmpfiles – install tmpfiles.d configuration files"
---

<p>dh_installtmpfiles – install tmpfiles.d configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installtmpfiles [debhelper options][--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installtmpfiles</b> is a debhelper program that is responsible for installing package maintainer supplied tmpfiles.d configuration files (e.g. for systemd-tmpfiles).</p>
<p>It also finds the tmpfiles.d configuration files installed by a package and generates <i>postinst</i> code blocks for activating the tmpfiles.d configuration when the package is installed. These snippets are added to the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p>
<p>In compat 14+, tmpfiles.d files are copied into the <i>postrm</i> script, and they are used with systemd-tmpfiles --remove after the package is removed and --purge when the package is purged. This allows one to use the tmpfiles.d mechanism to clean up files that are no longer needed after a package has been removed/purged.</p>
<p>The <b>dh_installtmpfiles</b> command will also add dependencies for any installed <b>tmpfiles</b> configuration files via <b>${misc:Depends}</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>This option controls both a prefix used for looking up maintainer provided tmpfiles.d configuration files (those mentioned in the &quot;FILES&quot; section) and also the base name used for the installed version of the file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.tmpfiles</dt> 
<dd>If this exists, it is installed into <i>usr/lib/tmpfiles.d/</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.tmpfile</dt> 
<dd>Deprecated name for debian/<i>package</i>.tmpfiles.</dd>
</dl> <h2>NOTES</h2>
<p>This command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
