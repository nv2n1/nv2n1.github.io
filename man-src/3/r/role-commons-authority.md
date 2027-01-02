---
title: "Role::Commons::Authority(3)"
name: "role-commons-authority"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-commons-authority/"
description: "Role::Commons::Authority – a class method indicating who published the package"
---

<p>Role::Commons::Authority – a class method indicating who published the package</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyApp;
   use Role::Commons -all;
   BEGIN { our $AUTHORITY = 'cpan:JOEBLOGGS' };
   
   say MyApp-&gt;AUTHORITY;   # says "cpan:JOEBLOGGS"
   
   MyApp-&gt;AUTHORITY("cpan:JOEBLOGGS");     # does nothing much
   MyApp-&gt;AUTHORITY("cpan:JOHNTCITIZEN");  # croaks</code></pre><h2>DESCRIPTION</h2>
<p>This module adds an &quot;AUTHORITY&quot; function to your package, which works along the same lines as the &quot;VERSION&quot; function.</p>
<p>The authority of a package can be defined like this:</p>

<pre>   package MyApp;
   BEGIN { our $AUTHORITY = 'cpan:JOEBLOGGS' };
</pre>
<p>The authority should be a URI identifying the person, team, organisation or trained chimp responsible for the release of the package. The pseudo-URI scheme &quot;cpan:&quot; is the most commonly used identifier.</p> <h3>Method</h3>
<dl> 
<dt>&quot;AUTHORITY&quot;</dt> 
<dd>Called with no parameters returns the authority of the module.</dd> 
<dt>AUTHORITY($test)</dt> 
<dd>If passed a test, will croak if the test fails. The authority is tested against the test using something approximating Perl 5.10's smart match operator. (Briefly, you can pass a string for eq comparison, a regular expression, a code reference to use as a callback, or an array reference that will be grepped.)</dd>
</dl> <h3>Multiple Authorities</h3>
<p>This module allows you to indicate that your module is issued by multiple authorities. The package variable $AUTHORITY should still be used to indicate the primary authority for the package.</p>

<pre>   package MyApp;
   use Role::Commons
      Authority =&gt; { -authorities =&gt; [qw( cpan:ALICE cpan:BOB )] };
   BEGIN { $MyApp::AUTHORITY = 'cpan:JOE'; }
    
   package main;
   use feature qw(say);
   say scalar MyApp-&gt;AUTHORITY;     # says &quot;cpan:JOE&quot;
   MyApp-&gt;AUTHORITY('cpan:JOE');    # lives
   MyApp-&gt;AUTHORITY('cpan:ALICE');  # lives
   MyApp-&gt;AUTHORITY('cpan:BOB');    # lives
   MyApp-&gt;AUTHORITY('cpan:CAROL');  # croaks
</pre>
<p>The main use case for shared authorities is for team projects. The team would designate a URI to represent the team as a whole. For example, &quot;http://datetime.perl.org/&quot;, &quot;http://moose.iinteractive.com/&quot; or &quot;http://www.perlrdf.org/&quot;. Releases can then be officially stamped with the authority of the team.</p>
<p>And users can check they have an module released by the official team using:</p>

<pre>   RDF::TakeOverTheWorld-&gt;AUTHORITY(
      q&lt;http://www.perlrdf.org/&gt;,
   );
</pre>
<p>which will croak if package RDF::TakeOverTheWorld doesn't have the specified authority.</p> <h2>BUGS</h2>
<p>An obvious limitation is that this module relies on honesty. Don't release modules under authorities you have no authority to use.</p>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Role-Commons&gt;.</p> <h2>SEE ALSO</h2>
<p>Role::Commons, authority.</p>
<p>Background reading: &lt;http://feather.perl6.nl/syn/S11.html&gt;, &lt;http://www.perlmonks.org/?node_id=694377&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012, 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
