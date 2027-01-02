---
title: "annex-to-annex-reinject(1)"
name: "annex-to-annex-reinject"
section: "1"
letter: "a"
url: "/docs/linux/man/1-annex-to-annex-reinject/"
description: "annex-to-annex-reinject – use 'git annex reinject' to redo annex-to-annex"
---

<p>annex-to-annex-reinject – use 'git annex reinject' to redo annex-to-annex</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>annex-to-annex-reinject SOURCEANNEX DESTANNEX</code></pre><h2>DESCRIPTION</h2>
<p>Wrapper around <b>git annex reinject --known</b>, invoked in <i>DESTANNEX</i>, on the files in the git-annex objects dir of the <i>SOURCEANNEX</i> (usually <i>SOURCEANNEX</i>/.git/annex/objects). After reinjecting files, the git-annex branch of <i>SOURCEANNEX</i> is updated so that it does not think the content is present there anymore.</p>
<p>Suppose that you use <b>annex-to-annex</b>(1) to migrate files from ~/work to ~/old on your laptop, where each of ~/work and ~/old are git annexes. Then on your USB backup drive, you can use this script to move the contents of migrated files from your clone of ~/work to your clone of ~/old:</p>

<pre>    % annex-to-annex-reinject /media/spwhitton/usb/work /media/spwhitton/usb/old
</pre> <h2>OPTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-annex-reinject/">git-annex-reinject</a></b>(1), <b>annex-to-annex</b>(1), <b>annex-to-annex-dropunused</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
