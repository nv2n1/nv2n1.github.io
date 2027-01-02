---
title: "Bread::Board::ConstructorInjection(3)"
name: "bread-board-constructorinjection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-constructorinjection/"
description: "Bread::Board::ConstructorInjection – service instantiating objects via a constructor"
---

<p>Bread::Board::ConstructorInjection – service instantiating objects via a constructor</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This service class instantiates objects by calling the constructor on a class.</p>
<p>This class consumes Bread::Board::Service::WithClass, Bread::Board::Service::WithParameters, Bread::Board::Service::WithDependencies.</p> <h2>ATTRIBUTES</h2> <h3>&quot;class&quot;</h3>
<p>Attribute provided by Bread::Board::Service::WithClass. This service makes it a required attribute: you can't call a constructor if you don't have a class.</p> <h3>&quot;constructor_name&quot;</h3>
<p>Optional string, indicates the name of the class method to invoke to construct the object. If not provided, defaults to the constructor name obtained via Class::MOP::Class, or &quot;new&quot; if introspection does not work.</p> <h2>METHODS</h2> <h3>&quot;get&quot;</h3>
<p>Calls the constructor (as indicated by &quot;constructor_name&quot;) on the &quot;class&quot;, passing all the service parameters as a <b>hash</b>. Returns whatever the constructor returned (hopefully a correctly-constructed object of the right class).</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
