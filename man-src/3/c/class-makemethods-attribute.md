---
title: "Class::MakeMethods::Attribute(3)"
name: "class-makemethods-attribute"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-attribute/"
description: "Class::MakeMethods::Attribute – Declare generated subs with attribute syntax"
---

<p>Class::MakeMethods::Attribute – Declare generated subs with attribute syntax</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Attribute 'Standard::Hash';
  
  sub new    :MakeMethod('new');
  sub foo    :MakeMethod('scalar');
  sub bar    :MakeMethod('scalar', { hashkey =&gt; 'bar_data' });
  sub debug  :MakeMethod('Standard::Global:scalar');</code></pre><h2>DESCRIPTION</h2>
<p>This package allows common types of methods to be generated via a subroutine attribute declaration. (Available in Perl 5.6 and later.)</p>
<p>Adding the :<b>MakeMethod()</b> attribute to a subroutine declaration causes Class::MakeMethods to create and install a subroutine based on the parameters given to the :MakeMethod attribute.</p>
<p>You can declare a default method-generation class by passing the name of a MakeMethods subclass in the use Class::MakeMethods::Attribute statement. This default method-generation class will also apply as the default to any subclasses declared at compile time. If no default method-generation class is selected, you will need to fully-qualify all method type declarations.</p> <h2>EXAMPLE</h2>
<p>Here's a typical use of Class::MakeMethods::Attribute:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Attribute 'Standard::Hash';
  
  sub new    :MakeMethod('new');
  sub foo    :MakeMethod('scalar');
  sub bar    :MakeMethod('scalar', { hashkey =&gt; 'bar_data' });
  sub debug  :MakeMethod('Standard::Global:scalar');
  package MySubclass;
  use base 'MyObject';
  sub bazzle :MakeMethod('scalar');
</pre>
<p>This is equivalent to the following explicit Class::MakeMethods invocations:</p>

<pre>  package MyObject;
  
  use Class::MakeMethods ( 
    -MakerClass =&gt; 'Standard::Hash',
    new =&gt; 'new',
    scalar =&gt; 'foo',
    scalar =&gt; [ 'ba', { hashkey =&gt; 'bar_data' } ],
    'Standard::Global:scalar' =&gt; 'debug',
  );
  
  package MySubclass;
  use base 'MyObject';
  
  use Class::MakeMethods ( 
    -MakerClass =&gt; 'Standard::Hash',
    scalar =&gt; 'bazzle',
  );
</pre> <h2>DIAGNOSTICS</h2>
<p>The following warnings and errors may be produced when using Class::MakeMethods::Attribute to generate methods. (Note that this list does not include run-time messages produced by calling the generated methods, or the standard messages produced by Class::MakeMethods.)</p>
<dl> 
<dt>Can't apply MakeMethod attribute to %s declaration.</dt> 
<dd>You can not use the &quot;:MakeMethod&quot; attribute with lexical or anonymous subroutine declarations.</dd> 
<dt>No method type provided for MakeMethod attribute.</dt> 
<dd>You called &quot;:MakeMethod()&quot; without the required method-type argument.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Attribute::Handlers by Damian Conway.</p>
<p>See Class::MakeMethods for general information about this distribution.</p>
