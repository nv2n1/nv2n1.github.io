---
title: "mbox2maildir(1)"
name: "mbox2maildir"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbox2maildir/"
description: "mbox2maildir – convert an mbox to a maildir using Python's libraries"
---

<p>mbox2maildir – convert an mbox to a maildir using Python's libraries</p> <h2>SYNOPSIS</h2>
<pre><code>mbox2maildir MBOX MAILDIR</code></pre><h2>DESCRIPTION</h2>
<p><b>mbox2maildir</b> converts an mbox to a maildir. It is a very simple wrapper around Python's mailbox library. The maildir may already exist, in which case the messages in the mbox are added to the maildir.</p>
<p><b>mbox2maildir</b> is an alternative to the venerable <b>mb2md</b>, which fails to process some mboxes that are out there.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>BUGS</h2>
<p>Hopefully different to those of <b>mb2md</b>.</p> <h2>SEE ALSO</h2>
<p><b>mb2md</b>(1), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5)</p> <h2>AUTHOR</h2>
<p><b>mbox2maildir</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;. The suggestion of using the Python mailbox library for this purpose is due to Daniel Kahn Gillmor.</p>
