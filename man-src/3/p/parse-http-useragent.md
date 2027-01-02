---
title: "Parse::HTTP::UserAgent(3)"
name: "parse-http-useragent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-http-useragent/"
description: "Parse::HTTP::UserAgent – Parser for the User Agent string"
---

<p>Parse::HTTP::UserAgent – Parser for the User Agent string</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>   use Parse::HTTP::UserAgent;
   my $ua = Parse::HTTP::UserAgent-&gt;new( $str );
   die "Unable to parse!" if $ua-&gt;unknown;
   print $ua-&gt;name;
   print $ua-&gt;version;
   print $ua-&gt;os;
   # or just dump for debugging:
   print $ua-&gt;dumper;</code></pre><h2>DESCRIPTION</h2>
<p>Quoting &lt;http://www.webaim.org/blog/user-agent-string-history/&gt;:</p>

<pre>   &quot; ... and then Google built Chrome, and Chrome used Webkit, and it was like
   Safari, and wanted pages built for Safari, and so pretended to be Safari.
   And thus Chrome used WebKit, and pretended to be Safari, and WebKit pretended
   to be KHTML, and KHTML pretended to be Gecko, and all browsers pretended to
   be Mozilla, (...) , and the user agent string was a complete mess, and near
   useless, and everyone pretended to be everyone else, and confusion
   abounded.&quot;
</pre>
<p>User agent strings are a complete mess since there is no standard format for them. They can be in various formats and can include more or less information depending on the vendor's (or the user's) choice. Also, it is not dependable since it is some arbitrary identification string. Any user agent can fake another. So, why deal with such a useless mess? You may want to see the choice of your visitors and can get some reliable data (even if some are fake) and generate some nice charts out of them or just want to send an &quot;HttpOnly&quot; cookie if the user agent seems to support it (and send a normal one if this is not the case). However, browser sniffing for client-side coding is considered a bad habit.</p>
<p>This module implements a rules-based parser and tries to identify MSIE, FireFox, Opera, Safari &amp; Chrome first. It then tries to identify Mozilla, Netscape, Robots and the rest will be tried with a generic parser. There is also a structure dumper, useful for debugging.</p> <h2>DEPRECATION NOTICE</h2>
<p>This module is <b>DEPRECATED</b>. Please use HTTP::BrowserDetect instead.</p> <h2>METHODS</h2> <h3>new STRING [, OPTIONS ]</h3>
<p>Constructor. Takes the user agent string as the first parameter and returns an object based on the parsed structure.</p>
<p>The optional &quot;OPTIONS&quot; parameter (must be a hashref) can be used to pass several parameters:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;extended&quot;: controls if the extended probe will be used or not. Default is true. Set this to false to disable:  <pre>   $ua = Parse::HTTP::UserAgent-&gt;new( $str, { extended =&gt; 0 } );
    </pre> <p>Can be used to speed up the parser by disabling detection of non-major browsers, robots and most mobile agents.</p> </dd>
</dl> <h3>trim STRING</h3>
<p>Trims the string.</p> <h3>as_hash</h3>
<p>Returns a hash representation of the parsed structure.</p> <h3>dumper</h3>
<p>See Parse::HTTP::UserAgent::Base::Dumper.</p> <h3>accessors</h3>
<p>See Parse::HTTP::UserAgent::Base::Accessors for the available accessors you can use on the parsed object.</p> <h2>OVERLOADED INTERFACE</h2>
<p>The object returned, overloads stringification (&quot;name&quot;) and numification (&quot;version&quot;) operators. So that you can write this:</p>

<pre>    print 42 if $ua eq 'Opera' &amp;&amp; $ua &gt;= 9;
</pre>
<p>instead of this</p>

<pre>    print 42 if $ua-&gt;name eq 'Opera' &amp;&amp; $ua-&gt;version &gt;= 9;
</pre> <h2>ERROR HANDLING</h2>
<ul> <li>If you pass a false value to the constructor, it'll croak.</li> <li>If you pass a non-hashref option to the constructor, it'll croak.</li> <li>If you pass a wrong parameter to the dumper, it'll croak.</li>
</ul> <h2>SEE ALSO</h2>
<p>This module is <b>DEPRECATED</b>. Please use HTTP::BrowserDetect instead.</p> <h3>Similar Functionality</h3>
<ul> <li>HTML::ParseBrowser</li> <li>HTTP::BrowserDetect</li> <li>HTTP::DetectUserAgent</li> <li>HTTP::MobileAgent</li> <li>Mobile::UserAgent</li>
</ul> <h3>Resources</h3>
<ul> <li>&lt;http://en.wikipedia.org/wiki/User_agent&gt;</li> <li>&lt;http://www.zytrax.com/tech/web/browser_ids.htm&gt;</li> <li>&lt;http://www.zytrax.com/tech/web/mobile_ids.html&gt;</li> <li>&lt;http://www.webaim.org/blog/user-agent-string-history/&gt;</li> <li>&lt;https://developer.mozilla.org/en/Gecko_user_agent_string_reference&gt;</li> <li>&lt;http://www.useragentstring.com&gt;</li>
</ul> <h3>Module Reviews</h3>
<ul> <li>CPAN modules for parsing User-Agent strings by <b>Neil Bowers</b>: &lt;http://blogs.perl.org/users/neilb/2011/10/cpan-modules-for-parsing-user-agent-strings.html&gt; (23 October 2011).</li> <li>Parse::HTTP::UserAgent: yet another user agent string parser by <b>Burak Gursoy</b>: &lt;http://use.perl.org/~Burak/journal/39577&gt; (4 September 2009).</li>
</ul> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
