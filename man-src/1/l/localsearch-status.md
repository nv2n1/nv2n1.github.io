---
title: "localsearch-status(1)"
name: "localsearch-status"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-status/"
description: "localsearch-status – Provide status and statistics on the data indexed"
---

<p>localsearch-status – Provide status and statistics on the data indexed</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch status
localsearch status [[expression1]...]
localsearch status --stat [-a]</code></pre><h2>DESCRIPTION</h2>
<p>Display the status of the current index and data set. A summary of recorded failures during file metadata indexing is also displayed.</p>
<p>Providing a search expression will list the full details of the recorded failures matching the filename.</p>
<p>With the <b>--stat</b> option, displays statistics about the RDF classes and how many of each exist for data set that has been indexed. For example, &quot;10 Folders&quot;.</p> <h2>OPTIONS</h2>
<p><b>--stat</b></p>
<p>List statistics of stored RDF classes (e.g. &quot;nfo:Document&quot; or &quot;nfo:Folder&quot;) per graph.</p>
<p><b>-f, --follow</b></p>
<p>Follow status changes to daemons as they happen. This is a top level view of what is happening. You will see the name for each daemon and a state with the progress in that state. This requires Ctrl+C to stop and return to the command line.</p>
<p><b>-w, --watch</b></p>
<p>Watch changes that happen to the database in real time. This requires Ctrl+C to stop and return to the command line.</p>
<p><b>-m, --mount=&lt;</b><b></b><i>FILE</i><b>&gt;</b></p>
<p>If a removable device mount path is specified, the information will be retrieved from the specific database for this mount point. If it is not specified, the data will be obtained from the main instance.</p>
<p>This option is implied if search terms are provided to filter ALL possible statistics.</p> <h2>SEE ALSO</h2>
<p><b>localsearch daemon</b>(1), <b>localsearch info</b>(1).</p>

<p>•<b>http://nepomuk.semanticdesktop.org/</b></p>
