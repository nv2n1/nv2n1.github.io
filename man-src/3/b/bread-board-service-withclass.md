---
title: "Bread::Board::Service::WithClass(3)"
name: "bread-board-service-withclass"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-withclass/"
description: "Bread::Board::Service::WithClass – role for services returning instances of a given class"
---

<p>Bread::Board::Service::WithClass – role for services returning instances of a given class</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This a sub-role of Bread::Board::Service for services that return instances of a given class.</p> <h2>ATTRIBUTES</h2> <h3>&quot;class&quot;</h3>
<p>Read/write string attribute, the name of the class that this service will probably instantiate.</p> <h2>METHODS</h2> <h3>&quot;has_class&quot;</h3>
<p>Predicate for the &quot;class&quot; attribute, true if it has been set.</p> <h3>&quot;get&quot;</h3>
<p>This role adds a &quot;before&quot; modifier to the &quot;get&quot; method, ensuring that the module implementing the &quot;class&quot; is loaded.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
