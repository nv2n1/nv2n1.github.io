---
title: "Aspect::Library::Singleton(3)"
name: "aspect-library-singleton"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-library-singleton/"
description: "Aspect::Library::Singleton – A singleton aspect"
---

<p>Aspect::Library::Singleton – A singleton aspect</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  use Aspect::Singleton;
  
  aspect Singleton =&gt; 'Foo::new';
  
  my $f1 = Foo-&gt;new;
  my $f2 = Foo-&gt;new;
  
  # Both $f1 and $f2 refer to the same object</code></pre><h2>DESCRIPTION</h2>
<p>A reusable aspect that forces singleton behavior on a constructor. The constructor is defined by a pointcut spec: a string. regexp, or code ref.</p>
<p>It is slightly different from &quot;Class::Singleton&quot; (&lt;http://search.cpan.org/~abw/Class-Singleton/Singleton.pm&gt;):</p>
<ul> <li>No specific name requirement on the constructor for the external interface, or for the implementation (&quot;Class::Singleton&quot; requires clients use &quot;instance()&quot;, and that subclasses override &quot;_new_instance()&quot;). With aspects, you can change the cardinality of your objects without changing the clients, or the objects themselves.</li> <li>No need to inherit from anything- use pointcuts to specify the constructors you want to memoize. Instead of <i>pulling</i> singleton behavior from a base class, you are <i>pushing</i> it in, using the aspect.</li> <li>No package variable or method is added to the callers namespace</li>
</ul>
<p>Note that this is just a special case of memoizing.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
