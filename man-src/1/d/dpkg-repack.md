---

title: "dpkg-repack(1)"
name: "dpkg-repack"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-repack/"
description: "dpkg-repack – put an unpacked .deb file back together"
---

<p>dpkg-repack – put an unpacked .deb file back together</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-repack [option...] package-name...</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-repack</b> creates a .deb file out of a Debian package that has already been installed on your system.</p>
<p>If any changes have been made to the package while it was unpacked (e.g. conffiles files in /etc modified), the new package will inherit the changes. (There are exceptions to this, including changes to configuration files that are not conffiles, including those managed by <b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1).)</p>
<p>The tool will try to make the package reproducible towards its original, but any changes on the filesystem or the default <b>--tag</b> option values, will prevent that. Using <b>--tag=none</b> might make it possible to reproduce the original package, but it will not guarantee it.</p>
<p>This utility can make it easy to copy packages from one computer to another, or to recreate packages that are installed on your system, but no longer available elsewhere.</p>
<p>Note: <b>dpkg-repack</b> will place the created package in the current directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--root=</b><i>dir</i></dt> 
<dd>Take package from filesystem rooted on <i>dir</i>. This is useful if, for example, you have another computer NFS mounted on <i>/mnt</i>, then you can use <b>--root=/mnt</b> to reassemble packages from that computer.</dd> 
<dt><b>--arch=</b><i>architecture</i></dt> 
<dd>Make the package be for a specific <i>architecture</i>. <b>dpkg-repack</b> might not be able to tell if an installed package is architecture <b>all</b> or is specific to the system's architecture, in case it lacks the <b>Architecture</b> field. If you know the package architecture, you can use this option to force <b>dpkg-repack</b> to use the right architecture.</dd> 
<dt><b>-d</b>, <b>--deb-option=</b><i>option</i></dt> 
<dd>Pass <i>option</i> as build argument to <b>dpkg-deb</b>. This option can be specified multiple times.</dd> 
<dt><b>--generate</b></dt> 
<dd>Generate a temporary directory suitable for building a package from, but do not actually create the package. This is useful if you want to move files around in the package before building it. The package can be built from this temporary directory by running &quot;<b>dpkg-deb --build</b> <i>dir</i> <b>.</b>&quot; as root (or by using <b>fakeroot -u</b>), where <i>dir</i> is the generated directory.</dd> 
<dt><b>--tag=</b><i>thing</i>[,...]</dt> 
<dd>Specify a comma-separated list of things to tag in the package as having been repackaged. The current list of <i>thing</i>s to tag is:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Tag nothing. This can be specified first to be augmented by more specific <i>thing</i>s. <p>This option is required to try to generate a reproducible package.</p> </dd> 
<dt><b>description</b></dt> 
<dd>Append a timestamped &quot;Repackaged by dpkg-repack&quot; tagline to the package's control file <b>Description</b> field. This tag is enabled by default.</dd> 
<dt><b>version</b></dt> 
<dd>Append a &quot;+repack&quot; tag to the package version. This option might invalidate versioned dependencies from other packages, for example <b>Depends</b> or <b>Breaks</b> relationships.</dd> 
<dt><b>all</b></dt> 
<dd>Tag everything.</dd>
</dl> 
<dl> 
<dt><i>package-name</i></dt> 
<dd>The name of the package to attempt to repack. Multiple packages can be listed.</dd>
</dl> <h2>BUGS</h2>
<p>There is a tricky situation that can occur if you <b>dpkg-repack</b> a package that has modified conffiles. The modified conffiles are packed up. Now if you install the package, <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) does not realize that the conffiles in it are modified. So if you later upgrade to a new version of the package, <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) will believe that the old (repacked) package has older conffiles than the new version, and will silently replace the conffiles with those in the package you are upgrading to.</p>
<p>While <b>dpkg-repack</b> can be run under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1) and will work most of the time, <b>fakeroot -u</b> must be used if any of the files to be repacked are owned by non-root users. Otherwise the package will have them owned by root. <b>dpkg-repack</b> will warn if you run it under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1) without the <b>-u</b> flag.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1), <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1).</p>
