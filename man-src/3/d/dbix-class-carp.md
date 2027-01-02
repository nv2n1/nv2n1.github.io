---
title: "DBIx::Class::Carp(3)"
name: "dbix-class-carp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-carp/"
description: "DBIx::Class::Carp – Provides advanced Carp::Clan-like warning functions for DBIx::Class internals"
---

<p>DBIx::Class::Carp – Provides advanced Carp::Clan-like warning functions for DBIx::Class internals</p> <h2>DESCRIPTION</h2>
<p>Documentation is lacking on purpose - this an experiment not yet fit for mass consumption. If you use this do not count on any kind of stability, in fact don't even count on this module's continuing existence (it has been noindexed for a reason).</p>
<p>In addition to the classic interface:</p>

<pre>  use DBIx::Class::Carp '^DBIx::Class'
</pre>
<p>this module also supports a class-data based way to specify the exclusion regex. A message is only carped from a callsite that matches neither the closed over string, nor the value of &quot;_skip_namespace_frames&quot; as declared on any callframe already skipped due to the same mechanism. This is to ensure that intermediate callsites can declare their own additional skip-namespaces.</p> <h2>CLASS ATTRIBUTES</h2> <h3>_skip_namespace_frames</h3>
<p>A classdata attribute holding the stringified regex matching callsites that should be skipped by the carp methods below. An empty string &quot;q{}&quot; is treated like no setting/&quot;undef&quot; (the distinction is necessary due to semantics of the class data accessors provided by Class::Accessor::Grouped)</p> <h2>EXPORTED FUNCTIONS</h2>
<p>This module export the following 3 functions. Only warning related &quot;carp*&quot; is being handled here, for &quot;croak&quot;-ing you must use &quot;throw_exception&quot; in DBIx::Class::Schema or DBIx::Class::Exception.</p> <h3>carp</h3>
<p>Carps message with the file/line of the first callsite not matching &quot;_skip_namespace_frames&quot; nor the closed-over arguments to &quot;use DBIx::Class::Carp&quot;.</p> <h3>carp_unique</h3>
<p>Like &quot;carp&quot; but warns once for every distinct callsite (subject to the same ruleset as &quot;carp&quot;).</p> <h3>carp_once</h3>
<p>Like &quot;carp&quot; but warns only once for the life of the perl interpreter (regardless of callsite).</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
