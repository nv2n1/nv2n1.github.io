---
title: "Bread::Board::Service::Deferred(3)"
name: "bread-board-service-deferred"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-deferred/"
description: "Bread::Board::Service::Deferred – Helper for holding a service that is not quite constructed yet"
---

<p>Bread::Board::Service::Deferred – Helper for holding a service that is not quite constructed yet</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>Class for proxy objects used when resolving circular dependencies.</p>
<p>This class uses a few nasty tricks: replacing $_[0], using &quot;AUTOLOAD&quot;, overriding &quot;isa&quot; &quot;meta&quot; and &quot;can&quot;, heavy operator overloading... you should probably not take inspiration from this code unless you really know what you're doing.</p>
<p>In practice, a variable containing an instance of &quot;Bread::Board::Service::Deferred&quot; will have its value changed to the actual value instantiated by the service at the first opportunity, and you should not notice that this class was ever there.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
