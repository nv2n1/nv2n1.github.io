---
title: "Scalar::Does(3)"
name: "scalar-does"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalar-does/"
description: "Scalar::Does – like ref() but useful"
---

<p>Scalar::Does – like ref() but useful</p> <h2>SYNOPSIS</h2>
<pre><code>  use Scalar::Does qw( -constants );
  
  my $object = bless {}, 'Some::Class';
  
  does($object, 'Some::Class');   # true
  does($object, '%{}');           # true
  does($object, HASH);            # true
  does($object, ARRAY);           # false</code></pre><h2>DESCRIPTION</h2>
<p>It has long been noted that Perl would benefit from a does() built-in. A check that &quot;ref($thing) eq 'ARRAY'&quot; doesn't allow you to accept an object that uses overloading to provide an array-like interface.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;does($scalar, $role)&quot;</dt> 
<dd>Checks if a scalar is capable of performing the given role. The following (case-sensitive) roles are predefined:</dd>
</dl> <ul> <li><b>SCALAR</b> or <b>${}</b> <p>Checks if the scalar can be used as a scalar reference.</p> <p>Note: this role does not check whether a scalar is a scalar (which is obviously true) but whether it is a reference to another scalar.</p> </li> <li><b>ARRAY</b> or <b>@{}</b> <p>Checks if the scalar can be used as an array reference.</p> </li> <li><b>HASH</b> or <b>%{}</b> <p>Checks if the scalar can be used as a hash reference.</p> </li> <li><b>CODE</b> or <b>&amp;{}</b> <p>Checks if the scalar can be used as a code reference.</p> </li> <li><b>GLOB</b> or <b>*{}</b> <p>Checks if the scalar can be used as a glob reference.</p> </li> <li><b>REF</b> <p>Checks if the scalar can be used as a ref reference (i.e. a reference to another reference).</p> </li> <li><b>LVALUE</b> <p>Checks if the scalar is a reference to a special lvalue (e.g. the result of &quot;substr&quot; or &quot;splice&quot;).</p> </li> <li><b>IO</b> or <b>&lt;&gt;</b> <p>Uses IO::Detect to check if the scalar is a filehandle or file-handle-like object.</p> <p>(The &quot;&lt;&gt;&quot; check is slightly looser, allowing objects which overload &quot;&lt;&gt;&quot;, though overloading &quot;&lt;&gt;&quot; well can be a little tricky.)</p> </li> <li><b>VSTRING</b> <p>Checks if the scalar is a vstring reference.</p> </li> <li><b>FORMAT</b> <p>Checks if the scalar is a format reference.</p> </li> <li><b>Regexp</b> or <b>qr</b> <p>Checks if the scalar can be used as a quoted regular expression.</p> </li> <li><b>bool</b> <p>Checks if the scalar can be used as a boolean. (It's pretty rare for this to not be true.)</p> </li> <li><b>&quot;&quot;</b> <p>Checks if the scalar can be used as a string. (It's pretty rare for this to not be true.)</p> </li> <li><b>0+</b> <p>Checks if the scalar can be used as a number. (It's pretty rare for this to not be true.)</p> <p>Note that this is far looser than &quot;looks_like_number&quot; from Scalar::Util. For example, an unblessed arrayref can be used as a number (it numifies to its reference address); the string &quot;Hello World&quot; can be used as a number (it numifies to 0).</p> </li> <li><b>~~</b> <p>Checks if the scalar can be used on the right hand side of a smart match.</p> </li>
</ul> <p>If the given <i>role</i> is blessed, and provides a &quot;check&quot; method, then &quot;does&quot; delegates to that.</p>
<p>Otherwise, if the scalar being tested is blessed, then &quot;$scalar-&gt;DOES($role)&quot; is called, and &quot;does&quot; returns true if the method call returned true.</p>
<p>If the scalar being tested looks like a Perl class name, then &quot;$scalar-&gt;DOES($role)&quot; is also called, and the string &quot;0E0&quot; is returned for success, which evaluates to 0 in a numeric context but true in a boolean context.</p> <dl> 
<dt>does($role)</dt> 
<dd>Called with a single argument, tests $_. Yes, this works with lexical $_.  <pre>  given ($object) {
     when(does ARRAY)  { ... }
     when(does HASH)   { ... }
  }
    </pre> <p>Note: in Scalar::Does 0.007 and below the single-argument form of &quot;does&quot; returned a curried coderef. This was changed in Scalar::Does 0.008.</p> </dd> 
<dt>&quot;overloads($scalar, $role)&quot;</dt> 
<dd>A function &quot;overloads&quot; (which just checks overloading) is also available.</dd> 
<dt>overloads($role)</dt> 
<dd>Called with a single argument, tests $_. Yes, this works with lexical $_. <p>Note: in Scalar::Does 0.007 and below the single-argument form of &quot;overloads&quot; returned a curried coderef. This was changed in Scalar::Does 0.008.</p> </dd> 
<dt>blessed($scalar), reftype($scalar), looks_like_number($scalar)</dt> 
<dd>For convenience, this module can also re-export these functions from Scalar::Util. &quot;looks_like_number&quot; is generally more useful than &quot;does($scalar, q[0+])&quot;.</dd> 
<dt>&quot;make_role $name, where { BLOCK }&quot;</dt> 
<dd>Returns an anonymous role object which can be used as a parameter to &quot;does&quot;. The block is arbitrary code which should check whether $_[0] does the role.</dd> 
<dt>&quot;where { BLOCK }&quot;</dt> 
<dd>Syntactic sugar for &quot;make_role&quot;. Compatible with the &quot;where&quot; function from Moose::Util::TypeConstraints, so don't worry about conflicts.</dd>
</dl> <h3>Constants</h3>
<p>The following constants may be exported for convenience:</p>
<dl> 
<dt>&quot;SCALAR&quot;</dt> 
 
<dt>&quot;ARRAY&quot;</dt> 
 
<dt>&quot;HASH&quot;</dt> 
 
<dt>&quot;CODE&quot;</dt> 
 
<dt>&quot;GLOB&quot;</dt> 
 
<dt>&quot;REF&quot;</dt> 
 
<dt>&quot;LVALUE&quot;</dt> 
 
<dt>&quot;IO&quot;</dt> 
 
<dt>&quot;VSTRING&quot;</dt> 
 
<dt>&quot;FORMAT&quot;</dt> 
 
<dt>&quot;REGEXP&quot;</dt> 
 
<dt>&quot;BOOLEAN&quot;</dt> 
 
<dt>&quot;STRING&quot;</dt> 
 
<dt>&quot;NUMBER&quot;</dt> 
 
<dt>&quot;SMARTMATCH&quot;</dt> 

</dl> <h3>Export</h3>
<p>By default, only &quot;does&quot; is exported. This module uses Exporter::Tiny, so functions can be renamed:</p>

<pre>  use Scalar::Does does =&gt; { -as =&gt; 'performs_role' };
</pre>
<p>Scalar::Does also plays some tricks with namespace::clean to ensure that any functions it exports to your namespace are cleaned up when you're finished with them. This ensures that if you're writing object-oriented code &quot;does&quot; and &quot;overloads&quot; will not be left hanging around as methods of your classes. Moose::Object provides a &quot;does&quot; method, and you should be able to use Scalar::Does without interfering with that.</p>
<p>You can import the constants (plus &quot;does&quot;) using:</p>

<pre>  use Scalar::Does -constants;
</pre>
<p>The &quot;make_role&quot; and &quot;where&quot; functions can be exported like this:</p>

<pre>  use Scalar::Does -make;
</pre>
<p>Or list specific functions/constants that you wish to import:</p>

<pre>  use Scalar::Does qw( does ARRAY HASH STRING NUMBER );
</pre> <h3>Custom Role Checks</h3>
<pre>  use Scalar::Does
    custom =&gt; { -as =&gt; 'does_array', -role =&gt; 'ARRAY' },
    custom =&gt; { -as =&gt; 'does_hash',  -role =&gt; 'HASH'  };
  
  does_array($thing);
  does_hash($thing);
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Scalar-Does&gt;.</p> <h2>SEE ALSO</h2>
<p>Scalar::Util.</p>
<p>&lt;http://perldoc.perl.org/5.10.0/perltodo.html#A-<b>does()</b>-built-in&gt;.</p> <h3>Relationship to Moose roles</h3>
<p>Scalar::Does is not dependent on Moose, and its role-checking is not specific to Moose's idea of roles, but it does work well with Moose roles.</p>
<p>Moose::Object overrides &quot;DOES&quot;, so Moose objects and Moose roles should &quot;just work&quot; with Scalar::Does.</p>

<pre>  {
    package Transport;
    use Moose::Role;
  }
  
  {
    package Train;
    use Moose;
    with qw(Transport);
  }
  
  my $thomas = Train-&gt;new;
  does($thomas, 'Train');          # true
  does($thomas, 'Transport');      # true
  does($thomas, Transport-&gt;meta);  # not yet supported!
</pre>
<p>Mouse::Object should be compatible enough to work as well.</p>
<p>See also: Moose::Role, Moose::Object, UNIVERSAL.</p> <h3>Relationship to Moose type constraints</h3>
<p>Moose::Meta::TypeConstraint objects, plus the constants exported by MooseX::Types libraries all provide a &quot;check&quot; method, so again, should &quot;just work&quot; with Scalar::Does. Type constraint strings are not supported however.</p>

<pre>  use Moose::Util::TypeConstraints qw(find_type_constraint);
  use MooseX::Types qw(Int);
  use Scalar::Does qw(does);
  
  my $int = find_type_constraint(&quot;Int&quot;);
  
  does( &quot;123&quot;, $int );     # true
  does( &quot;123&quot;, Int );      # true
  does( &quot;123&quot;, &quot;Int&quot; );    # false
</pre>
<p>Mouse::Meta::TypeConstraints and MouseX::Types should be compatible enough to work as well.</p>
<p>See also: Moose::Meta::TypeConstraint, Moose::Util::TypeConstraints, MooseX::Types, Scalar::Does::MooseTypes.</p> <h3>Relationship to Type::Tiny type constraints</h3>
<p>Types built with Type::Tiny and Type::Library can be used exactly as Moose type constraint objects above.</p>

<pre>  use Types::Standard qw(Int);
  use Scalar::Does qw(does);
  
  does(123, Int);   # true
</pre>
<p>In fact, Type::Tiny and related libraries are used extensively in the internals of Scalar::Does 0.200+.</p>
<p>See also: Type::Tiny, Types::Standard.</p> <h3>Relationship to Role::Tiny and Moo roles</h3>
<p>Roles using Role::Tiny 1.002000 and above provide a &quot;DOES&quot; method, so should work with Scalar::Does just like Moose roles. Prior to that release, Role::Tiny did not provide &quot;DOES&quot;.</p>
<p>Moo's role system is based on Role::Tiny.</p>
<p>See also: Role::Tiny, Moo::Role.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2014, 2017 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
