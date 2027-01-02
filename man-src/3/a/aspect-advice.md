---
title: "Aspect::Advice(3)"
name: "aspect-advice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-advice/"
description: "Aspect::Advice – Change how Perl code is run at a pointcut"
---

<p>Aspect::Advice – Change how Perl code is run at a pointcut</p> <h2>SYNOPSIS</h2>
<pre><code>  # Trace calls to all functions in all MyAccount classes
  use Aspect;
  
  before {
      print 'Called: '. $_-&gt;sub_name;
  } call qw/^MyAccount::/;
  
  
  
  # Repeat using the pure object-oriented interface
  use Aspect::Advice::Before ();
  use Aspect::Pointcut::Call ();
  my $advice = Aspect::Advice::Before-&gt;new(
     pointcut =&gt; Aspect::Pointcut::Call-&gt;new( qr/^MyAccount::/ ),
     code     =&gt; sub {
          print 'called: '. $_-&gt;sub_name;
     },
  );</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;advice&quot; in AOP lingo is composed of a condition (known as a Aspect::Pointcut) and some code that will run when that pointcut is true.</p>
<p>This code is run before, after, or around the target pointcut depending on the particular advice type declaration used.</p>
<p>You do not normally create advice using the constructor. By &quot;use()&quot;ing Aspect, you get five advice declaration subroutines imported.</p>
<p>&quot;before&quot; is used to indicate code that should run prior to the function being called. See Aspect::Advice::Before for more information.</p>
<p>&quot;after&quot; is used to indicate code that should run following the function being called, regardless of whether it returns normally or throws an exception. See Aspect::Advice::After for more information.</p>
<p>&quot;around&quot; is used to take deeper control of the call and gives you your own lexical scope between the caller and callee, with a specific &quot;proceed&quot; call required in your code to execute the target function. See Aspect::Advice::Around for more information.</p>
<p>When the advice code is called, it is provided with an Advice::Point object which describes the context of the call to the target function, and allows you to change it.</p>
<p>This parameter is provided both via the topic variable $_ (since version 0.90) and additionally as the first parameter to the advice code (which may be deprecated at some point in the future).</p>
<p>If you are creating &quot;advice&quot; objects directly via the OO interface, you should never use this class directly but instead use the class of the particular type of advice you want to create.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
