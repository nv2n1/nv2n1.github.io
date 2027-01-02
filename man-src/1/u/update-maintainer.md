---
title: "update-maintainer(1)"
name: "update-maintainer"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-maintainer/"
description: "update-maintainer – change the Maintainer field in a Debian source package"
---

<p>update-maintainer – change the Maintainer field in a Debian source package</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-maintainer [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>update-maintainer</b> updates the Maintainer field in the source of an Ubuntu package to match the DebianMaintainerField specification.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d </b><i>PATH</i>, <b>--debian-directory</b>=<i>PATH</i></dt> 
<dd>location of the <i>debian</i> directory (default: <b>./debian</b>)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a help message and exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>print no informational messages  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See https://wiki.ubuntu.com/DebianMaintainerField for more information.</p>
 <h2>AUTHOR</h2>
<p><b>update-maintainer</b> has been written by Benjamin Drung &lt;bdrung@ubuntu.com&gt; and this manual page by Siegfried-Angel Gevatter Pujals &lt;rainct@ubuntu.com&gt;.</p>
<p>Both are released under the ISC license.</p>
