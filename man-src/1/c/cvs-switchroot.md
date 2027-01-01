---
title: "cvs-switchroot(1)"
name: "cvs-switchroot"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvs-switchroot/"
description: "cvs-switchroot – change repository or tag in a cvs working copy"
---

<p><code>cvs-switchroot</code> – change repository or tag in a cvs working copy</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cvs-switchroot</code></td> <td>[<code>-T</code>] <var>newroot</var> [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>cvs-switchroot</code></td> <td>[<code>-T</code>] - <var>srcpath</var> [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cvs-switchroot</code> utility manipulates a CVS working copy directly, modifying the information stored in the administrative subdirectory and saving space by hardlinking if possible.</p>
<p>If the <code>-T</code> option is given, the sticky tag is operated on, otherwise, the repository path (<code>CVSROOT</code>).</p>
<p>The information (Tag or Root) is set to the same as in <var>srcpath</var> if the first non-option argument <var>newroot</var> is a sole dash (‘-’), the literal value <var>newroot</var> otherwise.</p> <h2>EXAMPLES</h2>
<p>Change all Root information in the current sandbox to /cvs:</p> <pre>$ cvs-switchroot /cvs .</pre> <p>Set all roots in the current working directory and all its subdirectories to the Root of the parent directory:</p> <pre>$ cvs-switchroot - .. .</pre> <p>Hardlink the Tag information in the current working directory, for example /usr/src, and /usr/ports with each other:</p> <pre>$ cvs-switchroot -T - . . /usr/ports</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cvs/">cvs</a>(1)</p> <h2>HISTORY</h2>
<p><code>cvs-switchroot</code> has existed in the MirBSD source tree since 2005. It was added to Debian's cvs package in 2011.</p> <h2>CAVEATS</h2>
<p><code>cvs-switchroot</code> depends on <code>mksh</code>.</p>
