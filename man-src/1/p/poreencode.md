---
title: "poreencode(1)"
name: "poreencode"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poreencode/"
description: "poreencode – Re-encode all files of a PO directory to the specified encoding."
---

<p>poreencode – Re-encode all files of a PO directory to the specified encoding.</p> <h2>SYNOPSIS</h2>
<p>poreencode encoding PO-directory</p><p>Where encoding is the encoding you would like to convert to eg. UTF-8, and PO-directory is a directory of existing PO files.</p><h2>DESCRIPTION</h2>
<p>Takes a directory of existing PO files and converts them to a given encoding.</p> <h2>OPERATION</h2>
<p><b>poreencode</b> makes use of the Gettext tool <b><a href="/docs/linux/man/1-msgconv/">msgconv</a></b>(1) to perform its task. It traverses the PO directory and finds all PO file. It uses <b><a href="/docs/linux/man/1-msgconv/">msgconv</a></b>(1) to convert the PO file from its existing encoding to the new encoding.</p> <h2>BUGS</h2>
<p>Like most Gettext tools they do a little bit more than documented, <b><a href="/docs/linux/man/1-msgconv/">msgconv</a></b>(1) will decide which strings are in fact fuzzy and delete fuzzy marking - not a lot but you do need to diff (this probably related to #, fuzzy entries that are not placed in the place Gettext expects them).</p>
