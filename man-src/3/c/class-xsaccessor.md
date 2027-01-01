---
title: "Class::XSAccessor(3)"
name: "class-xsaccessor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-xsaccessor/"
description: "Class::XSAccessor – Generate fast XS accessors without runtime compilation"
---

<p>Class::XSAccessor – Generate fast XS accessors without runtime compilation</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::XSAccessor
    replace     =&gt; 1,   # Replace existing methods (if any)
    constructor =&gt; 'new',
    getters     =&gt; {
      get_foo =&gt; 'foo', # 'foo' is the hash key to access
      get_bar =&gt; 'bar',
    },
    setters =&gt; {
      set_foo =&gt; 'foo',
      set_bar =&gt; 'bar',
    },
    accessors =&gt; {
      foo =&gt; 'foo',
      bar =&gt; 'bar',
    },
    # "predicates" is an alias for "defined_predicates"
    defined_predicates =&gt; {
      defined_foo =&gt; 'foo',
      defined_bar =&gt; 'bar',
    },
    exists_predicates =&gt; {
      has_foo =&gt; 'foo',
      has_bar =&gt; 'bar',
    },
    lvalue_accessors =&gt; { # see below
      baz =&gt; 'baz', # ...
    },
    true  =&gt; [ 'is_token', 'is_whitespace' ],
    false =&gt; [ 'significant' ];
  
  # The imported methods are implemented in fast XS.
  
  # normal class code here.</code></pre><p>As of version 1.05, some alternative syntax forms are available:</p><pre><code>  package MyClass;
  
  # Options can be passed as a HASH reference, if preferred,
  # which can also help Perl::Tidy to format the statement correctly.
  use Class::XSAccessor {
     # If the name =&gt; key values are always identical,
     # the following shorthand can be used.
     accessors =&gt; [ 'foo', 'bar' ],
  };</code></pre><h2>DESCRIPTION</h2>
<p>Class::XSAccessor implements fast read, write and read/write accessors in XS. Additionally, it can provide predicates such as has_foo() for testing whether the attribute &quot;foo&quot; exists in the object (which is different from &quot;is defined within the object&quot;). It only works with objects that are implemented as ordinary hashes. Class::XSAccessor::Array implements the same interface for objects that use arrays for their internal representation.</p>
<p>Since version 0.10, the module can also generate simple constructors (implemented in XS). Simply supply the &quot;constructor =&gt; 'constructor_name'&quot; option or the &quot;constructors =&gt; ['new', 'create', 'spawn']&quot; option. These constructors do the equivalent of the following Perl code:</p>

<pre>  sub new {
    my $class = shift;
    return bless { @_ }, ref($class)||$class;
  }
</pre>
<p>That means they can be called on objects and classes but will not clone objects entirely. Parameters to new() are added to the object.</p>
<p>The XS accessor methods are between 3 and 4 times faster than typical pure-Perl accessors in some simple benchmarking. The lower factor applies to the potentially slightly obscure &quot;sub set_foo_pp {$_[0]-&gt;{foo} = $_[1]}&quot;, so if you usually write clear code, a factor of 3.5 speed-up is a good estimate. If in doubt, do your own benchmarking!</p>
<p>The method names may be fully qualified. The example in the synopsis could have been written as &quot;MyClass::get_foo&quot; instead of &quot;get_foo&quot;. This way, methods can be installed in classes other than the current class. See also: the &quot;class&quot; option below.</p>
<p>By default, the setters return the new value that was set, and the accessors (mutators) do the same. This behaviour can be changed with the &quot;chained&quot; option - see below. The predicates return a boolean.</p>
<p>Since version 1.01, &quot;Class::XSAccessor&quot; can generate extremely simple methods which just return true or false (and always do so). If that seems like a really superfluous thing to you, then consider a large class hierarchy with interfaces such as PPI. These methods are provided by the &quot;true&quot; and &quot;false&quot; options - see the synopsis.</p>
<p>&quot;defined_predicates&quot; check whether a given object attribute is defined. &quot;predicates&quot; is an alias for &quot;defined_predicates&quot; for compatibility with older versions of &quot;Class::XSAccessor&quot;. &quot;exists_predicates&quot; checks whether the given attribute exists in the object using &quot;exists&quot;.</p> <h2>OPTIONS</h2>
<p>In addition to specifying the types and names of accessors, additional options can be supplied which modify behaviour. The options are specified as key/value pairs in the same manner as the accessor declaration. For example:</p>

<pre>  use Class::XSAccessor
    getters =&gt; {
      get_foo =&gt; 'foo',
    },
    replace =&gt; 1;
</pre>
<p>The list of available options is:</p> <h3>replace</h3>
<p>Set this to a true value to prevent &quot;Class::XSAccessor&quot; from complaining about replacing existing subroutines.</p> <h3>chained</h3>
<p>Set this to a true value to change the return value of setters and mutators (when called with an argument). If &quot;chained&quot; is enabled, the setters and accessors/mutators will return the object. Mutators called without an argument still return the value of the associated attribute.</p>
<p>As with the other options, &quot;chained&quot; affects all methods generated in the same &quot;use Class::XSAccessor ...&quot; statement.</p> <h3>class</h3>
<p>By default, the accessors are generated in the calling class. The the &quot;class&quot; option allows the target class to be specified.</p> <h2>LVALUES</h2>
<p>Support for lvalue accessors via the keyword &quot;lvalue_accessors&quot; was added in version 1.08. At this point, <b>THEY ARE CONSIDERED HIGHLY</b> <b>EXPERIMENTAL</b>. Furthermore, their performance hasn't been benchmarked yet.</p>
<p>The following example demonstrates an lvalue accessor:</p>

<pre>  package Address;
  use Class::XSAccessor
    constructor =&gt; 'new',
    lvalue_accessors =&gt; { zip_code =&gt; 'zip' };
  
  package main;
  my $address = Address-&gt;new(zip =&gt; 2);
  print $address-&gt;zip_code, &quot;\n&quot;; # prints 2
  $address-&gt;zip_code = 76135; # &lt;--- This is it!
  print $address-&gt;zip_code, &quot;\n&quot;; # prints 76135
</pre> <h2>CAVEATS</h2>
<p>Probably won't work for objects based on <i>tied</i> hashes. But that's a strange thing to do anyway.</p>
<p>Scary code exploiting strange XS features.</p>
<p>If you think writing an accessor in XS should be a laughably simple exercise, then please contemplate how you could instantiate a new XS accessor for a new hash key that's only known at run-time. Note that compiling C code at run-time a la Inline::C is a no go.</p>
<p>Threading. With version 1.00, a memory leak has been <b>fixed</b>. Previously, a small amount of memory would leak if &quot;Class::XSAccessor&quot;-based classes were loaded in a subthread without having been loaded in the &quot;main&quot; thread. If the subthread then terminated, a hash key and an int per associated method used to be lost. Note that this mattered only if classes were <b>only</b> loaded in a sort of throw-away thread.</p>
<p>In the new implementation, as of 1.00, the memory will still not be released, in the same situation, but it will be recycled when the same class, or a similar class, is loaded again in <b>any</b> thread.</p> <h2>SEE ALSO</h2>
<ul> <li>Class::XSAccessor::Array</li> <li>AutoXS</li>
</ul> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>chocolateboy &lt;chocolate@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008, 2009, 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p>
