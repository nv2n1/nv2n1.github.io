---
title: "MooX::Types::MooseLike(3)"
name: "moox-types-mooselike"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-types-mooselike/"
description: "MooX::Types::MooseLike – some Moosish types and a type builder"
---

<p>MooX::Types::MooseLike – some Moosish types and a type builder</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Types;
  use MooX::Types::MooseLike;
  use base qw(Exporter);
  our @EXPORT_OK = ();
  # Define some types
  my $defs = [{
    name =&gt; 'MyType',
    test =&gt; sub { predicate($_[0]) },
    message =&gt; sub { "$_[0] is not the type we want!" }
  },
  {
    name =&gt; 'VarChar',
    test =&gt; sub {
      my ($value, $param) = @_;
      length($value) &lt;= $param;
    },
    message =&gt; sub { "$_[0] is too large! It should be less than or equal to $_[1]." }
  }];
  # Make the types available - this adds them to @EXPORT_OK automatically.
  MooX::Types::MooseLike::register_types($defs, __PACKAGE__);
  ...
  # Somewhere in code that uses the type
  package MyApp::Foo;
  use Moo;
  use MyApp::Types qw(MyType VarChar);
  has attribute =&gt; (
    is  =&gt; 'ro',
    isa =&gt; MyType,
  );
  has string =&gt; (
    is  =&gt; 'ro',
    isa =&gt; VarChar[25]
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a possibility to build your own set of Moose-like types. These custom types can then be used to describe fields in Moo-based classes.</p>
<p>See MooX::Types::MooseLike::Base for a list of available base types. Its source also provides an example of how to build base types, along with both parameterizable and non-parameterizable.</p> <h2>FUNCTIONS</h2> <h3>register_types</h3>
<p><b>register_types( types, package, moose_namespace )</b></p>
<p>Install the given types within the package. This makes the types automatically exportable by adding them to @EXPORT_OK of the package. Types are expected to be an array ref where every type is of the following format:</p>

<pre>  {
    name            =&gt; 'MyType',
    test            =&gt; sub { check_the_value_somehow($_[0]) },
    message         =&gt; sub { &quot;$_[0] is not the type we want!&quot; },
    subtype_of      =&gt; 'SomeParentType',           # Optional
    from            =&gt; 'Some::Parent::CoolTypes',  # Optional
    parameterizable =&gt; sub { ... },                # Optional
    inflate         =&gt; sub { ... },                # Optional
  }
</pre>
<p>A type can be declared with a reference (<i>subtype_of</i>) to some previously declared type. In this case the new type will inherit the behaviour of the referenced type.</p>
<p>The referenced type can come either from the same package or from a third party package:</p>

<pre>  MooX::Types::MooseLike::register_types([{
    name       =&gt; 'GreaterThan10',
    subtype_of =&gt; 'Int',
    from       =&gt; 'MooX::Types::MooseLike::Base',
    test       =&gt; sub { $_[0] &gt; 10 },
    message    =&gt; sub { 'not greater than 10' },
  }], __PACKAGE__);
  MooX::Types::MooseLike::register_types([{
    name       =&gt; 'Between10And20',
    subtype_of =&gt; 'GreaterThan10',
    from       =&gt; __PACKAGE__,
    test       =&gt; sub { $_[0] &lt; 20 },
    message    =&gt; sub { 'not an integer between 10 and 20' },
  }], __PACKAGE__);
  MooX::Types::MooseLike::register_types([{
    name       =&gt; 'Between10And30',
    subtype_of =&gt; GreaterThan10(),
    test       =&gt; sub { $_[0] &lt; 30 },
    message    =&gt; sub { 'not an integer between 10 and 30' },
  }], __PACKAGE__);
</pre> <h3>exception_message</h3>
<p><b>exception_message( value, part_of_the_exception_string )</b></p>
<p>Helper function to be used in a type definition:</p>

<pre>  {
    ...
    message =&gt; sub { return exception_message($_[0], 'a HashRef' },
    ...
  }
</pre>
<p>In the event of &lt;value&gt; mismatching the type constraints it produces the message:</p>

<pre>  &quot;&lt;value&gt; is not a HashRef!&quot;
</pre> <h3>inflate_type</h3>
<p><b>inflate_type( coderef )</b></p>
<p>Inflates the type to a Moose type. Requires Moose.</p> <h2>SEE ALSO</h2>
<p>MooX::Types::MooseLike::Numeric - an example of building subtypes.</p>
<p>MooX::Types::SetObject - an example of building parameterized types.</p>
<p>MooX::Types::MooseLike::Email, MooX::Types::MooseLike::DateTime</p>
<p>Type::Tiny - another implementation of type constraints. Compatible with Moo, Moose and Mouse.</p> <h2>AUTHOR</h2>
<p>mateu - Mateu X. Hunter (cpan:MATEU) &lt;hunter@missoula.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@googlemail.com&gt;</p>
<p>Matt Phillips (cpan:MATTP) &lt;mattp@cpan.org&gt;</p>
<p>Arthur Axel fREW Schmidt (cpan:FREW) &lt;frioux@gmail.com&gt;</p>
<p>Toby Inkster (cpan:TOBYINK) &lt;tobyink@cpan.org&gt;</p>
<p>Graham Knop (cpan:HAARG) &lt;haarg@cpan.org&gt;</p>
<p>Dmitry Matrosov (cpan:AMIDOS) &lt;amidos@amidos.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2015 the MooX::Types::MooseLike &quot;AUTHOR&quot; and <br/> &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
