---
title: "Bread::Board::Dependency(3)"
name: "bread-board-dependency"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-dependency/"
description: "Bread::Board::Dependency – dependency for a service"
---

<p>Bread::Board::Dependency – dependency for a service</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This class holds the information for a dependency of a service. When resolving dependencies, instances of this class will be used to access the services that will provide the depended-on values.</p>
<p>This class consumes the Bread::Board::Traversable role to retrieve services given their path.</p> <h2>ATTRIBUTES</h2> <h3>&quot;service_path&quot;</h3>
<p>The path to use (possibly relative to the dependency itself) to access the &quot;service&quot;.</p> <h3>&quot;service&quot;</h3>
<p>The service this dependency points at. Usually built lazily from the &quot;service_path&quot;, but could just be passed in to the constructor.</p> <h3>&quot;service_name&quot;</h3>
<p>Name of the &quot;service&quot;, defaults to the last element of the &quot;service_path&quot;.</p> <h2>METHODS</h2> <h3>&quot;has_service_path&quot;</h3>
<p>Predicate for the &quot;service_path&quot; attribute.</p> <h3>&quot;get&quot;</h3> <h3>&quot;is_locked&quot;</h3> <h3>&quot;lock&quot;</h3> <h3>&quot;unlock&quot;</h3>
<p>These methods are delegated to the &quot;service&quot;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
