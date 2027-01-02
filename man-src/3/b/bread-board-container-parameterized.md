---
title: "Bread::Board::Container::Parameterized(3)"
name: "bread-board-container-parameterized"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-container-parameterized/"
description: "Bread::Board::Container::Parameterized – A parameterized container"
---

<p>Bread::Board::Container::Parameterized – A parameterized container</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This class implements a sort of container factory for Bread::Board: a parameterized container is a, in practice, a function from a set of parameters (which must be containers) to an actual container. See Bread::Board::Manual::Example::FormSensible for an example.</p> <h2>ATTRIBUTES</h2> <h3>&quot;name&quot;</h3>
<p>Read/write string, required. Every container needs a name, by which it can be referenced when fetching it.</p> <h3>&quot;allowed_parameter_names&quot;</h3>
<p>Read-only arrayref of strings, required. These are the names of the containers that must be passed to &quot;create&quot; to get an actual container out of this parameterized object.</p> <h3>&quot;container&quot;</h3>
<p>This attribute holds the &quot;prototype&quot; container. Services inside it can depend on service paths that include the container names given in &quot;allowed_parameter_names&quot;.</p> <h2>METHODS</h2> <h3>&quot;add_service&quot;</h3> <h3>&quot;get_service&quot;</h3> <h3>&quot;has_service&quot;</h3> <h3>&quot;get_service_list&quot;</h3> <h3>&quot;has_services&quot;</h3> <h3>&quot;add_sub_container&quot;</h3> <h3>&quot;get_sub_container&quot;</h3> <h3>&quot;has_sub_container&quot;</h3> <h3>&quot;get_sub_container_list&quot;</h3> <h3>&quot;has_sub_containers&quot;</h3>
<p>All these methods are delegated to the &quot;prototype&quot; &quot;container&quot;, so that this object can be defined as if it were a normal container.</p> <h3>&quot;create&quot;</h3>
<pre>  my $container = $parameterized_container-&gt;create(%params);
</pre>
<p>After checking that the keys of %params are exactly the same strings that are present in &quot;allowed_parameter_names&quot;, this method clones the prototype &quot;container&quot;, adds the %params to the clone as sub-containers, and returns the clone.</p>
<p>If this was not a top-level container, the parent is also cloned, and the container clone is added to the parent clone.</p>
<p>Please note that the container returned by this method does <i>not</i> have the same name as the parameterized container, and that calling this method with different parameter values will return different containers, but all with the same name. It's probably a bad idea to instantiate a non-top-level parameterized container more than once.</p> <h3>&quot;fetch&quot;</h3> <h3>&quot;resolve&quot;</h3>
<p>These two methods die, since services in a parameterized container won't usually resolve, and attempting to do so is almost always a mistake.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
