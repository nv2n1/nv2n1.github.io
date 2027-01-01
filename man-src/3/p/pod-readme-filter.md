---
title: "Pod::Readme::Filter(3)"
name: "pod-readme-filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-filter/"
description: "Pod::Readme::Filter – Filter README from POD"
---

<p>Pod::Readme::Filter – Filter README from POD</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Readme::Filter;
  my $prf = Pod::Readme::Filter-&gt;new(
    target      =&gt; 'readme',
    base_dir    =&gt; '.',
    input_file  =&gt; 'lib/MyApp.pm',
    output_file =&gt; 'README.pod',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the basic filtering and minimal processing to extract a <i>README.pod</i> from a module's POD. It is used internally by Pod::Readme.</p>
