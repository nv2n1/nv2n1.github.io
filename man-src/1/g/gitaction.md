---
title: "gitaction(1)"
name: "gitaction"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitaction/"
description: "gitaction – GNU Interactive Tools - per file type action script"
---

<p>gitaction – GNU Interactive Tools - per file type action script</p> <h2>SYNTAX</h2>
<p><i>gitaction</i> <i>directory file</i> <br/> <i>.gitaction directory file</i></p>
 <h2>DESCRIPTION</h2>
<p><i>gitaction</i> is a script that executes a different action for each file type specified. It is called by the <i>gitfm</i> program when pressing <b>F2</b> or <b>^Xa</b> (see the <b>gnuitrc.TERM</b> configuration files in the <i>gnuit</i> manual). The first parameter is the current directory name and the second one is the file name to be matched against the default patterns. The matching is done using the shell 'case' statement. If you press <b>F2</b> or <b>^Xa</b> on a <b>*.html</b> file, <i>gitfm</i> will invoke a browser to view it, if you press <b>F2</b> or <b>^Xa</b> on a <b>*.tar.gz</b> file, <i>gitfm</i> will list the tar archive contents, if you press the same keys on a <b>*.gz</b> file, <i>gitfm</i> will display its uncompressed contents on the screen, etc ...</p>
<p>If you press <b>F2</b> or <b>^Xa</b> on a <b>*.gif</b> file or <b>*.jpg</b> file and you have the <i>zgv</i> utility installed, you will be able to see it. If you want to change the gif/jpeg viewer, all you need to do is to change its name in the <i>gitaction</i> script.</p>
<p>There are many more file types and viewers that <i>gitaction</i> knows about. In addition, if you are running under GNOME, gnome-open is used, and on MacOS, <a href="/docs/linux/man/1-open/">open</a>(1) is used. <a href="/docs/linux/man/1-see/">see</a>(1) and metamail(1) are also used as fallbacks.</p>
<p>If all else fails, the file is displayed using $GNUIT_PAGER. Feel free to change this. If you want to find out what the default action for each file type is (or if you want to modify it), just read/modify the <i>gitaction</i> script.</p>
<p>The script can be easily enhanced. Just read it.</p>
<p>The <i>.gitaction</i> script is a local version of the <i>gitaction</i> script. When started, <i>gitaction</i> tries to search a script called <b>.gitaction</b> in the current directory and, if it finds it, it starts it. If <i>.gitaction</i>'s exit code is 0 ( <i>.gitaction</i> couldn't find a matching pattern), <i>gitaction</i> starts its own case statement trying to match the current file name (the second parameter) against its default patterns.</p>
<p>The <i>.gitaction</i> script *must* be executable. An example of <i>.gitaction</i> can be found in the directory gitfm is installed into. (usually <b>/usr/local/bin</b> or <b>/usr/bin</b>) Debian users can find it in <b>/usr/share/doc/gnuit/examples/</b>. You should copy the example to the current directory or your home directory and then modify it.</p>

 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>SEE ALSO</h2>
<p>gitfm(1) gitps(1) gitview(1) gitmount(1) gitkeys(1) gitrgrep(1) gitunpack(1)</p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (current maintainer).</i></p>
