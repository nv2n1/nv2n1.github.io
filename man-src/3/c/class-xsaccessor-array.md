---
title: "Class::XSAccessor::Array(3)"
name: "class-xsaccessor-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-xsaccessor-array/"
description: "Class::XSAccessor::Array – Generate fast XS accessors without runtime compilation"
---

<p>Class::XSAccessor::Array – Generate fast XS accessors without runtime compilation</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClassUsingArraysAsInternalStorage;
  use Class::XSAccessor::Array
    constructor =&gt; 'new',
    getters =&gt; {
      get_foo =&gt; 0, # 0 is the array index to access
      get_bar =&gt; 1,
    },
    setters =&gt; {
      set_foo =&gt; 0,
      set_bar =&gt; 1,
    },
    accessors =&gt; { # a mutator
      buz =&gt; 2,
    },
    predicates =&gt; { # test for definedness
      has_buz =&gt; 2,
    },
    lvalue_accessors =&gt; { # see below
      baz =&gt; 3,
    },
    true =&gt; [ 'is_token', 'is_whitespace' ],
    false =&gt; [ 'significant' ];
  
  # The imported methods are implemented in fast XS.
  
  # normal class code here.</code></pre><p>As of version 1.05, some alternative syntax forms are available:</p><pre><code>  package MyClass;
  
  # Options can be passed as a HASH reference if you prefer it,
  # which can also help PerlTidy to flow the statement correctly.
  use Class::XSAccessor {
    getters =&gt; {
      get_foo =&gt; 0,
      get_bar =&gt; 1,
    },
  };</code></pre><h2>DESCRIPTION</h2>
<p>The module implements fast XS accessors both for getting at and setting an object attribute. Additionally, the module supports mutators and simple predicates (has_foo() like tests for definedness of an attributes). The module works only with objects that are implemented as <b>arrays</b>. Using it on hash-based objects is bound to make your life miserable. Refer to Class::XSAccessor for an implementation that works with hash-based objects.</p>
<p>A simple benchmark showed a significant performance advantage over writing accessors in Perl.</p>
<p>Since version 0.10, the module can also generate simple constructors (implemented in XS) for you. Simply supply the &quot;constructor =&gt; 'constructor_name'&quot; option or the &quot;constructors =&gt; ['new', 'create', 'spawn']&quot; option. These constructors do the equivalent of the following Perl code:</p>

<pre>  sub new {
    my $class = shift;
    return bless [], ref($class)||$class;
  }
</pre>
<p>That means they can be called on objects and classes but will not clone objects entirely. Note that any parameters to <b>new()</b> will be discarded! If there is a better idiom for array-based objects, let me know.</p>
<p>While generally more obscure than hash-based objects, objects using blessed arrays as internal representation are a bit faster as its somewhat faster to access arrays than hashes. Accordingly, this module is slightly faster (~10-15%) than Class::XSAccessor, which works on hash-based objects.</p>
<p>The method names may be fully qualified. In the example of the synopsis, you could have written &quot;MyClass::get_foo&quot; instead of &quot;get_foo&quot;. This way, you can install methods in classes other than the current class. See also: The &quot;class&quot; option below.</p>
<p>Since version 1.01, you can generate extremely simple methods which just return true or false (and always do so). If that seems like a really superfluous thing to you, then think of a large class hierarchy with interfaces such as PPI. This is implemented as the &quot;true&quot; and &quot;false&quot; options, see synopsis.</p> <h2>OPTIONS</h2>
<p>In addition to specifying the types and names of accessors, you can add options which modify behaviour. The options are specified as key/value pairs just as the accessor declaration. Example:</p>

<pre>  use Class::XSAccessor::Array
    getters =&gt; {
      get_foo =&gt; 0,
    },
    replace =&gt; 1;
</pre>
<p>The list of available options is:</p> <h3>replace</h3>
<p>Set this to a true value to prevent &quot;Class::XSAccessor::Array&quot; from complaining about replacing existing subroutines.</p> <h3>chained</h3>
<p>Set this to a true value to change the return value of setters and mutators (when called with an argument). If &quot;chained&quot; is enabled, the setters and accessors/mutators will return the object. Mutators called without an argument still return the value of the associated attribute.</p>
<p>As with the other options, &quot;chained&quot; affects all methods generated in the same &quot;use Class::XSAccessor::Array ...&quot; statement.</p> <h3>class</h3>
<p>By default, the accessors are generated in the calling class. Using the &quot;class&quot; option, you can explicitly specify where the methods are to be generated.</p> <h2>LVALUES</h2>
<p>Support for lvalue accessors via the keyword &quot;lvalue_accessors&quot; was added in version 1.08. At this point, <b>THEY ARE CONSIDERED HIGHLY</b> <b>EXPERIMENTAL</b>. Furthermore, their performance hasn't been benchmarked yet.</p>
<p>The following example demonstrates an lvalue accessor:</p>

<pre>  package Address;
  use Class::XSAccessor
    constructor =&gt; 'new',
    lvalue_accessors =&gt; { zip_code =&gt; 0 };
  
  package main;
  my $address = Address-&gt;new(2);
  print $address-&gt;zip_code, &quot;\n&quot;; # prints 2
  $address-&gt;zip_code = 76135; # &lt;--- This is it!
  print $address-&gt;zip_code, &quot;\n&quot;; # prints 76135
</pre> <h2>CAVEATS</h2>
<p>Probably wouldn't work if your objects are <i>tied</i>. But that's a strange thing to do anyway.</p>
<p>Scary code exploiting strange XS features.</p>
<p>If you think writing an accessor in XS should be a laughably simple exercise, then please contemplate how you could instantiate a new XS accessor for a new hash key or array index that's only known at run-time. Note that compiling C code at run-time a la Inline::C is a no go.</p>
<p>Threading. With version 1.00, a memory leak has been <b>fixed</b> that would leak a small amount of memory if you loaded &quot;Class::XSAccessor&quot;-based classes in a subthread that hadn't been loaded in the &quot;main&quot; thread before. If the subthread then terminated, a hash key and an int per associated method used to be lost. Note that this mattered only if classes were <b>only</b> loaded in a sort of throw-away thread.</p>
<p>In the new implementation as of 1.00, the memory will not be released again either in the above situation. But it will be recycled when the same class or a similar class is loaded again in <b>any</b> thread.</p> <h2>SEE ALSO</h2>
<p>Class::XSAccessor</p>
<p>AutoXS</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>chocolateboy &lt;chocolate@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008, 2009, 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p>
