---
title: "Pod::Coverage(3)"
name: "pod-coverage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-coverage/"
description: "Pod::Coverage – Checks if the documentation of a module is comprehensive"
---

<p>Pod::Coverage – Checks if the documentation of a module is comprehensive</p> <h2>SYNOPSIS</h2>
<pre><code>  # in the beginnning...
  perl -MPod::Coverage=Pod::Coverage -e666
  # all in one invocation
  use Pod::Coverage package =&gt; 'Fishy';
  # straight OO
  use Pod::Coverage;
  my $pc = Pod::Coverage-&gt;new(package =&gt; 'Pod::Coverage');
  print "We rock!" if $pc-&gt;coverage == 1;</code></pre><h2>DESCRIPTION</h2>
<p>Developers hate writing documentation. They'd hate it even more if their computer tattled on them, but maybe they'll be even more thankful in the long run. Even if not, <i>perlmodstyle</i> tells you to, so you must obey.</p>
<p>This module provides a mechanism for determining if the pod for a given module is comprehensive.</p>
<p>It expects to find either a &quot;=head(n&gt;1)&quot; or an &quot;=item&quot; block documenting a subroutine.</p>
<p>Consider: <br/> # an imaginary Foo.pm <br/> package Foo;</p>

<pre> =item foo
 The foo sub
 = cut
 sub foo {}
 sub bar {}
 1;
 __END__
</pre>
<p>In this example &quot;Foo::foo&quot; is covered, but &quot;Foo::bar&quot; is not, so the &quot;Foo&quot; package is only 50% (0.5) covered</p> <h3>Methods</h3>
<dl> 
<dt>Pod::Coverage-&gt;new(package =&gt; $package)</dt> 
<dd>Creates a new Pod::Coverage object. <p>&quot;package&quot; the name of the package to analyse</p> <p>&quot;private&quot; an array of regexen which define what symbols are regarded as private (and so need not be documented) defaults to [ qr/^_/, qr/^(un)?import$/, qr/^DESTROY$/, qr/^AUTOLOAD$/, qr/^bootstrap$/, <br/> qr/^(TIE( SCALAR | ARRAY | HASH | HANDLE ) | <br/> FETCH | STORE | UNTIE | FETCHSIZE | STORESIZE | <br/> POP | PUSH | SHIFT | UNSHIFT | SPLICE | DELETE | <br/> EXISTS | EXTEND | CLEAR | FIRSTKEY | NEXTKEY | PRINT | PRINTF | <br/> WRITE | READLINE | GETC | READ | CLOSE | BINMODE | OPEN | <br/> EOF | FILENO | SEEK | TELL | SCALAR )$/x, <br/> qr/^( MODIFY | FETCH )_( REF | SCALAR | ARRAY | HASH | CODE | <br/> GLOB | FORMAT | IO )_ATTRIBUTES$/x, <br/> qr/^CLONE(_SKIP)?$/, ]</p> <p>This should cover all the usual magical methods for <b>tie()</b>d objects, attributes, generally all the methods that are typically not called by a user, but instead being used internally by perl.</p> <p>&quot;also_private&quot; items are appended to the private list</p> <p>&quot;trustme&quot; an array of regexen which define what symbols you just want us to assume are properly documented even if we can't find any docs for them</p> <p>If &quot;pod_from&quot; is supplied, that file is parsed for the documentation, rather than using Pod::Find</p> <p>If &quot;nonwhitespace&quot; is supplied, then only POD sections which have non-whitespace characters will count towards being documented.</p> </dd> 
<dt>$object-&gt;coverage</dt> 
<dd>Gives the coverage as a value in the range 0 to 1</dd> 
<dt>$object-&gt;why_unrated</dt> 
<dd>&quot;$object-&gt;coverage&quot; may return &quot;undef&quot;, to indicate that it was unable to deduce coverage for a package. If this happens you should be able to check &quot;why_unrated&quot; to get a useful excuse.</dd> 
<dt>$object-&gt;naked/$object-&gt;uncovered</dt> 
<dd>Returns a list of uncovered routines, will implicitly call coverage if it's not already been called. <p>Note, private and 'trustme' identifiers will be skipped.</p> </dd> 
<dt>$object-&gt;covered</dt> 
<dd>Returns a list of covered routines, will implicitly call coverage if it's not previously been called. <p>As with &quot;naked&quot;, private and 'trustme' identifiers will be skipped.</p> </dd>
</dl> <h3>Debugging support</h3>
<p>In order to allow internals debugging, while allowing the optimiser to do its thang, &quot;Pod::Coverage&quot; uses constant subs to define how it traces.</p>
<p>Use them like so</p>

<pre> sub Pod::Coverage::TRACE_ALL () { 1 }
 use Pod::Coverage;
</pre>
<p>Supported constants are:</p>
<dl> 
<dt>TRACE_ALL</dt> 
<dd>Trace everything. <p>Well that's all there is so far, are you glad you came?</p> </dd>
</dl> <h3>Inheritance interface</h3>
<p>These abstract methods while functional in &quot;Pod::Coverage&quot; may make your life easier if you want to extend &quot;Pod::Coverage&quot; to fit your house style more closely.</p>
<p><b>NOTE</b> Please consider this interface as in a state of flux until this comment goes away.</p>
<dl> 
<dt>$object-&gt;_CvGV($symbol)</dt> 
<dd>Return the GV for the coderef supplied. Used by &quot;_get_syms&quot; to identify locally defined code. <p>You probably won't need to override this one.</p> </dd> 
<dt>$object-&gt;_get_syms($package)</dt> 
<dd>return a list of symbols to check for from the specified packahe</dd> 
<dt>_get_pods</dt> 
<dd>Extract pod markers from the currently active package. <p>Return an arrayref or undef on fail.</p> </dd> 
<dt>_private_check($symbol)</dt> 
<dd>return true if the symbol should be considered private</dd> 
<dt>_trustme_check($symbol)</dt> 
<dd>return true if the symbol is a 'trustme' symbol</dd>
</dl> <h2>BUGS</h2>
<p>Due to the method used to identify documented subroutines &quot;Pod::Coverage&quot; may completely miss your house style and declare your code undocumented. Patches and/or failing tests welcome.</p> <h2>TODO</h2>
<dl> 
<dt>Widen the rules for identifying documentation</dt> 
 
<dt>Improve the code coverage of the test suite. &quot;Devel::Cover&quot; rocks so hard.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Test::More, Devel::Cover</p> <h2>AUTHORS</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p>
<p>Michael Stevens &lt;mstevens@etla.org&gt;</p>
<p>some contributions from David Cantrell &lt;david@cantrell.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2003, 2004, 2006, 2007, 2009 Richard Clamp, Michael Stevens. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
