---
title: "Catmandu::Fix::Bind::importer(3)"
name: "catmandu-fix-bind-importer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-importer/"
description: "Catmandu::Fix::Bind::importer – a binder runs fixes on records from an importer"
---

<p>Catmandu::Fix::Bind::importer – a binder runs fixes on records from an importer</p> <h2>SYNOPSIS</h2>
<pre><code>    #
    catmandu run myfix.fix
    # with myfix.fix
    do importer(OAI,url: "http://lib.ugent.be/oai")
      retain(_id)
      add_to_exporter(.,YAML)
    end
    # Or in an runnable Fix script:
    #!/usr/bin/env catmandu run
    add_field(hello,world)
    add_to_exporter(.,YAML)
    # Or:
    #!/usr/bin/env catmandu run
    do importer(OAI,url: "http://lib.ugent.be/oai")
      retain(_id)
      add_to_exporter(.,YAML)
    end</code></pre><h2>DESCRIPTION</h2>
<p>The import binder computes all the Fix function on records read from the given importer. This importer doesn't change the current importer to the given one! Use the 'catmandu run' command line command to control importers solely by the Fix script.</p> <h2>CONFIGURATION</h2> <h3>importer(IMPORTER_NAME, step: true|false, IMPORTER_ARGS...)</h3>
<p>Load the import IMPORTER_NAME in the current context. When step is 'true' then for every execution of do <b>importer()</b> only one item will be read from the importer. This latter option can become handy in nested iterators:</p>

<pre>    # This will produce:
    #  {&quot;n&quot;:0}
    #  {&quot;m&quot;:0}
    #  {&quot;n&quot;:1}
    #  {&quot;m&quot;:1}
    #  {&quot;n&quot;:2}
    #  {&quot;m&quot;:2}
    # ...
    do importer(Mock,size:20)
        move_field(n,brol)
        add_to_exporter(.,JSON)
        do importer(Mock,size:20,step:true)
            move_field(n,m)
            add_to_exporter(.,JSON)
        end
    end
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind, Catmandu::Cmd::run</p>
