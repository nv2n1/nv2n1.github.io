---
title: "MooseX::AttributeShortcuts::Trait::Attribute::HasAnonBuilder(3)"
name: "moosex-attributeshortcuts-trait-attribute-hasanonbuilder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributeshortcuts-trait-attribute-hasanonbuilder/"
description: "MooseX::AttributeShortcuts::Trait::Attribute::HasAnonBuilder – Attributes, etc, common to both the role-attribute and attribute traits"
---

<p>MooseX::AttributeShortcuts::Trait::Attribute::HasAnonBuilder – Attributes, etc, common to both the role-attribute and attribute traits</p> <h2>VERSION</h2>
<p>This document describes version 0.037 of MooseX::AttributeShortcuts::Trait::Attribute::HasAnonBuilder - released November 20, 2017 as part of MooseX-AttributeShortcuts.</p> <h2>DESCRIPTION</h2>
<p>This is a role containing the elements common to both the role attribute trait and attribute trait of MooseX::AttributeShortcuts.</p> <h2>ATTRIBUTES</h2> <h3>anon_builder</h3>
<p>CodeRef, read-only. Stores the code reference that will become the attribute's builder. This code reference will be installed in the role or class as a method, as appropriate.</p> <h3>anon_builder_installed</h3>
<p>Boolean, read-only. If true, the code reference in &quot;anon_builder&quot; has been installed as a method.</p> <h2>METHODS</h2> <h3>has_anon_builder</h3>
<p>Predicate for &quot;anon_builder&quot;.</p> <h2>SEE ALSO</h2>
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
