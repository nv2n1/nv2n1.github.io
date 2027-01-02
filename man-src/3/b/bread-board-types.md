---
title: "Bread::Board::Types(3)"
name: "bread-board-types"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-types/"
description: "Bread::Board::Types – types and coercions for Bread::Board"
---

<p>Bread::Board::Types – types and coercions for Bread::Board</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>This package defines types and coercions for Bread::Board.</p> <h2>TYPES</h2> <h3>&quot;Bread::Board::Container::SubContainerList&quot;</h3>
<p>A hashref mapping strings to instances of Bread::Board::Container or Bread::Board::Container::Parameterized.</p>
<p>Can be coerced from an arrayref of containers: the keys will be the containers' names.</p> <h3>&quot;Bread::Board::Container::ServiceList&quot;</h3>
<p>A hashref mapping strings to instances of Bread::Board::Service.</p>
<p>Can be coerced from an arrayref of services: the keys will be the services' names.</p> <h3>&quot;Bread::Board::Service::Dependencies&quot;</h3>
<p>Hashref mapping strings to instances of Bread::Board::Dependency.</p>
<p>The values of the hashref can be coerced in several different ways:</p>
<dl> 
<dt>a string</dt> 
<dd>will be interpreted as the &quot;service_path&quot;</dd> 
<dt>a hashref with a single key</dt> 
<dd>the key will be interpreted as a &quot;service_path&quot;, and the value as a hashref for &quot;service_params&quot;</dd> 
<dt>an arrayref</dt> 
<dd>each element will be interpreted as a dependency (possibly through all the coercions listed here); see below for an example</dd> 
<dt>a service object</dt> 
<dd>will be interpreted as a dependency on that service</dd> 
<dt>a dependency object</dt> 
<dd>will be taken as-is</dd>
</dl>
<p>Instead of a hashref of any of the above things, you can use an arrayref: it will be coerced to hashref, using the (coerced) dependencies' names as keys.</p>
<p><i>Examples</i></p>

<pre>   service foo =&gt; (
     class =&gt; 'Foo',
     dependencies =&gt; {
       { bar =&gt; { attribute =&gt; 12 } },
     },
   );
</pre>
<p>The service &quot;foo&quot; depends on the parameterized service &quot;bar&quot;, and &quot;bar&quot; will be instantiated passing the hashref &quot;{ attribute =&gt; 12 }&quot; to its &quot;get&quot; method.</p>

<pre>   service foo =&gt; (
     class =&gt; 'Foo',
     dependencies =&gt; {
       things =&gt; [ 'bar', 'baz' ],
     },
   );
</pre>
<p>The service &quot;foo&quot; depends on the services &quot;bar&quot; and &quot;baz&quot;, and when instantiating &quot;foo&quot;, its constructor will receive something like &quot;things =&gt; [ $instance_of_bar, $instance_of_baz ]&quot;.</p>

<pre>   service foo =&gt; (
     class =&gt; 'Foo',
     dependencies =&gt; {
       things =&gt; [
         { bar =&gt; { attribute =&gt; 12 } },
         { bar =&gt; { attribute =&gt; 27 } },
       ],
     },
   );
</pre>
<p>You can mix&amp;match the coercions! This &quot;foo&quot; will get two different instances of &quot;bar&quot; in its &quot;things&quot; attribute, each &quot;bar&quot; instantiated with a different value.</p> <h3>&quot;Bread::Board::Service::Parameters&quot;</h3>
<p>Hashref mapping strings to MooseX::Params::Validate specifications.</p>
<p>Can be coerced from an arrayref of strings:</p>

<pre>  [qw(a b c)]
</pre>
<p>becomes:</p>

<pre>  {
    a =&gt; { optional =&gt; 0 },
    b =&gt; { optional =&gt; 0 },
    c =&gt; { optional =&gt; 0 },
  }
</pre> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
