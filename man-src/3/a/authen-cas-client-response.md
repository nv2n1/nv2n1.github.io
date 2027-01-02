---
title: "Authen::CAS::Client::Response(3)"
name: "authen-cas-client-response"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-cas-client-response/"
description: "Authen::CAS::Client::Response – A set of classes for implementing responses from a CAS server"
---

<p>Authen::CAS::Client::Response – A set of classes for implementing responses from a CAS server</p> <h2>DESCRIPTION</h2>
<p>Authen::CAS::Client::Response implements a base class that is used to build a hierarchy of response objects that are returned from methods in Authen::CAS::Client. Most response objects are meant to encapsulate a type of response from a CAS server.</p> <h2>CLASSES AND METHODS</h2> <h3>Authen::CAS::Client::Response</h3>
<p>Authen::CAS::Client::Response is the base class from which all other response classes inherit. As such it is very primitive and is never used directly.</p>
<p><i>new( </i><i>%args</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response&quot; object and assigns its data members according to the values in %args.</p>
<p><i></i><b><i>is_error()</i></b><i></i></p>
<p>&quot;is_error()&quot; returns true if the response represents an error object.</p>
<p><i></i><b><i>is_failure()</i></b><i></i></p>
<p>&quot;is_failure()&quot; returns true if the response represents a failure object.</p>
<p><i></i><b><i>is_success()</i></b><i></i></p>
<p>&quot;is_success()&quot; returns true if the response represents a success object.</p>
<p><i></i><b><i>doc()</i></b><i></i></p>
<p>&quot;doc()&quot; returns the response document used to create the response object. For errors and CAS v1.0 requests this will be the raw text response from the server. Otherwise an XML::LibXML object will be returned. This can be used for debugging or retrieving additional information from the CAS server's response.</p> <h3>Authen::CAS::Client::Response::Error</h3>
<p>Authen::CAS::Client::Response::Error is used when an error occurs that prevents further processing of a request. This would include not being able connect to the CAS server, receiving an unexpected response from the server or being unable to correctly parse the server's response according to the guidelines in the CAS protocol specification.</p>
<p><i>new( error =&gt; </i><i>$error</i><i>, doc =&gt; </i><i>$doc</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response::Error&quot; object. $error is the error string. $doc is the response document.</p>
<p><i></i><b><i>error()</i></b><i></i></p>
<p>&quot;error()&quot; returns the error string.</p> <h3>Authen::CAS::Client::Response::Failure</h3>
<p>Authen::CAS::Client::Response::Failure is used as a base class for other failure responses. These correspond to the &quot;cas:authenticationFailure&quot; and &quot;cas:proxyFailure&quot; server responses outlined in the CAS protocol specification.</p>
<p><i>new( code =&gt; </i><i>$code</i><i>, message =&gt; </i><i>$message</i><i>, doc =&gt; </i><i>$doc</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response::Failure&quot; object. $code is the failure code. $message is the failure message. $doc is the response document.</p>
<p><i></i><b><i>code()</i></b><i></i></p>
<p>&quot;code()&quot; returns the failure code.</p>
<p><i></i><b><i>message()</i></b><i></i></p>
<p>&quot;message()&quot; returns the failure message.</p> <h3>Authen::CAS::Client::Response::AuthFailure</h3>
<p>Authen::CAS::Client::Response::AuthFailure is a subclass of &quot;Authen::CAS::Client::Response::Failure&quot; and is used when a validation attempt fails. When using the CAS v2.0 protocol, $code, $message and $doc are set according to what is parsed from the server response. When using the CAS v1.0 protocol, $code is set to 'V10_AUTH_FAILURE', $message is set to the empty string and $doc is set to the server's response content.</p>
<p>No additional methods are defined.</p> <h3>Authen::CAS::Client::Response::ProxyFailure</h3>
<p>Authen::CAS::Client::Response::ProxyFailure is a subclass of &quot;Authen::CAS::Client::Response::Failure&quot; and is used when a &quot;cas:proxyFailure&quot; response is received from the CAS server during a proxy attempt. $code, $message and $doc are set according to what is parsed from the server response.</p>
<p>No additional methods are defined.</p> <h3>Authen::CAS::Client::Response::Success</h3>
<p>&quot;Authen::CAS::Client::Response::Success&quot; is used as base class for other success responses. These correspond to the &quot;cas:authenticationSuccess&quot; and &quot;cas:proxySuccess&quot; server responses.</p>
<p><i>new( doc =&gt; </i><i>$doc</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response::Success&quot; object. $doc is the response document.</p> <h3>Authen::CAS::Client::Response::AuthSuccess</h3>
<p>Authen::CAS::Client::Response::AuthSuccess is a subclass of &quot;Authen::CAS::Client::Response::Success&quot; and is used when validation succeeds.</p>
<p><i>new( user =&gt; </i><i>$user</i><i>, iou =&gt; </i><i>$iou</i><i>, proxies =&gt; \@proxies, doc =&gt; </i><i>$doc</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response::AuthSuccess&quot; object. $user is the username received in the response. $iou is the proxy granting ticket IOU, if present. &quot;\@proxies&quot; is the list of proxies used during validation, if present. $doc is the response document.</p>
<p><i></i><b><i>user()</i></b><i></i></p>
<p>&quot;user()&quot; returns the user name that was contained in the server response.</p>
<p><i></i><b><i>iou()</i></b><i></i></p>
<p>&quot;iou()&quot; returns the proxy granting ticket IOU, if it was present in the server response. Otherwise it is set to &quot;undef&quot;.</p>
<p><i></i><b><i>proxies()</i></b><i></i></p>
<p>&quot;proxies()&quot; returns the list of proxies present in the server response. If no proxies are found, an empty list is returned. In scalar context an array reference will be returned instead.</p> <h3>Authen::CAS::Client::Response::ProxySuccess</h3>
<p>Authen::CAS::Client::Response::ProxySuccess is a subclass of &quot;Authen::CAS::Client::Response::Success&quot; and is used when a &quot;cas:proxySuccess&quot; response is received from the CAS server during a proxy attempt.</p>
<p><i>new( proxy_ticket =&gt; </i><i>$proxy_ticket</i><i>, doc =&gt; </i><i>$doc</i><i> )</i></p>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client::Response::ProxySuccess&quot; object. $proxy_ticket is the proxy ticket received in the response. $doc is the response document.</p>
<p><i></i><b><i>proxy_ticket()</i></b><i></i></p>
<p>&quot;proxy_ticket()&quot; returns the proxy ticket that was contained in the server response.</p> <h2>BUGS</h2>
<p>None are known at this time, but if you find one, please feel free to submit a report to the author.</p> <h2>AUTHOR</h2>
<p>jason hord &lt;pravus@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Authen::CAS::Client</dt> 

</dl> <h2>LICENSE</h2>
<p>This software is information. It is subject only to local laws of physics.</p>
