---
title: "mdmv(1)"
name: "mdmv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdmv/"
description: "mdmv – safely move messages between maildirs"
---

<p>mdmv – safely move messages between maildirs</p> <h2>SYNOPSIS</h2>
<pre><code>mdmv MSG [MSG..] DEST</code></pre><h2>DESCRIPTION</h2>
<p><b>mdmv</b> moves one or more messages, from one or more maildirs, to a single destination maildir. It does this in a way that should not confuse maildir synchronisation tools.</p>
<p><b>mdmv</b> tries to be sure not to overwrite any existing files, but it does not try as hard to &quot;deliver&quot; the mail to the destination maildir as a real MDA would, giving up rather earlier. Thus, <b>mdmv</b> is intended to be used by scripts running on the same host upon which the maildirs are actually stored.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5)</p> <h2>AUTHOR</h2>
<p><b>mdmv</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
