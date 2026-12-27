---
title: "Pod::Simple::PullParserToken(3)"
name: "pod-simple-pullparsertoken"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-pullparsertoken/"
description: "Pod::Simple::PullParserToken – tokens from Pod::Simple::PullParser"
---

<p>Pod::Simple::PullParserToken -- tokens from Pod::Simple::PullParser</p> <h2>SYNOPSIS</h2>
<p>Given a $parser that's an object of class Pod::Simple::PullParser (or a subclass)...</p><pre><code>  while(my $token = $parser-&gt;get_token) {
    $DEBUG and print STDERR "Token: ", $token-&gt;dump, "\n";
    if($token-&gt;is_start) {
      ...access $token-&gt;tagname, $token-&gt;attr, etc...
    } elsif($token-&gt;is_text) {
      ...access $token-&gt;text, $token-&gt;text_r, etc...
    } elsif($token-&gt;is_end) {
      ...access $token-&gt;tagname...
    }
  }
(Also see Pod::Simple::PullParser)</code></pre><h2>DESCRIPTION</h2>
<p>When you do $parser-&gt;get_token on a Pod::Simple::PullParser, you should get an object of a subclass of Pod::Simple::PullParserToken.</p>
<p>Subclasses will add methods, and will also inherit these methods:</p>
<dl> 
<dt>$token-&gt;type</dt> 
<dd>This returns the type of the token. This will be either the string &quot;start&quot;, the string &quot;text&quot;, or the string &quot;end&quot;. <p>Once you know what the type of an object is, you then know what subclass it belongs to, and therefore what methods it supports.</p> <p>Yes, you could probably do the same thing with code like $token-&gt;isa('Pod::Simple::PullParserEndToken'), but that's not so pretty as using just $token-&gt;type, or even the following shortcuts:</p> </dd> 
<dt>$token-&gt;is_start</dt> 
<dd>This is a shortcut for &quot;$token-&gt;type() eq &quot;start&quot;&quot;</dd> 
<dt>$token-&gt;is_text</dt> 
<dd>This is a shortcut for &quot;$token-&gt;type() eq &quot;text&quot;&quot;</dd> 
<dt>$token-&gt;is_end</dt> 
<dd>This is a shortcut for &quot;$token-&gt;type() eq &quot;end&quot;&quot;</dd> 
<dt>$token-&gt;dump</dt> 
<dd>This returns a handy stringified value of this object. This is useful for debugging, as in:  <pre>  while(my $token = $parser-&gt;get_token) {
    $DEBUG and print STDERR &quot;Token: &quot;, $token-&gt;dump, &quot;\n&quot;;
    ...
  }
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>My subclasses: Pod::Simple::PullParserStartToken, Pod::Simple::PullParserTextToken, and Pod::Simple::PullParserEndToken.</p>
<p>Pod::Simple::PullParser and Pod::Simple</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
