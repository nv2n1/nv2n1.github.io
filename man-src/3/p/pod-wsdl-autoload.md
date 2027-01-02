---
title: "Pod::WSDL::AUTOLOAD(3)"
name: "pod-wsdl-autoload"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl-autoload/"
description: "Pod::WSDL::AUTOLOAD – Base class for autoloading (internal use only)"
---

<p>Pod::WSDL::AUTOLOAD – Base class for autoloading (internal use only)</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  our @ISA = qw/Pod::WSDL::AUTOLOAD/;
  sub new {
    my $pgk = shift;
    bless {
          _bar =&gt; 'blah',
    }, $pgk
  }
  package main;
  use Foo;
  
  my $foo = new Foo();
  print $foo-&gt;bar;  # prints 'blah'
  
  $foo-&gt;bar('bloerch');  # sets _bar to 'bloerch'</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by Pod::WSDL. It is unlikely that you have to interact directly with it. The Pod::WSDL::AUTOLOADER is used as a base class and handels autoloading of accessor methods. If there is a property called _foo in a hash based blessed reference, it will allow the use of the method 'foo' as a getter and setter. As a getter is returns the value of _foo, as a setter it sets _foo with the argument and returns the object. You can exclude the accessor by using a hash %FORBIDDEN_METHODS in the derived class like that:</p>

<pre>  our %FORBIDDEN_METHODS = (
        foo =&gt; {get =&gt; 1, set =&gt; 0},
        bar =&gt; {get =&gt; 0, set =&gt; 0}
  );
</pre>
<p>In this example it will not be allowed to set _foo and to set or get _bar. If the user of the object tries to do so, it croaks. From within the objects package every accessor is allowed.</p> <h2>METHODS</h2>
<p>[none]</p> <h2>EXTERNAL DEPENDENCIES</h2>
<pre>  Carp;
</pre> <h2>EXAMPLES</h2>
<p>see Pod::WSDL</p> <h2>BUGS</h2>
<p>see Pod::WSDL</p> <h2>TODO</h2>
<p>see Pod::WSDL</p> <h2>SEE ALSO</h2>
<pre>  Pod::WSDL :-)
</pre> <h2>AUTHOR</h2>
<p>Tarek Ahmed, &lt;bloerch -the character every email address contains- oelbsk.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Tarek Ahmed</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
