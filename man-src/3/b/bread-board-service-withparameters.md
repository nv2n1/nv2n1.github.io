---
title: "Bread::Board::Service::WithParameters(3)"
name: "bread-board-service-withparameters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-service-withparameters/"
description: "Bread::Board::Service::WithParameters – Services with parameters"
---

<p>Bread::Board::Service::WithParameters – Services with parameters</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This is a sub-role of Bread::Board::Service, for parameterized services. These are services that will instantiate different values depending on parameters that are passed to the &quot;get&quot; method. You can pass those parameters via the &quot;service_params&quot; attribute of &quot;Bread::Board::Dependency&quot;, or via the &quot;inflate&quot; method of &quot;Bread::Board::Service::Deferred::Thunk&quot;.</p> <h2>ATTRIBUTES</h2> <h3>&quot;parameters&quot;</h3>
<p>Read-only hashref, will be passed as-is to &quot;MooseX::Params::Validate&quot;'s &quot;validated_hash&quot;, so you can use things like &quot;optional&quot; and &quot;default&quot; in addition to type constraints:</p>

<pre>  service something =&gt; (
    class =&gt; 'Thing',
    parameters =&gt; {
       type =&gt; { isa =&gt; 'Str', default =&gt; 'text' },
    },
  );
</pre>
<p>This attribute uses coercions on &quot;Bread::Board::Service::Parameters&quot; so that you can also say:</p>

<pre>  service something =&gt; (
    class =&gt; 'Thing',
    parameters =&gt; ['type'],
  );
</pre>
<p>and it will be equivalent to:</p>

<pre>  service something =&gt; (
    class =&gt; 'Thing',
    parameters =&gt; {
       type =&gt; { optional =&gt; 0 },
    },
  );
</pre> <h2>METHODS</h2> <h3>&quot;has_parameters&quot;</h3>
<p>Predicate for the &quot;parameters&quot; attribute.</p> <h3>&quot;has_parameter_defaults&quot;</h3>
<p>Returns true if any of the &quot;parameters&quot; have a &quot;default&quot; value.</p> <h3>&quot;has_required_parameters&quot;</h3>
<p>Returns true if any of the &quot;parameters&quot; does <i>not</i> have &quot;optional&quot; set to true.</p> <h3>&quot;check_parameters&quot;</h3>
<pre>  my %parameters = $service-&gt;check_parameters(name1=&gt;$value1,name2=&gt;$value2);
  my %parameters = $service-&gt;check_parameters({name1=&gt;$value1,name2=&gt;$value2});
</pre>
<p>If any &quot;parameters&quot; are defined, this function validates its arguments against the parameters' definitions (using MooseX::Params::Validate). It will die if the validation fails, or return the validated parameters (including default value) if it succeeds.</p> <h3>&quot;get&quot;</h3>
<p><i>Before</i> the &quot;get&quot; method, arguments to &quot;get&quot; are passed through &quot;check_parameters&quot; and added to the &quot;params&quot; hashref. <i>After</i> the &quot;get&quot; method, those keys/values will be removed. In practice, this makes all parameters available to the actual &quot;get&quot; method body.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
