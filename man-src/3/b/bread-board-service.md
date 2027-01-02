---
title: "Bread::Board::Service(3)"
name: "bread-board-service"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service/"
description: "Bread::Board::Service – Base service role"
---

<p>Bread::Board::Service – Base service role</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This role is the basis for all services in Bread::Board. It provides (or requires the implementation of) the minimum necessary building blocks: creating an instance, setting/getting parameters, instance lifecycle.</p> <h2>ATTRIBUTES</h2> <h3>&quot;name&quot;</h3>
<p>Read/write string, required. Every service needs a name, by which it can be referenced when fetching it.</p> <h3>&quot;is_locked&quot;</h3>
<p>Boolean, defaults to false. Used during dependency resolution to detect loops.</p> <h3>&quot;lifecycle&quot;</h3>
<pre>  $service-&gt;lifecycle('Singleton');
</pre>
<p>Read/write string; it should be either a partial class name under the &quot;Bread::Board::LifeCycle::&quot; namespace (like &quot;Singleton&quot; for &quot;Bread::Board::LifeCycle::Singleton&quot;) or a full class name prefixed with &quot;+&quot; (like &quot;+My::Special::Lifecycle&quot;). The name is expected to refer to a loadable <i>role</i>, which will be applied to the service instance.</p> <h2>METHODS</h2> <h3>&quot;lock&quot;</h3>
<p>Locks the service; you should never need to call this method in normal code.</p> <h3>&quot;unlock&quot;</h3>
<p>Unlocks the service; you should never need to call this method in normal code.</p> <h3>&quot;get&quot;</h3>
<pre>  my $value = $service-&gt;get();
</pre>
<p>This method <i>must</i> be implemented by the consuming class. It's expected to instantiate whatever object or value this service should resolve to.</p> <h3>&quot;init_params&quot;</h3>
<p>Builder for the service parameters, defaults to returning an empty hashref.</p> <h3>&quot;clear_params&quot;</h3>
<p>Clearer of the service parameters.</p> <h3>&quot;param&quot;</h3>
<pre>  my @param_names = $service-&gt;param();
  my $param_value = $service-&gt;param($param_name);
  $service-&gt;param($name1=&gt;$value1,$name2=&gt;$value2);
</pre>
<p>Getter/setter for the service parameters; notice that calling this method with no arguments returns the list of parameter names.</p>
<p><i>Please note</i>: these are not the same as the parameters for a parametric service (although those will be copied here before &quot;get&quot; is called), nor are they the same thing as dependencies (although the resolved dependencies will be copied here before &quot;get&quot; is called).</p> <h3>&quot;clone_and_inherit_params&quot;</h3>
<p>When declaring a service using the &quot;service&quot; helper function, if the name you use starts with a '+', the service definition will extend an existing service with the given name (without the '+'). This method implements the extension semantics: the &quot;dependencies&quot; and &quot;parameters&quot; options will be merged with the existing values, rather than overridden.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
