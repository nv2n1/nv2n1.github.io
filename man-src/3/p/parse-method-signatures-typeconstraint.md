---
title: "Parse::Method::Signatures::TypeConstraint(3)"
name: "parse-method-signatures-typeconstraint"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-method-signatures-typeconstraint/"
description: "Parse::Method::Signatures::TypeConstraint – turn parsed TC data into Moose TC object"
---

<p>Parse::Method::Signatures::TypeConstraint – turn parsed TC data into Moose TC object</p> <h2>DESCRIPTION</h2>
<p>Class used to turn PPI elements into Moose::Meta::TypeConstraint objects.</p> <h2>ATTRIBUTES</h2> <h3>tc</h3>
<p><b>Lazy Build.</b></p>
<p>The Moose::Meta::TypeConstraint object for this type constraint, built when requested. &quot;tc_callback&quot; will be called for each individual component type in turn.</p> <h3>tc_callback</h3>
<p><b>Type:</b> CodeRef</p><p><b>Default:</b> &quot;find_registered_constraint&quot;</p> <p>Callback used to turn type names into type objects. See &quot;type_constraint_callback&quot; in Parse::Method::Signatures for more details and an example.</p> <h3>from_namespace</h3>
<p><b>Type:</b> ClassName</p>
<p>If provided, then the default &quot;tc_callback&quot; will search for MooseX::Types in this package.</p> <h2>METHODS</h2> <h3>find_registered_constraint</h3>
<p>Will search for an imported MooseX::Types in &quot;from_namespace&quot; (if provided). Failing that it will ask the Moose::Meta::TypeConstraint::Registry for a type with the given name.</p>
<p>If all else fails, it will simple return the type as a string, so that Moose's auto-vivification of classnames to type will work.</p> <h3>to_string</h3>
<p>String representation of the type constraint, approximately as parsed.</p> <h2>SEE ALSO</h2>
<p>Parse::Method::Signatures, MooseX::Types, MooseX::Types::Util.</p> <h2>AUTHORS</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;.</p>
<p>Ash Berlin &lt;ash@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p>
