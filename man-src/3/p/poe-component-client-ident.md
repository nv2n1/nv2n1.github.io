---
title: "POE::Component::Client::Ident(3)"
name: "poe-component-client-ident"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-ident/"
description: "POE::Component::Client::Ident – A component that provides non-blocking ident lookups to your sessions."
---

<p>POE::Component::Client::Ident – A component that provides non-blocking ident lookups to your sessions.</p> <h2>SYNOPSIS</h2>
<pre><code>   use POE::Component::Client::Ident;
   my $poco_obj = POE::Component::Client::Ident-&gt;spawn ( 'Ident-Client' );
   $kernel-&gt;post ( 'Ident-Client' =&gt; query =&gt; Socket =&gt; $socket );
   $kernel-&gt;post ( 'Ident-Client' =&gt; query =&gt; PeerAddr =&gt; '10.0.0.1', 
                                              PeerPort =&gt; 2345,
                                              SockAddr =&gt; '192.168.1.254',
                                              SockPort =&gt; 6669,
                                              BuggyIdentd =&gt; 1,
                                              TimeOut =&gt; 30 );</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::Ident is a POE component that provides non-blocking Ident lookup services to other components and sessions. The Ident protocol is described in RFC 1413 &lt;http://www.faqs.org/rfcs/rfc1413.html&gt;.</p>
<p>The component takes requests in the form of events, spawns POE::Component::Client::Ident::Agent sessions to perform the Ident queries and returns the appropriate responses to the requesting session.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;spawn&quot;</dt> 
<dd>Takes one argument, a kernel alias to christen the new component with. <p>Returns an object.</p> </dd>
</dl> <h2>METHODS</h2>
<p>These methods are available on the poco object returned by <b>spawn()</b>.</p>
<dl> 
<dt>&quot;session_id&quot;</dt> 
<dd>Returns the component's session ID.</dd> 
<dt>&quot;shutdown&quot;</dt> 
<dd>Takes no arguments. Causes the component to terminate gracefully. Any pending Ident::Agent components that are running will be closed without returning events.</dd>
</dl> <h2>INPUT</h2>
<p>The component accepts the following events:</p>
<dl> 
<dt>&quot;query&quot;</dt> 
<dd>Takes either the arguments:  <pre>  &quot;PeerAddr&quot;, the remote IP address where a TCP connection has originated; 
  &quot;PeerPort&quot;, the port where the TCP has originated from;
  &quot;SockAddr&quot;, the address of our end of the connection; 
  &quot;SockPort&quot;, the port of our end of the connection;
    </pre> <p>OR:</p>  <pre>  &quot;Socket&quot;, the socket handle of the connection, the component will work out all 
  the details for you. If Socket is defined, it will override the settings of the 
  other arguments.
    </pre> <p>See the documentation for Ident-Agent for extra parameters you may pass.</p> </dd> 
<dt>&quot;shutdown&quot;</dt> 
<dd>Takes no arguments. Causes the component to terminate gracefully. Any pending Ident::Agent components that are running will be closed without returning events.</dd>
</dl> <h2>OUTPUT</h2>
<p>The events you can expect to receive having submitted a 'query'.</p>
<p>All the events returned by the component have a hashref as ARG0. This hashref contains the arguments that were passed to the component. If a socket handle was passed, the hashref will contain the appropriate PeerAddr, PeerPort, SockAddr and Sock Port.</p>
<dl> 
<dt>&quot;ident_client_reply&quot;</dt> 
<dd>Returned when the component receives a USERID response from the identd. ARG0 is hashref, ARG1 is the opsys field and ARG2 is the userid or something else depending on whether the opsys field is set to 'OTHER' ( Don't blame me, read the RFC ).</dd> 
<dt>&quot;ident_client_error&quot;</dt> 
<dd>Returned when the component receives an ERROR response from the identd, there was some sort of communication error with the remote host ( ie. no identd running ) or it had some other problem with making the connection to the other host. No matter. ARG0 is hashref, ARG1 is the type of error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris Williams, &lt;chris@bingosnet.co.uk&lt;gt&gt;</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams.</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>RFC 1413 &lt;http://www.faqs.org/rfcs/rfc1413.html&gt;</p>
<p>POE::Component::Client::Ident::Agent</p>
