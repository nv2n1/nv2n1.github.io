---
title: "localsearch-reset(1)"
name: "localsearch-reset"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-reset/"
description: "localsearch-reset – Erase the indexed data"
---

<p>localsearch-reset – Erase the indexed data</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch reset [--filesystem] [--file FILE]</code></pre><h2>DESCRIPTION</h2>
<p>The reset command will change either your configuration or index irreversibly and should be used with care. Other than tags, actual data (e.g. files) should not be affected by this command.</p>
<p>The &quot;index&quot; is a link between your content (either locally or remotely) and how it can be found quickly using a number of different queries. Under the hood, this is done using a database.</p>
<p>Removing all data and starting again from the beginning with an empty data set (which is a common use of this command) will make LocalSearch behave as if it was just installed.</p> <h2>OPTIONS</h2>
<p><b>-s, --filesystem</b></p>
<p>Removes indexed filesystem data. The indexer will automatically re-create its cache from the filesystem when it restarts. This option is the default if no arguments are given.</p>
<p><b>-f, --file </b><b></b><i>FILE</i></p>
<p>Resets all indexed information about <i>FILE</i>, works recursively for directories. Nothing will be done if <i>FILE</i> is not currently indexed. After deletion, a request to reindex this data will be immediately issued.</p> <h2>SEE ALSO</h2>
<p><b>localsearch-daemon</b>(1). <b>localsearch-3</b>(1).</p>
