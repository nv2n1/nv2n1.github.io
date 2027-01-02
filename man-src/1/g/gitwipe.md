---
title: "gitwipe(1)"
name: "gitwipe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitwipe/"
description: "gitwipe – An utility for wiping files"
---

<p>gitwipe – An utility for wiping files</p> <h2>SYNOPSIS</h2>
<pre><code>gitwipe file ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gitwipe</b> command.</p>
<p><b>gitwipe</b> is an utility for wiping files. It overwrites the file contents with a random sequence of numbers and then calls `sync'().</p>

<p>Note that <b>gitwipe</b> does <b>not</b> remove the wiped file since (under `Linux' at least) the `sync'() system call might return before actually writing the new file contents to disk. Removing the file might be dangerous because some file systems can detect that the blocks in the removed wiped file are no longer used and never write them back to disk in order to improve performance. It is up to you to remove the file(s) at a later moment.</p>

<p><b>gitwipe</b> is part of the GNU Interactive Tools.</p>
 <h2>SEE ALSO</h2>
<p><b>gitfm</b>(1)</p>
<p><b>gitwipe</b> and <b>gitfm</b> are documented fully by <i>GNU Interactive Tools</i>, available via the Info system.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
