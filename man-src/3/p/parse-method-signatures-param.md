---
title: "Parse::Method::Signatures::Param(3)"
name: "parse-method-signatures-param"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-method-signatures-param/"
description: "Parse::Method::Signatures::Param – a parsed parameter from a signature"
---

<p>Parse::Method::Signatures::Param – a parsed parameter from a signature</p> <h2>ATTRIBUTES</h2>
<p>All attributes of this class are read-only.</p> <h3>required</h3>
<p>Is this parameter required (true) or optional (false)?</p> <h3>sigil</h3>
<p>The effective sigil ('$', '@' or '%') of this parameter.</p> <h3>type_constraints</h3>
<p><b>Type:</b> Parse::Method::Signatures::TypeConstraint</p><p><b>Predicate:</b> has_type_constraints</p> <p>Representation of the type constraint for this parameter. Most commonly you will just call &quot;meta_type_constraint&quot; and not access this attribute directly.</p> <h3>default_value</h3>
<p><b>Type:</b> Str</p><p><b>Predicate:</b> has_default_value</p> <p>A string that should be eval'd or injected to get the default value for this parameter. For example:</p>

<pre> $name = 'bar'
</pre>
<p>Would give a default_value of &quot;'bar'&quot;.</p> <h3>constraints</h3>
<p><b>Type:</b> ArrayRef[Str]</p><p><b>Predicate:</b> has_constraints</p> <p>&quot;where&quot; constraints for this type. Each member of the array a the string (including enclosing braces) of the where constraint block.</p> <h3>param_traits</h3>
<p><b>Type:</b> ArrayRef[ Tupple[Str,Str] ]</p><p><b>Predicate:</b> has_traits</p> <p>Traits that this parameter is declared to have. For instance</p>

<pre> $foo does coerce
</pre>
<p>would have a trait of</p>

<pre> ['does', 'coerce']
</pre> <h2>METHODS</h2> <h3>to_string</h3> <h3>meta_type_constraint</h3>
<p>Get the Moose::Meta::TypeConstraint for this parameter. Check first that the type has a type constraint:</p>

<pre> $tc = $param-&gt;meta_type_constraint if $param-&gt;has_type_constraints;
</pre> <h2>SEE ALSO</h2>
<p>Parse::Method::Signatures.</p> <h2>AUTHORS</h2>
<p>Ash Berlin &lt;ash@cpan.org&gt;.</p>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;.</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p>
