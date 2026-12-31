---

title: "osinfo-db-import(1)"
name: "osinfo-db-import"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-db-import/"
description: "osinfo-db-import – Import an osinfo database archive"
---

<p>osinfo-db-import – Import an osinfo database archive</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-db-import [OPTIONS...] [ARCHIVE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>osinfo-db-import</b> tool will take an osinfo database archive and extract its contents into one of the standard database locations on the current host:</p>
<dl> 
<dt><b>system</b></dt> 
<dd>This is the primary system-wide database location, intended for use by operating system vendors distributing database files in the native package format.</dd> 
<dt><b>local</b></dt> 
<dd>This is the secondary system-wide database location, intended for use by system administrators wishing to provide an updated database for all users.</dd> 
<dt><b>user</b></dt> 
<dd>This is the user private database location, intended for use by unprivileged local users wishing to provide applications they use with an updated database.</dd>
</dl>
<p>If run by a privileged account (ie root), the <b>local</b> database location will be used by default, otherwise the <b>user</b> location will be used.</p>
<p>When passing a non local ARCHIVE-FILE, only http:// and https:// protocols are supported.</p>
<p>With no ARCHIVE-FILE, or when ARCHIVE-FILE is -, read standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--user</b></dt> 
<dd>Override the default behaviour to force installation into the <b>user</b> database location.</dd> 
<dt><b>--local</b></dt> 
<dd>Override the default behaviour to force installation into the <b>local</b> database location.</dd> 
<dt><b>--system</b></dt> 
<dd>Override the default behaviour to force installation into the <b>system</b> database location.</dd> 
<dt><b>--dir=PATH</b></dt> 
<dd>Override the default behaviour to force installation into the custom directory <b>PATH</b>.</dd> 
<dt><b>--root=PATH</b></dt> 
<dd>Prefix the installation location with the root directory given by &quot;PATH&quot;. This is useful when wishing to install into a chroot environment or equivalent.</dd> 
<dt><b>--latest</b></dt> 
<dd>Downloads the latest osinfo-db release from libosinfo's official releases website and installs it in the desired location. The latest osinfo-db release is only downloaded and installed when it's newer than the one installed in the desired location. Note that this option is mutually exclusive with '--nightly'.</dd> 
<dt><b>--nightly</b></dt> 
<dd>Downloads the nightly (unreleased) osinfo-db build from libosinfo's website and installs it in the desired location. Unlike with '--latest' with this option the nightly archive always downloaded and installed regardless of the version installed in the desired location. Note that this option is mutually exclusive with '--latest'.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose progress information when installing files</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if all files were installed successfully, or 1 if at least one file could not be installed.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-osinfo-db-export/">osinfo-db-export</a>(1)&quot;, &quot;<a href="/docs/linux/man/1-osinfo-db-path/">osinfo-db-path</a>(1)&quot;</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-db-import&quot; is distributed under the terms of the GNU LGPL v2+ license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
