---
title: "TAP::Parser::ResultFactory(3)"
name: "tap-parser-resultfactory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-resultfactory/"
description: "TAP::Parser::ResultFactory – Factory for creating TAP::Parser output objects"
---

<p>TAP::Parser::ResultFactory – Factory for creating TAP::Parser output objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::ResultFactory;
  my $token   = {...};
  my $factory = TAP::Parser::ResultFactory-&gt;new;
  my $result  = $factory-&gt;make_result( $token );</code></pre><h2>VERSION</h2>
<p>Version 3.50</p> <h3>DESCRIPTION</h3>
<p>This is a simple factory class which returns a TAP::Parser::Result subclass representing the current bit of test data from TAP (usually a single line). It is used primarily by TAP::Parser::Grammar. Unless you're subclassing, you probably won't need to use this module directly.</p> <h3>METHODS</h3> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Creates a new factory class. <i>Note:</i> You currently don't need to instantiate a factory in order to use it.</p>
<p><i>&quot;make_result&quot;</i><i></i></p>
<p>Returns an instance the appropriate class for the test token passed in.</p>

<pre>  my $result = TAP::Parser::ResultFactory-&gt;make_result($token);
</pre>
<p>Can also be called as an instance method.</p>
<p><i>&quot;class_for&quot;</i><i></i></p>
<p>Takes one argument: $type. Returns the class for this $type, or &quot;croak&quot;s with an error.</p>
<p><i>&quot;register_type&quot;</i><i></i></p>
<p>Takes two arguments: $type, $class</p>
<p>This lets you override an existing type with your own custom type, or register a completely new type, eg:</p>

<pre>  # create a custom result type:
  package MyResult;
  use strict;
  use base 'TAP::Parser::Result';
  # register with the factory:
  TAP::Parser::ResultFactory-&gt;register_type( 'my_type' =&gt; __PACKAGE__ );
  # use it:
  my $r = TAP::Parser::ResultFactory-&gt;( { type =&gt; 'my_type' } );
</pre>
<p>Your custom type should then be picked up automatically by the TAP::Parser.</p> <h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p>
<p>There are a few things to bear in mind when creating your own &quot;ResultFactory&quot;:</p>
<dl> 
<dt>1.</dt> 
<dd>The factory itself is never instantiated (this <i>may</i> change in the future). This means that &quot;_initialize&quot; is never called.</dd> 
<dt>2.</dt> 
<dd>&quot;TAP::Parser::Result-&gt;new&quot; is never called, $tokens are reblessed. This <i>will</i> change in a future version!</dd> 
<dt>3.</dt> 
<dd>TAP::Parser::Result subclasses will register themselves with TAP::Parser::ResultFactory directly:  <pre>  package MyFooResult;
  TAP::Parser::ResultFactory-&gt;register_type( foo =&gt; __PACKAGE__ );
    </pre> <p>Of course, it's up to you to decide whether or not to ignore them.</p> </dd>
</dl> <h3>Example</h3>
<pre>  package MyResultFactory;
  use strict;
  use MyResult;
  use base 'TAP::Parser::ResultFactory';
  # force all results to be 'MyResult'
  sub class_for {
    return 'MyResult';
  }
  1;
</pre> <h2>SEE ALSO</h2>
<p>TAP::Parser, TAP::Parser::Result, TAP::Parser::Grammar</p>
