---
title: "Catmandu::Plugin::Readonly(3)"
name: "catmandu-plugin-readonly"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-plugin-readonly/"
description: "Catmandu::Plugin::Readonly – Make stores or bags read-only"
---

<p>Catmandu::Plugin::Readonly – Make stores or bags read-only</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat catmandu.yml
 ---
 store:
  test:
    package: MongoDB
    options:
      default_plugins: [ 'Readonly']</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Plugin::Readonly will transform a Catmandu::Store or a Catmandu::Bag in read-only mode: all writes, deletes and drops will be ignored.</p>
<p>This command will work on Catmandu::Store implementations.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store, Catmandu::Bag</p>
