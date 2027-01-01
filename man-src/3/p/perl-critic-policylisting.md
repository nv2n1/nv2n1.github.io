---
title: "Perl::Critic::PolicyListing(3)"
name: "perl-critic-policylisting"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policylisting/"
description: "Perl::Critic::PolicyListing – Display minimal information about Policies."
---

<p>Perl::Critic::PolicyListing – Display minimal information about Policies.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class that formats a set of Policy objects for pretty-printing. There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( -policies =&gt; \@POLICY_OBJECTS )&quot;</dt> 
<dd>Returns a reference to a new &quot;Perl::Critic::PolicyListing&quot; object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>to_string()</b></dt> 
<dd>Returns a string representation of this &quot;PolicyListing&quot;. See &quot;OVERLOADS&quot; for more information.</dd>
</dl> <h2>OVERLOADS</h2>
<p>When a Perl::Critic::PolicyListing is evaluated in string context, it produces a one-line summary of the default severity, policy name, and default themes for each Perl::Critic::Policy object that was given to the constructor of this &quot;PolicyListing&quot;.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
