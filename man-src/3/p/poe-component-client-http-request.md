---
title: "POE::Component::Client::HTTP::Request(3)"
name: "poe-component-client-http-request"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-http-request/"
description: "POE::Component::Client::HTTP::Request – an HTTP request class"
---

<p>POE::Component::Client::HTTP::Request – an HTTP request class</p> <h2>VERSION</h2>
<p>version 0.949</p> <h2>SYNOPSIS</h2>
<pre><code>  # Used internally by POE::Component::Client::HTTP</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::HTTP::Request encapsulates the state of requests POE::Component::Client::HTTP requests throughout their life cycles. There turns out to be a lot of state to manage.</p> <h2>CONSTRUCTOR</h2> <h3>new NAMED_PARAMETERS</h3>
<p>Create a POE::Component::Client::HTTP object to manage a request. The constructor takes several named parameters:</p>
<dl> 
<dt>Request =&gt; HTTP_REQUEST</dt> 
<dd>A POE::Component::Client::HTTP::Request object encapsulates a plain HTTP::Request. Required.</dd> 
<dt>Factory =&gt; POE_COMPONENT_CLIENT_HTTP_REQUESTFACTORY</dt> 
<dd>The request may create additional requests during its lifetime, for example when following redirects. The Factory parameter specifies the POE::Component::Client::HTTP::RequestFactory that may be used to create them. Required.</dd> 
<dt>Postback =&gt; RESPONSE_POSTBACK</dt> 
<dd>POE::Component::Client::HTTP creates a postback that will be used to send responses to the requesting session. Required.</dd> 
<dt>Progress =&gt; PROGRESS_POSTBACK</dt> 
<dd>Sets the progress notification if the user has requested progress events. Optional.</dd> 
<dt>Proxy</dt> 
<dd>Sets the proxy used for this request, if requested by the user. Optional.</dd>
</dl> <h2>METHODS</h2> <h3>ID</h3>
<p>Return the request's unique ID.</p> <h3>return_response</h3>
<p>Sends a response back to the user's session. Called by POE::Component::Client::HTTP when a complete response has arrived.</p> <h3>add_eof</h3>
<p>Called by POE::Component::Client::HTTP to indicate EOF has arrived.</p> <h3>add_content PARSED_DATA</h3>
<p>Called by POE::Component::Client::HTTP to add content data to an incrementally built response. If PARSED_DATA is an object, it is treated like an HTTP::Headers object and its headers are assimilated into the response being built by the request. Otherwise the PARSED_DATA is appended to the response's content.</p> <h3>timer TIMER</h3>
<p>Accessor to manipulate the request's timeout timer. Sets the request's timer if TIMER is specified, otherwise merely fetches the one currently associated with the request.</p> <h3>create_timer TIMEOUT</h3>
<p>Creates and sets a timer for this request. TIMEOUT is the number of seconds this request may live.</p> <h3>remove_timeout</h3>
<p>Turn off the timer associated with this request, and discard it.</p> <h3>postback POSTBACK</h3>
<p>Accessor to manipulate the postback associated with this request. Sets the postback if POSTBACK is defined, otherwise merely fetches it.</p> <h3>does_redirect SOMETHING</h3>
<p>FIXME - Not sure what this accessor does.</p> <h3>check_redirect</h3>
<p>Check whether the last response is a redirect, the request is permitted to follow redirects, and the maximum number of redirects has not been met. Initiate a redirect if all conditions are favorable.</p> <h3>close_connection</h3>
<p>Each active request object contains an internal connection. This method closes it.</p> <h3>send_to_wheel</h3>
<p>Transmit the request to the socket associated with this request.</p> <h3>wheel</h3>
<p>An accessor to return the wheel associated with this request.</p> <h3>error ERROR_CODE, ERROR_MESSAGE</h3>
<p>Generate an error response, and post it back to the user's session.</p> <h3>connect_error CONNECT_FAILURE_MESSAGE</h3>
<p>Generate a connection error response, and post it back to the user's session.</p> <h3>host</h3>
<p>Return the host this request is attempting to work with.</p> <h3>port</h3>
<p>Return the port this request is attempting to work with.</p> <h3>scheme</h3>
<p>Return the scheme for this request.</p> <h2>SEE ALSO</h2>
<p>POE::Component::Client::HTTP POE</p> <h2>BUGS</h2>
<p>None are currently known.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>POE::Component::Client::HTTP::Request is</p>
<ul> <li>Copyright 2004-2005 Martijn van Beers</li> <li>Copyright 2006 Rocco Caputo</li>
</ul>
<p>All rights are reserved. POE::Component::Client::HTTP::Request is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CONTRIBUTORS</h2>
<p>Your name could be here.</p> <h2>CONTACT</h2>
<p>Rocco may be contacted by e-mail via &lt;mailto:rcaputo@cpan.org&gt;, and Martijn may be contacted by email via &lt;mailto:martijn@cpan.org&gt;.</p>
<p>The preferred way to report bugs or requests is through RT though. See &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=POE-Component-Client-HTTP&gt; or mail &lt;mailto:bug-POE-Component-Client-HTTP@rt.cpan.org&gt;</p>
<p>For questions, try the POE mailing list (poe@perl.org)</p>
