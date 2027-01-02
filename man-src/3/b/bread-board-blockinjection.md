---
title: "Bread::Board::BlockInjection(3)"
name: "bread-board-blockinjection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-blockinjection/"
description: "Bread::Board::BlockInjection – service instantiated via custom subroutine"
---

<p>Bread::Board::BlockInjection – service instantiated via custom subroutine</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This service class instantiates objects by calling a coderef supplied in the &quot;block&quot; attribute.</p>
<p>This class consumes Bread::Board::Service::WithClass, Bread::Board::Service::WithParameters, Bread::Board::Service::WithDependencies.</p> <h2>ATTRIBUTES</h2> <h3>&quot;block&quot;</h3>
<p>A coderef, required. Will be invoked as a method on the service object, so it can call &quot;$_[0]-&gt;params&quot; to access parameters and (resolved) dependencies. It should return an instance of &quot;class&quot;.</p> <h3>&quot;class&quot;</h3>
<p>Attribute provided by Bread::Board::Service::WithClass; if it is set, &quot;block&quot; should return an instance of this class (and the class will be already loaded, so there's no need to &quot;require&quot; it).</p> <h2>METHODS</h2> <h3>&quot;has_class&quot;</h3>
<p>Predicate for &quot;class&quot;. If the service does not declare a class, the &quot;block&quot; can of course return whatever it wants.</p> <h3>&quot;get&quot;</h3>
<p>Calls the &quot;block&quot; as a method on the service, and returns whatever that returned.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
