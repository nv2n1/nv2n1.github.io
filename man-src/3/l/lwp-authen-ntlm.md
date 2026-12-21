---
title: "LWP::Authen::Ntlm(3)"
name: "lwp-authen-ntlm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-ntlm/"
description: "LWP::Authen::Ntlm – Library for enabling NTLM authentication (Microsoft) in LWP"
---

<p>LWP::Authen::Ntlm – Library for enabling NTLM authentication (Microsoft) in LWP</p> <h2>SYNOPSIS</h2>
<pre><code> use LWP::UserAgent;
 use HTTP::Request::Common;
 my $url = 'http://www.company.com/protected_page.html';
 # Set up the ntlm client and then the base64 encoded ntlm handshake message
 my $ua = LWP::UserAgent-&gt;new(keep_alive=&gt;1);
 $ua-&gt;credentials('www.company.com:80', '', "MyDomain\\MyUserCode", 'MyPassword');
 $request = GET $url;
 print "--Performing request now...-----------\n";
 $response = $ua-&gt;request($request);
 print "--Done with request-------------------\n";
 if ($response-&gt;is_success) {print "It worked!-&gt;" . $response-&gt;code . "\n"}
 else {print "It didn't work!-&gt;" . $response-&gt;code . "\n"}</code></pre><h2>DESCRIPTION</h2>
<p>LWP::Authen::Ntlm allows LWP to authenticate against servers that are using the NTLM authentication scheme popularized by Microsoft. This type of authentication is common on intranets of Microsoft-centric organizations.</p>
<p>The module takes advantage of the Authen::NTLM module by Mark Bush. Since there is also another Authen::NTLM module available from CPAN by Yee Man Chan with an entirely different interface, it is necessary to ensure that you have the correct NTLM module.</p>
<p>In addition, there have been problems with incompatibilities between different versions of Mime::Base64, which Bush's Authen::NTLM makes use of. Therefore, it is necessary to ensure that your Mime::Base64 module supports exporting of the &quot;encode_base64&quot; and &quot;decode_base64&quot; functions.</p> <h2>USAGE</h2>
<p>The module is used indirectly through LWP, rather than including it directly in your code. The LWP system will invoke the NTLM authentication when it encounters the authentication scheme while attempting to retrieve a URL from a server. In order for the NTLM authentication to work, you must have a few things set up in your code prior to attempting to retrieve the URL:</p>
<ul> <li>Enable persistent HTTP connections <p>To do this, pass the &quot;keep_alive=&gt;1&quot; option to the LWP::UserAgent when creating it, like this:</p>  <pre>    my $ua = LWP::UserAgent-&gt;new(keep_alive=&gt;1);
    </pre> </li> <li>Set the credentials on the UserAgent object <p>The credentials must be set like this:</p>  <pre>   $ua-&gt;credentials('www.company.com:80', '', &quot;MyDomain\\MyUserCode&quot;, 'MyPassword');
    </pre> <p>Note that you cannot use the HTTP::Request object's authorization_basic() method to set the credentials. Note, too, that the 'www.company.com:80' portion only sets credentials on the specified port AND it is case-sensitive (this is due to the way LWP is coded, and has nothing to do with LWP::Authen::Ntlm)</p> </li>
</ul> <h2>AVAILABILITY</h2>
<p>General queries regarding LWP should be made to the LWP Mailing List.</p>
<p>Questions specific to LWP::Authen::Ntlm can be forwarded to jtillman@bigfoot.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 James Tillman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>LWP, LWP::UserAgent, lwpcook.</p>
