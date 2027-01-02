---
title: "MooseX::SemiAffordanceAccessor::Role::Attribute(3)"
name: "moosex-semiaffordanceaccessor-role-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-semiaffordanceaccessor-role-attribute/"
description: "MooseX::SemiAffordanceAccessor::Role::Attribute – This meta trait is applied to attributes in order to change writer names"
---

<p>MooseX::SemiAffordanceAccessor::Role::Attribute – This meta trait is applied to attributes in order to change writer names</p> <h2>VERSION</h2>
<p>version 0.10</p>  <h2>DESCRIPTION</h2>
<p>This role applies a method modifier to the &quot;_process_options()&quot; method, and tweaks the reader and writer parameters so that they follow the semi-affordance naming style.</p>

<pre>  Moose::Util::MetaRole::apply_metaclass_roles(
      for_class =&gt; $p{for_class},
      attribute_metaclass_roles =&gt;
          ['MooseX::SemiAffordanceAccessor::Role::Attribute'],
  );
</pre> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
