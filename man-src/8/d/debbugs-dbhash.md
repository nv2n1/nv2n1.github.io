---
title: "debbugs-dbhash(8)"
name: "debbugs-dbhash"
section: "8"
letter: "d"
url: "/docs/linux/man/8-debbugs-dbhash/"
description: "debbugs-dbhash – migrate a debbugs database to hashed format"
---

<p>debbugs-dbhash – migrate a debbugs database to hashed format</p> <h2>SYNOPSIS</h2>
<pre><code>debbugs-dbhash old-db-directory new-db-directory</code></pre><h2>DESCRIPTION</h2>
<p><b>debbugs-dbhash</b> converts an old-style flat debbugs database into a new-style hashed-directory debbugs database, for use with debbugs 2.4 and above.</p>
<p>The old database is simply copied, and otherwise left untouched. The directory given for the new database must not already exist.</p>
<p>In the hashed format, files with names of the form <i>1023.log</i> are now stored as <i>23/1023.log</i> instead. This improves performance on many filesystems for debbugs installations with large numbers of bug reports.</p> <h2>WARNINGS</h2>
<p><b>debbugs-dbhash</b> will print a warning message for each file whose name is of a form that cannot be hashed as above. Typical debbugs installations will have a few of these, usually index files and the like.</p> <h2>AUTHORS</h2>
<p>Adam Heath is primarily responsible for the hashed directory support in debbugs. Colin Watson wrote <b>debbugs-dbhash</b> and this man page.</p>
