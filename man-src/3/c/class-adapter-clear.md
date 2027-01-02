---
title: "Class::Adapter::Clear(3)"
name: "class-adapter-clear"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-adapter-clear/"
description: "Class::Adapter::Clear – A handy base Adapter class that makes no changes"
---

<p>Class::Adapter::Clear – A handy base Adapter class that makes no changes</p> <h2>VERSION</h2>
<p>version 1.09</p> <h2>SYNOPSIS</h2>
<p>Hello World with CGI.pm the normal way</p><pre><code>  # Load and create the CGI
  use CGI;
  $q = new CGI;
  
  # Create the page
  print $q-&gt;header,                    # HTTP Header
        $q-&gt;start_html('hello world'), # Start the page
        $q-&gt;h1('hello world'),         # Hello World!
        $q-&gt;end_html;                  # End the page</code></pre><p>Hello World with CGI.pm the Adapter'ed way</p><pre><code>  # Load and create the CGI
  use CGI;
  $q = new CGI;
  
  # Convert to an Adapter
  use Class::Adapter::Clear;
  $q = new Class::Adapter::Clear( $q );
  
  # Create the page
  print $q-&gt;header,                    # HTTP Header
        $q-&gt;start_html('hello world'), # Start the page
        $q-&gt;h1('hello world'),         # Hello World!
        $q-&gt;end_html;                  # End the page</code></pre><p>Creating a CGI Adapter class using Class::Adapter::Clear</p><pre><code>  package My::CGI;
  
  use base 'Class::Adapter::Clear';
  
  # Optional - Create the thing we are decorating auto-magically
  sub new {
      my $class = shift;
  
      # Create the object we are decorating
      my $query = CGI-&gt;new(@_);
  
      # Wrap it in the Adapter
      $class-&gt;SUPER::new($query);
  }
  
  # Decorate the h1 method to change what is created
  sub h1 {
        my $self = shift;
        my $str  = shift;
  
    # Do something before the real method call
    if ( defined $str and $str eq 'hello world' ) {
        $str = 'Hello World!';
    }
    
    $self-&gt;_OBJECT_-&gt;($str, @_);
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Class::Adapter::Clear&quot; provides the base class for creating one common type of Class::Adapter classes. For more power, move up to Class::Adapter::Builder.</p>
<p>On it's own &quot;Class::Adapter::Clear&quot; passes all methods through to the same method in the parent object with the same parameters, responds to &quot;-&gt;isa&quot; like the parent object, and responds to &quot;-&gt;can&quot; like the parent object.</p>
<p>It looks like a &quot;Duck&quot;, and it quacks like a &quot;Duck&quot;.</p>
<p>On this base, you simple implement whatever method you want to do something special to.</p>

<pre>  # Different method, same parameters
  sub method1 {
      my $self = shift;
      $self-&gt;_OBJECT_-&gt;method2(@_); # Call a different method
  }
  
  # Same method, different parameters
  sub method1 {
      my $self = shift;
      $self-&gt;_OBJECT_-&gt;method1( lc($_[0]) ); # Lowercase the param
  }
  
  # Same method, same parameters, tweak the result
  sub method1 {
      my $self = shift;
      my $rv = $self-&gt;_OBJECT_-&gt;method1(@_);
      $rv =~ s/\n/&lt;br&gt;\n/g; # Add line-break HTML tags at each newline
      return $rv;
  }
</pre>
<p>As you can see, the advantage of this full-scale <i>Adapter</i> approach, compared to inheritance, or function wrapping (see Class::Hook), is that you have complete and utter freedom to do anything you might need to do, without stressing the Perl inheritance model or doing anything unusual or tricky with &quot;CODE&quot; references.</p>
<p>You may never need this much power. But when you need it, you <b>really</b> need it.</p>
<p>As an aside, Class::Adapter::Clear is implemented with the following Class::Adapter::Builder formula.</p>

<pre>  use Class::Adapter::Builder
      ISA      =&gt; '_OBJECT_',
      AUTOLOAD =&gt; 1;
</pre> <h2>METHODS</h2> <h3>new $object</h3>
<p>As does the base Class::Adapter class, the default &quot;new&quot; constructor takes a single object as argument and creates a new object which holds the passed object.</p>
<p>Returns a new &quot;Class::Adapter::Clear&quot; object, or &quot;undef&quot; if you do not pass in an object.</p> <h2>SEE ALSO</h2>
<p>Class::Adapter, Class::Adapter::Builder</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Class-Adapter&gt; (or bug-Class-Adapter@rt.cpan.org &lt;mailto:bug-Class-Adapter@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
