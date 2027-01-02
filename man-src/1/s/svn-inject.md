---
title: "svn-inject(1)"
name: "svn-inject"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-inject/"
description: "svn-inject – puts a Debian source package into Subversion repository"
---

<p>svn-inject – puts a Debian source package into Subversion repository</p> <h2>SYNOPSIS</h2>
<pre><code>svn-inject [options]
package.dsc
repository_URL</code></pre><h2>OPTIONS</h2>
<p><b>svn-inject</b> accepts the following options on the command-line:</p>
<p><b>-h</b></p>
<p>print the help menu</p>
<p><b>-v</b></p>
<p>Make the command output verbose</p><p>Default: Off.</p> <p><b>-q</b></p>
<p>Hide less important messages</p><p>Default: Off.</p> <p><b>-l</b></p>
<p>Layout type. 1 (default) means package/{trunk,tags,branches,...} scheme, 2 means the {trunk,tags,branches,...}/package scheme.</p><p>Default: 1</p> <p><b>-t directory</b></p>
<p>Specify the directory where the .orig.tar.gz files are stored on the local machine.</p><p>Default: Off.</p> <p><b>-d</b> | <b>--do-like=directory</b></p>
<p>Looks at the working directory of some other package and uses its base URL, tarball storage directory and similar checkout target directory.</p><p>Default: Off.</p> <p><b>-c number</b></p>
<p>Checkout nothing (0), trunk directory (1) or everything (2) when the work is done.</p><p>Default: 1</p> <p><b>-o</b></p>
<p>Only keep modified files under SVN control (including the debian/ directory), track only parts of upstream branch</p><p>Default: Off.</p> <p><b>-O</b> | <b>--no-branches</b></p>
<p>Do not create the branches subdirectory at all. This works in a similar way to <b>-o</b> but all changes on upstream files (e.g. meta changes like updating the config.guess and config.sub files) are ignored and the upstream branch is not used.</p><p>Default: use branches/.</p> <p><b>-s</b></p>
<p>By default, <b>svn-inject</b> used to create .svn/deb-layout after an inject operation if a checkout followed the inject. Since version 0.6.22 this behaviour is deprecated.</p><p>With this parameter <b>svn-inject</b> will replicate the old behaviour.</p>
<p>This option was provided since it can be useful when creating a local override file.</p>
<p>Default: Off.</p> <p><b>-setprops</b> <b>-set-props</b></p>
<p>Set svn-bp:* props on the debian directory automatically.</p><p>Default: Off.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/svn-buildpackage/</b>()</p>
<p>The svn-buildpackage HOWTO manual</p>
<p><b>svn-upgrade</b>(1)</p>
<p>upgrade source package from a new upstream revision.</p>
<p><b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p>
<p>Subversion command line client tool</p>
<p><b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1)</p>
<p>Debian source package tools</p> <h2>AUTHORS</h2>
<p><b>Eduard Bloch</b></p>
<p>This manual page was written by Eduard Bloch in roff.</p>
<p><b>Goneri Le Bouder</b></p>
<p>Converted manpages to SGML.</p>
<p><b>Neil Williams</b></p>
<p>Converted manpages to DocBook XML and current Debian maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Eduard Bloch</p>
