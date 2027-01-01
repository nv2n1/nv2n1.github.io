---
title: "Catmandu::Cmd::config(3)"
name: "catmandu-cmd-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-config/"
description: "Catmandu::Cmd::config – export the Catmandu config"
---

<p>Catmandu::Cmd::config – export the Catmandu config</p> <h2>EXAMPLES</h2>
<pre>  # export config to JSON
  catmandu config
  # or any other Catmandu::Exporter
  catmandu config to YAML --fix 'delete_field(password)'
  # export only part of the config file
  catmandu config my.prefix to CSV
</pre>
