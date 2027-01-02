---
title: "Declare::Constraints::Simple(3)"
name: "declare-constraints-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple/"
description: "Declare::Constraints::Simple – Declarative Validation of Data Structures"
---

<p>Declare::Constraints::Simple – Declarative Validation of Data Structures</p> <h2>SYNOPSIS</h2>
<pre><code>  use Declare::Constraints::Simple-All;
  my $profile = IsHashRef(
                    -keys   =&gt; HasLength,
                    -values =&gt; IsArrayRef( IsObject ));
  my $result1 = $profile-&gt;(undef);
  print $result1-&gt;message, "\n";    # 'Not a HashRef'
  my $result2 = $profile-&gt;({foo =&gt; [23]});
  print $result2-&gt;message, "\n";    # 'Not an Object'
  print $result2-&gt;path, "\n";       
                    # 'IsHashRef[val foo].IsArrayRef[0].IsObject'</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this module is to provide an easy way to build a profile to validate a data structure. It does this by giving you a set of declarative keywords in the importing namespace.</p> <h2>USAGE</h2>
<p>This is just a brief intro. For details read the documents mentioned in &quot;SEE ALSO&quot;.</p> <h3>Constraint Import</h3>
<pre>  use Declare::Constraints::Simple-All;
</pre>
<p>The above command imports all constraint generators in the library into the current namespace. If you want only a selection, use &quot;only&quot;:</p>

<pre>  use Declare::Constraints::Simple
      Only =&gt; qw(IsInt Matches And);
</pre>
<p>You can find all constraints (and constraint-like generators, like operators. In fact, &quot;And&quot; above is an operator. They're both implemented equally, so the distinction is a merely philosophical one) documented in the Declare::Constraints::Simple::Library pod. In that document you will also find the exact parameters for their usage, so this here is just a brief Intro and not a coverage of all possibilities.</p> <h3>Building a Profile</h3>
<p>You can use these constraints by building a tree that describes what data structure you expect. Every constraint can be used as sub-constraint, as parent, if it accepts other constraints, or stand-alone. If you'd just say</p>

<pre>  my $check = IsInt;
  print &quot;yes!\n&quot; if $check-&gt;(23);
</pre>
<p>it will work too. This also allows predefining tree segments, and nesting them:</p>

<pre>  my $id_to_objects = IsArrayRef(IsObject);
</pre>
<p>Here $id_to_objects would give it's OK on an array reference containing a list of objects. But what if we now decide that we actually want a hashref containing two lists of objects? Behold:</p>

<pre>  my $object_lists = 
    IsHashRef( HasAllKeys( qw(good bad) ),
               OnHashKeys( good =&gt; $id_to_objects,
                           bad  =&gt; $id_to_objects ));
</pre>
<p>As you can see, constraints like &quot;IsArrayRef&quot; and &quot;IsHashRef&quot; allow you to apply constraints to their keys and values. With this, you can step down in the data structure.</p> <h3>Applying a Profile to a Data Structure</h3>
<p>Constraints return just code references that can be applied to one value (and only one value) like this:</p>

<pre>  my $result = $object_lists-&gt;($value);
</pre>
<p>After this call $result contains a Declare::Constraints::Simple::Result object. The first think one wants to know is if the validation succeeded:</p>

<pre>  if ($result-&gt;is_valid) { ... }
</pre>
<p>This is pretty straight forward. To shorten things the result object also overloads it's &quot;bool&quot;ean context. This means you can alternatively just say</p>

<pre>  if ($result) { ... }
</pre>
<p>However, if the result indicates a invalid data structure, we have a few options to find out what went wrong. There's a human parsable message in the &quot;message&quot; accessor. You can override these by forcing it to a message in a subtree with the &quot;Message&quot; declaration. The &quot;stack&quot; contains the name of the chain of constraints up to the point of failure.</p>
<p>You can use the &quot;path&quot; accessor for a joined string path representing the stack.</p> <h3>Creating your own Libraries</h3>
<p>You can declare a package as a library with</p>

<pre>  use Declare::Constraints::Simple-Library;
</pre>
<p>which will install the base class and helper methods to define constraints. For a complete list read the documentation in Declare::Constraints::Simple::Library::Base. You can use other libraries as base classes to include their constraints in your export possibilities. This means that with a package setup like</p>

<pre>  package MyLibrary;
  use warnings;
  use strict;
  use Declare::Constraints::Simple-Library;
  use base 'Declare::Constraints::Simple::Library';
  constraint 'MyConstraint',
    sub { return _result(($_[0] &gt;= 12), 'Value too small') };
  1;
</pre>
<p>you can do</p>

<pre>  use MyLibrary-All;
</pre>
<p>and have all constraints, from the default library and yours from above, installed into your requesting namespace. You can override a constraint just by redeclaring it in a subclass.</p> <h3>Scoping</h3>
<p>Sometimes you want to validate parts of a data structure depending on another part of it. As of version 2.0 you can declare scopes and store results in them. Here is a complete example:</p>

<pre>  my $constraint =
    Scope('foo',
      And(
        HasAllKeys( qw(cmd data) ),
        OnHashKeys( 
          cmd =&gt; Or( SetResult('foo', 'cmd_a',
                       IsEq('FOO_A')),
                     SetResult('foo', 'cmd_b',
                       IsEq('FOO_B')) ),
          data =&gt; Or( And( IsValid('foo', 'cmd_a'),
                           IsArrayRef( IsInt )),
                      And( IsValid('foo', 'cmd_b'),
                           IsRegex )) )));
</pre>
<p>This profile would accept a hash references with the keys &quot;cmd&quot; and &quot;data&quot;. If &quot;cmd&quot; is set to &quot;FOO_A&quot;, then &quot;data&quot; has to be an array ref of integers. But if &quot;cmd&quot; is set to &quot;FOO_B&quot;, a regular expression is expected.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple::Library, Declare::Constraints::Simple::Result, Declare::Constraints::Simple::Base, Module::Install</p> <h2>REQUIRES</h2>
<p>Carp::Clan, aliased, Class::Inspector, Scalar::Util, overload and Test::More (for build).</p> <h2>TODO</h2>
<ul> <li>Examples.</li> <li>A list of questions that might come up, together with their answers.</li> <li>A &quot;Custom&quot; constraint that takes a code reference.</li> <li>Create stack objects that stringify to the current form, but can hold more data.</li> <li>Give the &quot;Message&quot; constraint the ability to get the generated constraint inserted in the message. A possibility would be to replace __Value__ and __Message__. It might also accept code references, which return strings.</li> <li>Allow the &quot;IsCodeRef&quot; constraint to accept further constraints. One might like to check, for example, the refaddr of a closure.</li> <li>A &quot;Captures&quot; constraint that takes a regex and can apply other constraints to the matches.</li> <li>???</li> <li>Profit.</li>
</ul> <h2>INSTALLATION</h2>
<pre>  perl Makefile.PL
  make
  make test
  make install
</pre>
<p>For details read Module::Install.</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
