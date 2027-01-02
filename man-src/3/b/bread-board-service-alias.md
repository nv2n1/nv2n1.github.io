---
title: "Bread::Board::Service::Alias(3)"
name: "bread-board-service-alias"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-alias/"
description: "Bread::Board::Service::Alias – aliases another service"
---

<p>Bread::Board::Service::Alias – aliases another service</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This service class implements aliases.</p> <h2>ATTRIBUTES</h2> <h3>&quot;aliased_from_path&quot;</h3>
<p>Read-only string attribute, the path of the service this alias refers to (it can be an alias itself)</p> <h3>&quot;aliased_from&quot;</h3>
<p>Lazy read-only attribute, built by calling &quot;fetch&quot; on this service using the &quot;aliased_from_path&quot; as path to fetch</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
