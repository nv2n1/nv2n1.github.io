---
title: "POE::Component::Jabber(3)"
name: "poe-component-jabber"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber/"
description: "POE::Component::Jabber – A POE Component for communicating over Jabber"
---

<p>POE::Component::Jabber – A POE Component for communicating over Jabber</p> <h2>VERSION</h2>
<p>3.00</p> <h2>DESCRIPTION</h2>
<p>PCJ is a communications component that fits within the POE framework and provides the raw low level footwork of initiating a connection, negotiatating various protocol layers, and authentication necessary for the end developer to focus more on the business end of implementing a client or service.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Accepts many named, required arguments which are listed below. <b>new()</b> will return a reference to the newly created reference to a PCJ object and should be stored. There are many useful methods that can be called on the object to gather various bits of information such as your negotiated JID.</dd>
</dl> <dl> 
<dt>IP</dt> 
<dd>The IP address in dotted quad, or the FQDN for the server.</dd> 
<dt>PORT</dt> 
<dd>The remote port of the server to connect.</dd> 
<dt>HOSTNAME</dt> 
<dd>The hostname of the server. Used in addressing.</dd> 
<dt>USERNAME</dt> 
<dd>The username to be used in authentication (OPTIONAL for jabberd14 service connections).</dd> 
<dt>PASSWORD</dt> 
<dd>The password to be used in authentication.</dd> 
<dt>RESOURCE</dt> 
<dd>The resource that will be used for binding and session establishment (OPTIONAL: resources aren't necessary for initialization of service oriented connections, and if not provided for client connections will be automagically generated).</dd> 
<dt>ALIAS</dt> 
<dd>The alias the component should register for use within POE. Defaults to the class name.</dd> 
<dt>CONNECTIONTYPE</dt> 
<dd>This is the type of connection you wish to esablish. There four possible types available for use. One must be selected. Each item is exported by default.</dd>
</dl> <dl> 
<dt>XMPP (XMPP.pm)</dt> 
<dd>This connection type is for use with XMPP 1.0 compliant servers. It implements all of the necessary functionality for TLS, binding, and session negotiation.</dd> 
<dt>LEGACY (Legacy.pm)</dt> 
<dd>LEGACY is for use with pre-XMPP Jabber servers. It uses the old style authentication and non-secured socket communication.</dd> 
<dt>JABBERD14_COMPONENT (J14.pm)</dt> 
<dd>Use this connection type if designing a backbone level component for a server that implements XEP-114 for router level communication.</dd> 
<dt>JABBERD20_COMPONENT (J2.pm)</dt> 
<dd>If making a router level connection to the jabberd2 server, use this connection type. It implements the modified XMPP protocol, which does most of it except the session negotiation.</dd>
</dl> <p>Each connection type has a corresponding module. See their respective documentation for more information each protocol dialect.</p> <dl> 
<dt>VERSION</dt> 
<dd>If for whatever reason you want to override the protocol version gathered from your ConnectionType, this is the place to do it. Please understand that this value SHOULD NOT be altered, but it is documented here just in case.</dd> 
<dt>XMLNS</dt> 
<dd>If for whatever reason you want to override the protocol's default XML namespace that is gathered from your ConnectionType, use this variable. Please understand that this value SHOULD NOT be altered, but is documented here just in case.</dd> 
<dt>STREAM</dt> 
<dd>If for whatever reason you want to override the xmlns:stream attribute in the &lt;stream:stream/&gt; this is the argument to use. This SHOULD NOT ever need to be altered, but it is available and documented just in case.</dd> 
<dt>DEBUG</dt> 
<dd>If bool true, will enable debugging and tracing within the component. All XML sent or received through the component will be printed to STDERR</dd>
</dl> 
<dl> 
<dt><b>wheel()</b> [Protected]</dt> 
<dd><b>wheel()</b> returns the currently stored POE::Wheel reference. If provided an argument, that argument will replace the current POE::Wheel stored.</dd> 
<dt><b>sock()</b> [Protected]</dt> 
<dd><b>sock()</b> returns the current socket being used for communication. If provided an argument, that argument will replace the current socket stored.</dd> 
<dt><b>sid()</b> [Protected]</dt> 
<dd><b>sid()</b> returns the session ID that was given by the server upon the initial connection. If provided an argument, that argument will replace the current session id stored.</dd> 
<dt><b>config()</b> [Protected]</dt> 
<dd><b>config()</b> returns the configuration structure (HASH reference) of PCJ that is used internally. It contains values that are either defaults or were calculated based on arguments provided in the constructor. If provided an argument, that argument will replace the current configuration.</dd> 
<dt><b>pending()</b> [Protected]</dt> 
<dd><b>pending()</b> returns a hash reference to the currently pending return_to_sender transactions keyed by the 'id' attribute of the XML node. If provided an argument, that argument will replace the pending queue.</dd> 
<dt><b>queue()</b> [Protected]</dt> 
<dd><b>queue()</b> returns an array reference containing the Nodes sent when there was no suitable initialized connection available. Index zero is the first Node placed into the queue with index one being the second, and so on. See under the EVENTS section, 'purge_queue' for more information.</dd> 
<dt><b>_reset()</b> [Private]</dt> 
<dd><b>_reset()</b> returns PCJ back to its initial state and returns nothing.</dd> 
<dt><b>_gather_options()</b> [Private]</dt> 
<dd><b>_gather_options()</b> takes an array reference of the arguments provided to <b>new()</b> (ie. \@_) and populates its internal configuration with the values (the same configuration returned by <b>config()</b>).</dd> 
<dt><b>relinquish_states()</b> [Protected]</dt> 
<dd><b>relinquish_states()</b> is used by Protocol subclasses to return control of the events back to the core of PCJ. It is typically called when the event PCJ_READY is fired to the events handler.</dd>
</dl> <h2>PUBLISHED INPUT EVENTS</h2>
<dl> 
<dt>'output'</dt> 
<dd>This is the event that you use to push data over the wire. It accepts only one argument, a reference to a POE::Filter::XML::Node.</dd> 
<dt>'return_to_sender'</dt> 
<dd>This event takes (1) a POE::Filter::XML::Node and gives it a unique id, and (2) a return event and places it in the state machine. Upon receipt of response to the request, the return event is fired with the response packet. <p>POE::Component::Jabber will publish the return event upon receipt, and rescind the event once the the return event is fired.</p> <p>In the context POE::Component::PubSub, this means that a subscription must exist to the return event. Subscriptions can be made prior to publishing.</p> <p>Please note that return_to_sender short circuits before XPATH filter and normal node received events.</p> </dd> 
<dt>'xpath_filter'</dt> 
<dd>This event takes (1) a command of either 'add' or 'remove', (2) and event name to be called upon a successful match, and (3) an XPATH expression. <p>With 'add', all three arguments are required. With 'remove', only the event name is required.</p> <p>Like return_to_sender, POE::Component::Jabber will publish the return event upon receipt, but will NOT rescind once the filter matches something. This allows for persistent filters and event dispatching.</p> <p>Every filter is evaluated for every packet (if not applicable to return_to_sender processing), allowing multiple overlapping filters. And event names are not checked to be unique, so be careful when adding filters that go to the same event, because 'remove' will remove all instances of that particular event.</p> </dd> 
<dt>'shutdown'</dt> 
<dd>The shutdown event terminates the XML stream which in turn will trigger the end of the socket's life.</dd> 
<dt>'connect' and 'reconnect'</dt> 
<dd>This event can take (1) the ip address of a new server and (2) the port. This event may also be called without any arguments and it will force the component to [re]connect. <p>This event must be posted before the component will initiate a connection.</p> </dd> 
<dt>'purge_queue'</dt> 
<dd>If Nodes are sent to the output event when there isn't a fully initialized connection, the Nodes are placed into a queue. PCJ will not automatically purge this queue when a suitable connection DOES become available because there is no way to tell if the packets are still valid or not. It is up to the end developer to decide this and fire this event. Packets will be sent in the order in which they were received.</dd>
</dl> <h2>PUBLISHED OUTPUT EVENTS</h2>
<p>Please see POE::Component::Jabber::Events for a list of published events to which subscriptions can be made.</p> <h2>CHANGES</h2>
<p>From the 2.X branch, several changes have been made improve event management.</p>
<p>The guts are now based around POE::Component::PubSub. This enables very specific subscriptions to status events rather than all of the status events being delivered to a single event.</p>
<p>Also, using the new POE::Filter::XML means that the underlying XML parser and Node implementation has changed for the better but also introduced API incompatibilities. For the most part, a simple search-and-replace will suffice. Well worth it for the power to apply XPATH expressions to nodes.</p> <h2>NOTES</h2>
<p>This is a connection broker. This should not be considered a first class client or service. This broker basically implements whatever core functionality is required to get the end developer to the point of writing upper level functionality quickly.</p> <h2>EXAMPLES</h2>
<p>For example implementations using all four current aspects, please see the examples/ directory in the distribution.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Nicholas Perez. Distributed under the GPL.</p>
