---
title: "Bread::Board::LifeCycle::Singleton::WithParameters(3)"
name: "bread-board-lifecycle-singleton-withparameters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-lifecycle-singleton-withparameters/"
description: "Bread::Board::LifeCycle::Singleton::WithParameters – singleton lifecycle role for a parameterized service"
---

<p>Bread::Board::LifeCycle::Singleton::WithParameters – singleton lifecycle role for a parameterized service</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>Sub-role of Bread::Board::LifeCycle, this role defines the &quot;singleton&quot; lifecycle for a parameterized service. The &quot;get&quot; method will only do its work the first time it is invoked for each set of parameters; subsequent invocations with the same parameters will return the same object.</p> <h2>ATTRIBUTES</h2> <h3>&quot;instances&quot;</h3>
<p>Hashref mapping keys to objects, used to cache the results of &quot;get&quot;</p> <h2>METHODS</h2> <h3>&quot;get&quot;</h3>
<p>Generates a key using &quot;generate_instance_key&quot; (passing it all the arguments); if the &quot;instances&quot; attribute does not hold an object for that key, it will build it (by calling the underlying &quot;get&quot; method) and store it in &quot;instances&quot;. The object (either retrieved from &quot;instances&quot; or freshly built) will be returned.</p> <h3>&quot;generate_instance_key&quot;</h3>
<p>Generates a (hopefully) unique key from the given arguments (usually, whatever was passed to &quot;get&quot;). The current implementation stringifies all arguments, so different references to identical values will be considered different.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
