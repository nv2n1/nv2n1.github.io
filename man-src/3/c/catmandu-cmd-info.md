---
title: "Catmandu::Cmd::info(3)"
name: "catmandu-cmd-info"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-info/"
description: "Catmandu::Cmd::info – list installed Catmandu modules"
---

<p>Catmandu::Cmd::info – list installed Catmandu modules</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Cmd uses Catmandu::Importer::Modules to list all modules. By default modules are listed in tabular form, like Catmandu::Exporter::Table.</p> <h2>EXAMPLES</h2>
<pre>  catmandu info --exporters
  catmandu info --importers
  catmandu info --fixes
  catmandu info --stores
  catmandu info --validators
  catmandu info --namespace=Catmandu
  catmandu info --all
  # export list of exporter modules to JSON
  catmandu info --exporters to JSON
</pre>
