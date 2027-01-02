---
title: "POE::Component::Client::Ident::Agent(3)"
name: "poe-component-client-ident-agent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-ident-agent/"
description: "POE::Component::Client::Ident::Agent – A component to provide a one-shot non-blocking Ident query."
---

<p>POE::Component::Client::Ident::Agent – A component to provide a one-shot non-blocking Ident query.</p> <h2>SYNOPSIS</h2>
<pre><code>  use POE::Component::Client::Ident::Agent;
  my $poco = POE::Component::Client::Ident::Agent-&gt;spawn( 
        PeerAddr =&gt; "192.168.1.12", # Originating IP Address
        PeerPort =&gt; 12345,          # Originating port
        SockAddr =&gt; "192.168.2.24", # Local IP address
        SockPort =&gt; 69,             # Local Port
        Socket   =&gt; $socket_handle, # Or pass in a socket handle
        IdentPort =&gt; 113,           # Port to send queries to on originator
                                    # Default shown
        BuggyIdentd =&gt; 0,           # Dealing with an Identd that isn't
                                    # RFC compatible. Default is 0.
        TimeOut =&gt; 30,              # Adjust the timeout period.
        Reference =&gt; $scalar        # Give the component a reference
  );
  sub _child {
   my ($action,$child,$reference) = @_[ARG0,ARG1,ARG2];
   if ( $action eq 'create' ) {
     # Stuff
   }
  }
  sub ident_agent_reply {
  }
  sub ident_agent_error {
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::Ident::Agent is a POE component that provides a single &quot;one shot&quot; look up of a username on the remote side of a TCP connection to other components and sessions, using the ident (auth/tap) protocol. The Ident protocol is described in RFC 1413 &lt;http://www.faqs.org/rfcs/rfc1413.html&gt;.</p>
<p>The component implements a single ident request. Your session spawns the component, passing the relevant arguments and at some future point will receive either a 'ident_agent_reply' or 'ident_agent_error', depending on the outcome of the query.</p>
<p>If you are looking for a robust method of managing Ident::Agent sessions then please consult the documentation for POE::Component::Client::Ident, which takes care of Agent management for you.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;spawn&quot;</dt> 
<dd>Takes either the arguments:  <pre>  &quot;PeerAddr&quot;, the remote IP address where a TCP connection has originated; 
  &quot;PeerPort&quot;, the port where the TCP has originated from;
  &quot;SockAddr&quot;, the address of our end of the connection; 
  &quot;SockPort&quot;, the port of our end of the connection;
    </pre> <p>OR:</p>  <pre>  &quot;Socket&quot;, the socket handle of the connection, the component will work out all the 
  details for you. If Socket is defined, it will override the settings of the other arguments, 
  except for:
  &quot;IdentPort&quot;, which is the port on the remote host where we send our ident queries.
  This is optional, defaults to 113.
    </pre> <p>You may also specify BuggyIdentd to 1, to support Identd that doesn't terminate lines as per the RFC.</p> <p>You may also specify TimeOut between 5 and 30, to have a shorter timeout in seconds on waiting for a response from the Identd. Default is 30 seconds.</p> <p>Optionally, you can specify Reference, which is anything that'll fit in a scalar. This will get passed back as part of the response. See below.</p> <p>Returns an POE::Component::Client::Ident::Agent object, which has the following methods.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;session_id&quot;</dt> 
<dd>Returns the POE session ID of the component.</dd> 
<dt>&quot;shutdown&quot;</dt> 
<dd>Terminates the component.</dd>
</dl> <h2>OUTPUT</h2>
<p>All the events returned by the component have a hashref as ARG0. This hashref contains the arguments that were passed to the component. If a socket handle was passed, the hashref will contain the appropriate PeerAddr, PeerPort, SockAddr and SockPort. If the component was spawned with a Reference parameter, this will be passed back as a key of the hashref.</p>
<p>The following events are sent to the calling session by the component:</p>
<dl> 
<dt>&quot;ident_agent_reply&quot;</dt> 
<dd>Returned when the component receives a USERID response from the identd. ARG0 is hashref, ARG1 is the opsys field and ARG2 is the userid or something else depending on whether the opsys field is set to 'OTHER' ( Don't blame me, read the RFC ).</dd> 
<dt>&quot;ident_agent_error&quot;</dt> 
<dd>Returned when the component receives an ERROR response from the identd, there was some sort of communication error with the remote host ( ie. no identd running ) or it had some other problem with making the connection to the other host. No matter. ARG0 is hashref, ARG1 is the type of error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris Williams, &lt;chris@bingosnet.co.uk&lt;gt&gt;</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams.</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>RFC 1413 &lt;http://www.faqs.org/rfcs/rfc1413.html&gt;</p>
<p>POE::Session</p>
<p>POE::Component::Client::Ident</p>
