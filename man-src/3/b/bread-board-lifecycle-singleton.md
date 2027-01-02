---
title: "Bread::Board::LifeCycle::Singleton(3)"
name: "bread-board-lifecycle-singleton"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-lifecycle-singleton/"
description: "Bread::Board::LifeCycle::Singleton – service role for singleton lifecycle"
---

<p>Bread::Board::LifeCycle::Singleton – service role for singleton lifecycle</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>DESCRIPTION</h2>
<p>Sub-role of Bread::Board::LifeCycle, this role defines the &quot;singleton&quot; lifecycle for a service. The &quot;get&quot; method will only do its work the first time it is invoked; subsequent invocations will return the same object.</p> <h2>ATTRIBUTES</h2> <h3>&quot;instance&quot;</h3>
<p>The object build by the last call to &quot;get&quot; to actually do any work, and returned by any subsequent call to &quot;get&quot;.</p> <h2>METHODS</h2> <h3>&quot;get&quot;</h3>
<p>The first time this is called (or the first time after calling &quot;flush_instance&quot;), the actual &quot;get&quot; method will be invoked, and its return value cached in the &quot;instance&quot; attribute. The value of that attribute will always be returned, so you can call &quot;get&quot; as many time as you need, and always receive the same instance.</p> <h3>&quot;has_instance&quot;</h3>
<p>Predicate for the &quot;instance&quot; attribute.</p> <h3>&quot;flush_instance&quot;</h3>
<p>Clearer for the &quot;instance&quot; attribute. Clearing the attribute will cause the next call to &quot;get&quot; to instantiate a new object.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
