---
title: "Bread::Board::Service::Deferred::Thunk(3)"
name: "bread-board-service-deferred-thunk"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-deferred-thunk/"
description: "Bread::Board::Service::Deferred::Thunk – Helper for using services with incomplete parameters"
---

<p>Bread::Board::Service::Deferred::Thunk – Helper for using services with incomplete parameters</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This class is used when resolving dependencies that need parameters.</p>
<p>Since the service needs parameters to instantiate its value, and no values were provided for those parameters, the best we can do is use a coderef that will accept the parameters and call &quot;get&quot; on the service.</p> <h2>METHODS</h2> <h3>&quot;inflate&quot;</h3>
<pre>  my $service_value = $deferred_thunk-&gt;inflate(%service_parameters);
</pre>
<p>This will call &quot;get&quot; on the service, passing it all the %service_parameters. Normal parameter validation and service lifecycle apply.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
