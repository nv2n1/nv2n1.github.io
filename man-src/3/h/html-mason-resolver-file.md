---
title: "HTML::Mason::Resolver::File(3)"
name: "html-mason-resolver-file"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-resolver-file/"
description: "HTML::Mason::Resolver::File – Component path resolver for file-based components"
---

<p>HTML::Mason::Resolver::File – Component path resolver for file-based components</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resolver = HTML::Mason::Resolver::File-&gt;new();
  my $info = $resolver-&gt;get_info('/some/comp.html');</code></pre><h2>DESCRIPTION</h2>
<p>This HTML::Mason::Resolver subclass is used when components are stored on the filesystem, which is the norm for most Mason-based applications.</p>
