---
title: "Perl::Critic::ProfilePrototype(3)"
name: "perl-critic-profileprototype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-profileprototype/"
description: "Perl::Critic::ProfilePrototype – Generate an initial Perl::Critic profile."
---

<p>Perl::Critic::ProfilePrototype – Generate an initial Perl::Critic profile.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class that generates a prototype of a Perl::Critic profile (e.g. a <i>.perlcriticrc</i> file). There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( -policies =&gt; \@POLICY_OBJECTS )&quot;</dt> 
<dd>Returns a reference to a new &quot;Perl::Critic::ProfilePrototype&quot; object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>to_string()</b></dt> 
<dd>Returns a string representation of this &quot;ProfilePrototype&quot;. See &quot;OVERLOADS&quot; for more information.</dd>
</dl> <h2>OVERLOADS</h2>
<p>When a Perl::Critic::ProfilePrototype is evaluated in string context, it produces a multi-line summary of the policy name, default themes, and default severity for each Perl::Critic::Policy object that was given to the constructor of this &quot;ProfilePrototype&quot;. If the Policy supports an additional parameters, they will also be listed (but commented-out). The format is suitable for use as a <i>.perlcriticrc</i> file.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
