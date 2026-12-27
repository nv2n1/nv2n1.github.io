---
title: "Pod::Simple::PullParserEndToken(3)"
name: "pod-simple-pullparserendtoken"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-pullparserendtoken/"
description: "Pod::Simple::PullParserEndToken – end-tokens from Pod::Simple::PullParser"
---

<p>Pod::Simple::PullParserEndToken -- end-tokens from Pod::Simple::PullParser</p> <h2>SYNOPSIS</h2>
<pre><code>(See Pod::Simple::PullParser)</code></pre><h2>DESCRIPTION</h2>
<p>When you do $parser-&gt;get_token on a Pod::Simple::PullParser, you might get an object of this class.</p>
<p>This is a subclass of Pod::Simple::PullParserToken and inherits all its methods, and adds these methods:</p>
<dl> 
<dt>$token-&gt;tagname</dt> 
<dd>This returns the tagname for this end-token object. For example, parsing a &quot;=head1 ...&quot; line will give you a start-token with the tagname of &quot;head1&quot;, token(s) for its content, and then an end-token with the tagname of &quot;head1&quot;.</dd> 
<dt>$token-&gt;tagname(<i>somestring</i>)</dt> 
<dd>This changes the tagname for this end-token object. You probably won't need to do this.</dd> 
<dt>$token-&gt;tag(...)</dt> 
<dd>A shortcut for $token-&gt;tagname(...)</dd> 
<dt>$token-&gt;is_tag(<i>somestring</i>) or $token-&gt;is_tagname(<i>somestring</i>)</dt> 
<dd>These are shortcuts for &quot;$token-&gt;tag() eq <i>somestring</i>&quot;</dd>
</dl>
<p>You're unlikely to ever need to construct an object of this class for yourself, but if you want to, call &quot;Pod::Simple::PullParserEndToken-&gt;new( <i>tagname</i> )&quot;</p> <h2>SEE ALSO</h2>
<p>Pod::Simple::PullParserToken, Pod::Simple, Pod::Simple::Subclassing</p> <h2>SUPPORT</h2>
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
