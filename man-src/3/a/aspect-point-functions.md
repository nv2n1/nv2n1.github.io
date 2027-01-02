---
title: "Aspect::Point::Functions(3)"
name: "aspect-point-functions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-point-functions/"
description: "Aspect::Point::Functions – Allow point context methods to be called as functions"
---

<p>Aspect::Point::Functions – Allow point context methods to be called as functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect::Point::Functions;
  
  # This code is equivalent to the SYNOPSIS for Aspect::Point
  my $advice_code = sub {
      print type;           # The advice type ('before')
      print pointcut;       # The matching pointcut ($pointcut)
      print enclosing;      # Access cflow pointcut advice context
      print sub_name;       # The full package_name::sub_name
      print package_name;   # The package name ('Person')
      print short_name;     # The sub name (a get or set method)
      print self;           # 1st parameter to the matching sub
      print (args)[1];      # 2nd parameter to the matching sub
      original-&gt;( x =&gt; 3 ); # Call matched sub independently
      return_value(4)       # Set the return value
  };</code></pre><h2>DESCRIPTION</h2>
<p>In the AspectJ toolkit for Java which Aspect is inspired by, the join point context information is retrieved through certain keywords.</p>
<p>In Aspect this initially proved too difficult to achieve without heavy source code rewriting, and so an alternative approach was taken using a topic object and methods.</p>
<p>This <b>experimental</b> package attempts to implement the original function/keyword style of call.</p>
<p>It is considered unsupported at this time.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
