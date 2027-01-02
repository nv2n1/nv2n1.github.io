---
title: "LWP::Authen::Wsse(3)"
name: "lwp-authen-wsse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-wsse/"
description: "LWP::Authen::Wsse – Library for enabling X-WSSE authentication in LWP"
---

<p>LWP::Authen::Wsse – Library for enabling X-WSSE authentication in LWP</p> <h2>VERSION</h2>
<p>This document describes version 0.05 of LWP::Authen::Wsse, released December 27, 2005.</p> <h2>SYNOPSIS</h2>
<pre><code>    use LWP::UserAgent;
    use HTTP::Request::Common;
    my $url = 'http://www.example.org/protected_page.html';
    # Set up the WSSE client
    my $ua = LWP::UserAgent-&gt;new;
    $ua-&gt;credentials('example.org', '', 'username', 'password');
    $request = GET $url;
    print "--Performing request now...-----------\n";
    $response = $ua-&gt;request($request);
    print "--Done with request-------------------\n";
    if ($response-&gt;is_success) {
        print "It worked!-&gt;", $response-&gt;code, "\n";
    }
    else {
        print "It didn't work!-&gt;", $response-&gt;code, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;LWP::Authen::Wsse&quot; allows LWP to authenticate against servers that are using the &quot;X-WSSE&quot; authentication scheme, as required by the Atom Authentication API.</p>
<p>The module is used indirectly through LWP, rather than including it directly in your code. The LWP system will invoke the WSSE authentication when it encounters the authentication scheme while attempting to retrieve a URL from a server.</p>
<p>You also need to set the credentials on the UserAgent object like this:</p>

<pre>   $ua-&gt;credentials('www.company.com:80', '', &quot;username&quot;, &quot;password&quot;);
</pre>
<p>Alternatively, you may also subclass <b>LWP::UserAgent</b> and override the &quot;get_basic_credentials()&quot; method. See LWP::UserAgent for more details.</p> <h2>SEE ALSO</h2>
<p>LWP, LWP::UserAgent, lwpcook.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;audrey@audrey.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2005 by Audrey Tang &lt;audrey@audrey.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
