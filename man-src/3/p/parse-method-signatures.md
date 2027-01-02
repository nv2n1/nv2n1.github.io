---
title: "Parse::Method::Signatures(3)"
name: "parse-method-signatures"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-method-signatures/"
description: "Parse::Method::Signatures – Perl6 like method signature parser"
---

<p>Parse::Method::Signatures – Perl6 like method signature parser</p> <h2>DESCRIPTION</h2>
<p>Inspired by Perl6::Signature but streamlined to just support the subset deemed useful for TryCatch and MooseX::Method::Signatures.</p> <h2>TODO</h2>
<ul> <li>Document the parameter return types.</li> <li>Probably lots of other things</li>
</ul> <h2>METHODS</h2>
<p>There are only two public methods to this module, both of which should be called as class methods. Both methods accept either a single (non-ref) scalar as the value for the &quot;input&quot; attribute, or normal new style arguments (hash or hash-ref).</p> <h3>signature</h3>
<pre> my $sig = Parse::Method::Signatures-&gt;signature( '(Str $foo)' )
</pre>
<p>Attempts to parse the (bracketed) method signature. Returns a value or croaks on error.</p> <h3>param</h3>
<pre>  my $param = Parse::Method::Signatures-&gt;param( 'Str $foo where { length($_) &lt; 10 }')
</pre>
<p>Attempts to parse the specification for a single parameter. Returns value or croaks on error.</p> <h2>ATTRIBUTES</h2>
<p>All the attributes on this class are read-only.</p> <h3>input</h3>
<p><b>Type:</b> Str</p>
<p>The string to parse.</p> <h3>offset</h3>
<p><b>Type:</b> Int</p>
<p>Offset into &quot;input&quot; at which to start parsing. Useful for using with Devel::Declare linestring</p> <h3>signature_class</h3>
<p><b>Default:</b> Parse::Method::Signatures::Sig</p>
<p><b>Type:</b> Str (loaded on demand class name)</p> <h3>param_class</h3>
<p><b>Default:</b> Parse::Method::Signatures::Param</p>
<p><b>Type:</b> Str (loaded on demand class name)</p> <h3>type_constraint_class</h3>
<p><b>Default:</b> Parse::Method::Signatures::TypeConstraint</p>
<p><b>Type:</b> Str (loaded on demand class name)</p>
<p>Class that is used to turn the parsed type constraint into an actual Moose::Meta::TypeConstraint object.</p> <h3>from_namespace</h3>
<p><b>Type:</b> ClassName</p>
<p>Let this module know which package it is parsing signatures form. This is entirely optional, and the only effect is has is on parsing type constraints.</p>
<p>If this attribute is set it is passed to &quot;type_constraint_class&quot; which can use it to introspect the package (commonly for MooseX::Types exported types). See &quot;find_registered_constraint&quot; in Parse::Method::Signature::TypeConstraints for more details.</p> <h3>type_constraint_callback</h3>
<p><b>Type:</b> CodeRef</p>
<p>Passed to the constructor of &quot;type_constraint_class&quot;. Default implementation of this callback asks Moose for a type constrain matching the name passed in. If you have more complex requirements, such as parsing types created by MooseX::Types then you will want a callback similar to this:</p>

<pre> # my $target_package defined elsewhere.
 my $tc_cb = sub {
   my ($pms_tc, $name) = @_;
   my $code = $target_package-&gt;can($name);
   $code ? eval { $code-&gt;() } 
         : $pms_tc-&gt;find_registered_constraint($name);
 }
</pre>
<p>Note that the above example is better provided by providing the &quot;from_namespace&quot; attribute.</p> <h2>CAVEATS</h2>
<p>Like Perl6::Signature, the parsing of certain constructs is currently only a 'best effort' - specifically default values and where code blocks might not successfully for certain complex cases. Patches/Failing tests welcome.</p>
<p>Additionally, default value specifications are not evaluated which means that no such lexical or similar errors will not be produced by this module. Constant folding will also not be performed.</p>
<p>There are certain constructs that are simply too much hassle to avoid when the work around is simple. Currently the only cases that are known to parse wrong are when using anonymous variables (i.e. just sigils) in unpacked arrays. Take the following example:</p>

<pre> method foo (ArrayRef [$, $], $some_value_we_care_about) {
</pre>
<p>In this case the $] is treated as one of perl's magic variables (specifically, the patch level of the Perl interpreter) rather than a &quot;$&quot; followed by a &quot;]&quot; as was almost certainly intended. The work around for this is simple: introduce a space between the characters:</p>

<pre> method foo (ArrayRef [ $, $ ], $some_value_we_care_about) {
</pre>
<p>The same applies</p> <h2>AUTHOR</h2>
<p>Ash Berlin &lt;ash@cpan.org&gt;.</p>
<p>Thanks to Florian Ragwitz &lt;rafl@debian.org&gt;.</p>
<p>Many thanks to Piers Cawley to showing me the way to refactor my spaghetti code into something more manageable.</p> <h2>SEE ALSO</h2>
<p>Devel::Declare which is used by most modules that use this (currently by all modules known to the author.)</p>
<p>&lt;http://github.com/ashb/trycatch/tree&gt;.</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p>
<p>This distribution copyright 2008-2009, Ash Berlin &lt;ash@cpan.org&gt;</p>
