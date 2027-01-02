---
title: "Bread::Board::Service::WithDependencies(3)"
name: "bread-board-service-withdependencies"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-withdependencies/"
description: "Bread::Board::Service::WithDependencies – Services with dependencies"
---

<p>Bread::Board::Service::WithDependencies – Services with dependencies</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This is a sub-role of Bread::Board::Service, for services with dependencies. It provides the mechanism to recursively resolve dependencies.</p> <h2>ATTRIBUTES</h2> <h3>&quot;dependencies&quot;</h3>
<p>Hashref, constrained by &quot;Bread::Board::Service::Dependencies&quot;. Values must be instances of Bread::Board::Dependency, but can be coerced from various other types, see the type's docs.</p> <h2>METHODS</h2> <h3>&quot;add_dependency&quot;</h3>
<pre>  $service-&gt;add_dependency(name=&gt;$dep);
</pre>
<p>Adds a new dependency.</p> <h3>&quot;get_dependency&quot;</h3>
<pre>  my $dep = $service-&gt;get_dependency('name');
</pre>
<p>Gets a dependency by name.</p> <h3>&quot;has_dependency&quot;</h3>
<pre>  if ($service-&gt;has_dependency('name')) { ... }
</pre>
<p>Returns true if this service has a dependency with the given name.</p> <h3>&quot;has_dependencies&quot;</h3>
<pre>  if ($service-&gt;has_dependencies) { ... }
</pre>
<p>Returns true if this service has any dependency.</p> <h3>&quot;get_all_dependencies&quot;</h3>
<pre>  my %deps = $service-&gt;get_all_dependencies;
</pre>
<p>Returns all the dependencies for this service, as a key-value list.</p> <h3>&quot;init_params&quot;</h3>
<p>Builder for the service parameters, augmented to inject all the resolved dependencies into the &quot;params&quot; attribute, so that &quot;get&quot; can use them.</p> <h3>&quot;get&quot;</h3>
<p><i>After</i> the &quot;get&quot; method, the &quot;params&quot; attribute is cleared, to make sure that dependencies will be resolved again on the next call (of course, if the service is using a singleton lifecycle, the whole &quot;getting&quot; only happens once).</p> <h3>&quot;resolve_dependencies&quot;</h3>
<pre>  my %name_object_map = $self-&gt;resolve_dependencies;
</pre>
<p>For each element of &quot;dependencies&quot;, calls its &quot;service&quot; method to retrieve the service we're dependent on, then tries to instantiate the value of the service. This can happen in a few different ways:</p>
<dl> 
<dt>the service is not locked, and does not require any parameter</dt> 
<dd>just call &quot;get&quot; on it</dd> 
<dt>the service is not locked, requires parameters, but the dependency has values for them</dt> 
<dd>call &quot;$service-&gt;get(%{$dependency-&gt;service_params})&quot;</dd> 
<dt>the service is not locked, requires parameters, and we don't have values for them</dt> 
<dd>we can't instantiate anything at this point, so we use a Bread::Board::Service::Deferred::Thunk instance, on which you can call the &quot;inflate&quot; method, passing it all the needed parameters, to get the actual instance</dd> 
<dt>the service is locked</dt> 
<dd>we return a Bread::Board::Service::Deferred that will proxy to the instance that the service will eventually return; yes, this means that in many cases circular dependencies can be resolved, at the cost of a proxy object</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
