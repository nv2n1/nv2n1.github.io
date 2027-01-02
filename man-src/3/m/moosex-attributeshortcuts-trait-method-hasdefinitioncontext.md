---
title: "MooseX::AttributeShortcuts::Trait::Method::HasDefinitionContext(3)"
name: "moosex-attributeshortcuts-trait-method-hasdefinitioncontext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributeshortcuts-trait-method-hasdefinitioncontext/"
description: "MooseX::AttributeShortcuts::Trait::Method::HasDefinitionContext – Trait for method metaclasses that have definition contexts"
---

<p>MooseX::AttributeShortcuts::Trait::Method::HasDefinitionContext – Trait for method metaclasses that have definition contexts</p> <h2>VERSION</h2>
<p>This document describes version 0.037 of MooseX::AttributeShortcuts::Trait::Method::HasDefinitionContext - released November 20, 2017 as part of MooseX-AttributeShortcuts.</p> <h2>DESCRIPTION</h2>
<p>This is a method metaclass trait that allows inline builder methods to be associated with their attribute, and to take on a definition context. This additional information will allow inline builders to be more readily identified and associated with their owning attributes.</p> <h2>ATTRIBUTES</h2> <h3>definition_context</h3>
<p>Read only, required, must be a reference to a hash.</p>
<p>This is the definition context of this method; e.g. where it was defined and to what.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>MooseX::AttributeShortcuts</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/moosex-attributeshortcuts/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2015, 2014, 2013, 2012, 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
