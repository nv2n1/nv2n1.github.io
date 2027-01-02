---
title: "Declare::Constraints::Simple::Library::Operators(3)"
name: "declare-constraints-simple-library-operators"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-operators/"
description: "Declare::Constraints::Simple::Library::Operators – Operators"
---

<p>Declare::Constraints::Simple::Library::Operators – Operators</p> <h2>SYNOPSIS</h2>
<pre><code>  # all hast to be valid
  my $and_constraint = And( IsInt,
                            Matches(qr/0$/) );
  # at least one has to be valid
  my $or_constraint = Or( IsInt, HasLength );
  # only one can be valid
  my $xor_constraint = XOr( IsClass, IsObject );
  # reverse validity
  my $not_an_integer = Not( IsInt );
  # case valid, validate 'bar' key depending on 'foo' keys value
  my $struct_prof = 
    And( IsHashRef,
         CaseValid( OnHashKeys(foo =&gt; IsEq("FooArray")),
                      OnHashKeys(bar =&gt; IsArrayRef),
                    OnHashKeys(foo =&gt; IsEq("FooHash")),
                      OnHashKeys(bar =&gt; IsHashRef) ));</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the frameworks operators. These constraint like elements act on the validity of passed constraints.</p> <h2>OPERATORS</h2> <h3>And(@constraints)</h3>
<p>Is true if all passed @constraints are true on the value. Returns the result of the first failing constraint.</p> <h3>Or(@constraints)</h3>
<p>Is true if at least one of the passed @contraints is true. Returns the last failing constraint's result if false.</p> <h3>XOr(@constraints)</h3>
<p>Valid only if a single one of the passed @constraints is valid. Returns the last failing constraint's result if false.</p> <h3>Not($constraint)</h3>
<p>This is valid if the passed $constraint is false. The main purpose of this operator is to allow the easy reversion of a constraint's trueness.</p> <h3>CaseValid($test, $conseq, $test2, $conseq2, ...)</h3>
<p>This runs every given $test argument on the value, until it finds one that returns true. If none is found, false is returned. On a true result, however, the corresponding $conseq constraint is applied to the value and it's result returned. This allows validation depending on other properties of the value:</p>

<pre>  my $flexible = CaseValid( IsArrayRef,
                              And( HasArraySize(1,5), 
                                   OnArrayElements(0 =&gt; IsInt) ),
                            IsHashRef,
                              And( HasHashElements(qw( head tail )),
                                   OnHashKeys(head =&gt; IsInt) ));
</pre>
<p>Of course, you could model most of it probably with the other operators, but this is a bit more readable. For default cases use &quot;ReturnTrue&quot; from Declare::Constraints::Simple::Library::General as test.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
