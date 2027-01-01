---
title: "Mojo::BaseUtil(3)"
name: "mojo-baseutil"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-baseutil/"
description: "Mojo::BaseUtil – Common utility functions used in Mojo::Base, re-exported in Mojo::Util"
---

<p>Mojo::BaseUtil – Common utility functions used in Mojo::Base, re-exported in Mojo::Util</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::BaseUtil qw(class_to_path monkey_patch);
  my $path = class_to_path 'Foo::Bar';
  monkey_patch 'MyApp', foo =&gt; sub { say 'Foo!' };</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::BaseUtil provides functions to both Mojo::Base and Mojo::Util, so that &quot;Mojo::Base&quot; does not have to load the rest of Mojo::Util, while preventing a circular dependency.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
