---
title: "gitmount(1)"
name: "gitmount"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitmount/"
description: "gitmount – GNU Interactive Tools - auto-mount script"
---

<p>gitmount – GNU Interactive Tools - auto-mount script</p> <h2>SYNTAX</h2>
<p><i>gitmount device</i></p>
 <h2>DESCRIPTION</h2>
<p><i>gitmount</i> is a script which allows you to mount any block device without specifying the file system type. You may now insert the floppy in the drive and type ' <b>gitmount fd0</b>' and the first floppy will be mounted in the directory <b>/mnt/fd0</b>. On Linux just press <b>F11</b> or <b>F12</b>. You don't need to know the file system type anymore. The directories <b>/mnt/fd0</b> and <b>/mnt/fd1</b> are created if they don't exist.</p>

 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>SEE ALSO</h2>
<p>gitfm(1) gitps(1) gitview(1) gitkeys(1) gitaction(1) gitrgrep(1) gitunpack(1)</p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
