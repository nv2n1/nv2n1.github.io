---
title: "Pod::Simple::PullParserTextToken(3)"
name: "pod-simple-pullparsertexttoken"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-pullparsertexttoken/"
description: "Pod::Simple::PullParserTextToken – text-tokens from Pod::Simple::PullParser"
---

<p>Pod::Simple::PullParserTextToken -- text-tokens from Pod::Simple::PullParser</p> <h2>SYNOPSIS</h2>
<pre><code>(See Pod::Simple::PullParser)</code></pre><h2>DESCRIPTION</h2>
<p>When you do $parser-&gt;get_token on a Pod::Simple::PullParser, you might get an object of this class.</p>
<p>This is a subclass of Pod::Simple::PullParserToken and inherits all its methods, and adds these methods:</p>
<dl> 
<dt>$token-&gt;text</dt> 
<dd>This returns the text that this token holds. For example, parsing C&lt;foo&gt; will return a C start-token, a text-token, and a C end-token. And if you want to get the &quot;foo&quot; out of the text-token, call &quot;$token-&gt;text&quot;</dd> 
<dt>$token-&gt;text(<i>somestring</i>)</dt> 
<dd>This changes the string that this token holds. You probably won't need to do this.</dd> 
<dt>$token-&gt;<b>text_r()</b></dt> 
<dd>This returns a scalar reference to the string that this token holds. This can be useful if you don't want to memory-copy the potentially large text value (well, as large as a paragraph or a verbatim block) as calling $token-&gt;text would do. <p>Or, if you want to alter the value, you can even do things like this:</p>  <pre>  for ( ${  $token-&gt;text_r  } ) {  # Aliases it with $_ !!
    s/ The / the /g; # just for example
    if( 'A' eq chr(65) ) {  # (if in an ASCII world)
      tr/\xA0/ /;
      tr/\xAD//d;
    }
    ...or however you want to alter the value...
    (Note that starting with Perl v5.8, you can use, e.g.,
        my $nbsp = chr utf8::unicode_to_native(0xA0);
        s/$nbsp/ /g;
    to handle the above regardless if it's an ASCII world or not)
  }
    </pre> </dd>
</dl>
<p>You're unlikely to ever need to construct an object of this class for yourself, but if you want to, call &quot;Pod::Simple::PullParserTextToken-&gt;new( <i>text</i> )&quot;</p> <h2>SEE ALSO</h2>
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
