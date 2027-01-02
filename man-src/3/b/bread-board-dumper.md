---
title: "Bread::Board::Dumper(3)"
name: "bread-board-dumper"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-dumper/"
description: "Bread::Board::Dumper – Pretty printer for visualizing the layout of your Bread::Board"
---

<p>Bread::Board::Dumper – Pretty printer for visualizing the layout of your Bread::Board</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bread::Board::Dumper;
  print Bread::Board::Dumper-&gt;new-&gt;dump($container);
  # container: Application
  #   container: Controller
  #   container: View
  #     service: TT
  #       depends_on: include_path
  #   container: Model
  #     service: dsn
  #     service: schema
  #       depends_on: pass
  #       depends_on: ../dsn
  #       depends_on: user</code></pre><h2>DESCRIPTION</h2>
<p>This is a useful utility for dumping a clean view of a Bread::Board container.</p> <h2>AUTHOR (actual)</h2>
<p>Daisuke Maki</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
