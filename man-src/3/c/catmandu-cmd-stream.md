---
title: "Catmandu::Cmd::stream(3)"
name: "catmandu-cmd-stream"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-stream/"
description: "Catmandu::Cmd::stream – import and export streams into a Catmandu::FileStore"
---

<p>Catmandu::Cmd::stream – import and export streams into a Catmandu::FileStore</p> <h2>EXAMPLES</h2>
<pre>  catmandu stream /tmp/data.txt to File::Simple --root t/data --bag 1234
  catmandu stream File::Simple --root t/data --bag 1234 to /tmp/data
  catmandu help stream
</pre>
