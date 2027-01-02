---
title: "XML::NamespaceFactory(3)"
name: "xml-namespacefactory"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-namespacefactory/"
description: "XML::NamespaceFactory – Simple factory objects for SAX namespaced names."
---

<p>XML::NamespaceFactory – Simple factory objects for SAX namespaced names.</p> <h2>VERSION</h2>
<p>version 1.02</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::NamespaceFactory;
  my $FOO = XML::NamespaceFactory-&gt;new('http://foo.org/ns/');
  
  print $FOO-&gt;title;            # {http://foo.org/ns/}title
  print $FOO-&gt;{'bar.baz-toto'}; # {http://foo.org/ns/}bar.baz-toto</code></pre><h2>DESCRIPTION</h2>
<p>Simply create a new XML::NamespaceFactory object with the namespace you wish to use as its single parameter. If you wish to use the empty namespace, simply pass in an empty string (but undef will not do).</p>
<p>Then, when you want to get a JClark name, call a method on that object the name of which is the local name you wish to have. It'll return the JClark notation for that local name in your namespace.</p>
<p>Unfortunately, some local names legal in XML are not legal in Perl. To circumvent this, you can use the hash notation in which you access a key on the object the name of which is the local name you wish to have. This will work just as the method call name but will accept more characters. Note that it does not check that the name you ask for is a valid XML name. This form is more general but slower.</p>
<p>If this is not clear, hopefully the SYNOPSIS should help :)</p> <h2>ABSTRACT</h2>
<p>A number of accessors for namespaces in SAX use the JClark notation, {namespace}local-name. Those are a bit painful to type repeatedly, and somewhat error-prone as hash keys. This module makes life easier.</p> <h2>AUTHORS</h2>
<ul> <li>Robin Berjon &lt;robin@knowscape.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Robin Berjon.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
