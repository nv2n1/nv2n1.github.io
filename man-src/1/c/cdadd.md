---
title: "cdadd(1)"
name: "cdadd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdadd/"
description: "cdadd – add information for a new CD to .cdtooldb"
---

<p>cdadd – add information for a new CD to .cdtooldb</p> <h2>SYNOPSIS</h2>
<pre><code>cdadd     [-[0..9]|-d device]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cdadd</i> command is a shell script which uses <i>cdir -t</i> and assists users in adding a new entry to the <b>~/.cdtooldb</b> database file. It allows the user to edit a blank template database entry for the current compact disc, and then appends it to the file.</p> <h2>FILES</h2>
<p><b>~/.cdtooldb</b> - default database file.</p> <h2>ENVIRONMENT</h2>
<p><b>CDTOOLDBPATH</b> - colon delimited path of database files to search. It is not necessary to specify <b>~/.cdtooldb</b>, as this is automatically added to the end of the search path.</p>
<p><b>CDTOOLDEV</b> - device file for cd-rom, overrides compile-time defaults.</p> <h2>SEE ALSO</h2>
<p>cdtool(1)</p> <h2>AUTHORS</h2> <pre>Thomas Insel		&lt;tinsel@tinsel.org&gt;
Sven Oliver Moll	&lt;smol0075@rz.uni-hildesheim.de&gt;</pre>
