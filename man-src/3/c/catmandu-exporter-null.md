---
title: "Catmandu::Exporter::Null(3)"
name: "catmandu-exporter-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-null/"
description: "Catmandu::Exporter::Null – a expoter that doesn't export anything"
---

<p>Catmandu::Exporter::Null – a expoter that doesn't export anything</p> <h2>SYNOPSIS</h2>
<pre><code>        # From the commandline
        $ catmandu convert JSON --fix myfixes to Null &lt; /tmp/data.json
        $ catmandu convert JSON --fix 'add_to_exporter(.,JSON)' to Null &lt; /tmp/data.json</code></pre><h2>DESCRIPTION</h2>
<p>This exporter exports nothing and can be used as in situations where you export data in the Fix script itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::Mock</p>
