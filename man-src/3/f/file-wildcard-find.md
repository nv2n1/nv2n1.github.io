---
title: "File::Wildcard::Find(3)"
name: "file-wildcard-find"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-wildcard-find/"
description: "File::Wildcard::Find – Simple interface to File::Wildcard"
---

<p>File::Wildcard::Find – Simple interface to File::Wildcard</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Wildcard::Find;
  findbegin( "/home/me///core");
  while (my $file = findnext()) {
     unlink $file;
  }</code></pre><h2>DESCRIPTION</h2>
<p>File::Wildcard provides a comprehensive object interface that allows you to do powerful processing with wildcards. Some consider this too unwieldy for simple tasks.</p>
<p>The module File::Wildcard::Find provides a straightforward interface. Only a single wildcard stream is accessible, but this should be sufficient for one liners and simple applications.</p> <h2>FUNCTIONS</h2> <h3>findbegin</h3>
<p>This takes 1 parameter, a path with wildcards as a string. See File::Wildcard for details of what can be passed.</p> <h3>findnext</h3>
<p>Iterator that returns successive matches, then undef.</p> <h3>findall</h3>
<p>Returns a list of all matches</p>
