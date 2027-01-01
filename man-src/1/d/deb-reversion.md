---
title: "deb-reversion(1)"
name: "deb-reversion"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb-reversion/"
description: "deb-reversion – simple script to change the version of a .deb file"
---

<p>deb-reversion – simple script to change the version of a .deb file</p> <h2>SYNOPSIS</h2>
<pre><code>deb-reversion [options] .deb-file [log message...]</code></pre><h2>DESCRIPTION</h2>
<p><b>deb-reversion</b> unpacks the specified .deb file, changes the version number in the relevant locations, appends a Debian changelog entry with the specified contents, and creates a new .deb file with the updated version.</p>
<p>By default, the tool creates a new version number suitable for local changes, such that the new package will be greater than the current one, but lesser than any future, official Debian packages. With <b>-v </b><b></b><i>version</i>, the version number can be specified directly. On the other hand, the <b>-c</b> simply calculates the new version number but does not generate a new package.</p>
<p>When building a .deb file, root privileges are required in order to have the correct permissions and ownerships in the resulting .deb file. This can be achieved either by running <b>deb-reversion</b> as root or running under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1), as 'fakeroot deb-reversion foo.deb'.</p>
<p>With <b>-k </b><b></b><i>hook</i>, a hook script may be specified, which is run on the unpacked binary packages just before it is repacked. If you want to write changelog entries from within the hook, use '<b>dch -a -- </b><b></b><i>your message</i>'. (Alternatively, do not give a changelog entry on the <b>deb-reversion</b> command line and <b>dch</b> will be called automatically.) The hook command must be placed in quotes if it has more than one word; it is called via <b>sh -c</b>.</p> <h2>OPTIONS</h2>
<p><b>-v</b> <i>new-version</i>, <b>--new-version</b> <i>new-version</i></p>
<p>Specifies the version number to be used for the new version. Passed to <b>dch</b>(1).</p>
<p><b>-o</b> <i>old-version</i>, <b>--old-version</b> <i>old-version</i></p>
<p>Specifies the version number to be used as the old version instead of the version stored in the .deb's control file.</p>
<p><b>-c</b>, <b>--calculate-only</b></p>
<p>Only calculate and display the new version number which would be used; do not build a new .deb file. Cannot be used in conjunction with <b>-v</b>.</p>
<p><b>-s</b> <i>string</i>, <b>--string</b> <i>string</i></p>
<p>Instead of using 'LOCAL.' as the version string to append to the old version number, use <i>string</i> instead.</p>
<p><b>-k</b> <i>hook-command</i>, <b>--hook</b> <i>hook-command</i></p>
<p>A hook command to run after unpacking the old .deb file and modifying the changelog, and before packing up the new .deb file. Must be in quotes if it is more than one (shell) word. Only one hook command may be specified; if you want to perform more than this, you could specify 'bash' as the hook command, and you will then be given a shell to work in.</p>
<p><b>-D</b>, <b>--debug</b></p>
<p>Pass <b>--debug</b> to <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1).</p>
<p><b>-b</b>, <b>--force-bad-version</b></p>
<p>Pass <b>--force-bad-version</b> to <b>dch</b>(1)</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display usage information.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information.</p> <h2>SEE ALSO</h2>
<p><b>dch</b>(1), <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1), <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1)</p> <h2>DISCLAIMER</h2>
<p>deb-reversion is a tool intended to help porters with modifying packages for other architectures, and to augment deb-repack, which creates modified packages with identical version numbers as the official packages. Chaos will ensue! With deb-reversion, a proper version number can be selected, which does not obstruct the next official release but can be specifically pinned with APT or held with dpkg.</p>
<p>Please take note that deb-reversion does not come without problems. While it works fine in most cases, it may just not in yours. Especially, please consider that it changes binary packages (only!) and hence can break strict versioned dependencies between binary packages generated from the same source.</p>
<p>You are using this tool at your own risk and I shall not shed a tear if your gerbil goes up in flames, your microwave attacks the stereo, or the angry slamming of your fist spills your coffee into the keyboard, which sets off a chain reaction resulting in a vast amount of money transferred from your account to mine.</p> <h2>AUTHOR</h2>
<p>deb-reversion is Copyright 2004-5 by martin f. krafft &lt;madduck@debian.org&gt; and modifications are Copyright 2006 by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the Artistic License: <b>http://www.opensource.org/licenses/artistic-license.php</b>. On Debian systems, the complete text of the Artistic License can be found in /usr/share/common-licenses/Artistic.</p>
<p>This manual page was written by martin f. krafft &lt;madduck@debian.org&gt; and modified by Julian Gilbey &lt;jdg@debian.org&gt;.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>http://www.opensource.org/licenses/artistic-license.php</dd>
</dl>
