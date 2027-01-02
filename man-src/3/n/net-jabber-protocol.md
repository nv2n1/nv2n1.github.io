---
title: "Net::Jabber::Protocol(3)"
name: "net-jabber-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-protocol/"
description: "Net::Jabber::Protocol – Jabber Protocol Library"
---

<p>Net::Jabber::Protocol – Jabber Protocol Library</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Protocol is a module that provides a developer easy
  access to the Jabber Instant Messaging protocol.  It provides high
  level functions to the Net::Jabber Client, Component, and Server
  objects.  These functions are automatically indluded in those modules
  through AUTOLOAD and delegates.</code></pre><h2>DESCRIPTION</h2>
<pre>  Protocol.pm seeks to provide enough high level APIs and automation of
  the low level APIs that writing a Jabber Client/Transport in Perl is
  trivial.  For those that wish to work with the low level you can do
  that too, but those functions are covered in the documentation for
  each module.
  Net::Jabber::Protocol provides functions to login, send and receive
  messages, set personal information, create a new user account, manage
  the roster, and disconnect.  You can use all or none of the functions,
  there is no requirement.
  For more information on how the details for how Net::Jabber is written
  please see the help for Net::Jabber itself.
  For more information on writing a Client see Net::Jabber::Client.
  For more information on writing a Transport see Net::Jabber::Transport.
</pre> <h3>Modes</h3>
<pre>  Several of the functions take a mode argument that let you specify how
  the function should behave:
    block - send the packet with an ID, and then block until an answer
            comes back.  You can optionally specify a timeout so that
            you do not block forever.
           
    nonblock - send the packet with an ID, but then return that id and
               control to the master program.  Net::Jabber is still
               tracking this packet, so you must use the CheckID function
               to tell when it comes in.  (This might not be very
               useful...)
    passthru - send the packet with an ID, but do NOT register it with
               Net::Jabber, then return the ID.  This is useful when
               combined with the XPath function because you can register
               a one shot function tied to the id you get back.
</pre> <h3>Basic Functions</h3>
<pre>    use Net::Jabber qw( Client );
    $Con = new Net::Jabber::Client();                # From
    $status = $Con-&gt;Connect(hostname=&gt;&quot;jabber.org&quot;); # Net::Jabber::Client
      or
    use Net::Jabber qw( Component );
    $Con = new Net::Jabber::Component();             #
    $status = $Con-&gt;Connect(hostname=&gt;&quot;jabber.org&quot;,  # From
                            secret=&gt;&quot;bob&quot;);          # Net::Jabber::Component
    #
    # For callback setup, see Net::XMPP::Protocol
    #
    $Con-&gt;Info(name=&gt;&quot;Jarl&quot;,
               version=&gt;&quot;v0.6000&quot;);
</pre> <h3>ID Functions</h3>
<pre>    $id         = $Con-&gt;SendWithID($sendObj);
    $id         = $Con-&gt;SendWithID(&quot;&lt;tag&gt;XML&lt;/tag&gt;&quot;);
    $receiveObj = $Con-&gt;SendAndReceiveWithID($sendObj);
    $receiveObj = $Con-&gt;SendAndReceiveWithID($sendObj,
                                             10);
    $receiveObj = $Con-&gt;SendAndReceiveWithID(&quot;&lt;tag&gt;XML&lt;/tag&gt;&quot;);
    $receiveObj = $Con-&gt;SendAndReceiveWithID(&quot;&lt;tag&gt;XML&lt;/tag&gt;&quot;,
                                             5);
    $yesno      = $Con-&gt;ReceivedID($id);
    $receiveObj = $Con-&gt;GetID($id);
    $receiveObj = $Con-&gt;WaitForID($id);
    $receiveObj = $Con-&gt;WaitForID($id,
                                  20);
</pre> <h3>IQ Functions</h3> <h3>Agents Functions</h3>
<pre>    %agents = $Con-&gt;AgentsGet();
    %agents = $Con-&gt;AgentsGet(to=&gt;&quot;transport.jabber.org&quot;);
</pre> <h3>Browse Functions</h3>
<pre>    %hash = $Con-&gt;BrowseRequest(jid=&gt;&quot;jabber.org&quot;);
    %hash = $Con-&gt;BrowseRequest(jid=&gt;&quot;jabber.org&quot;,
                                timeout=&gt;10);
    $id = $Con-&gt;BrowseRequest(jid=&gt;&quot;jabber.org&quot;,
                              mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;BrowseRequest(jid=&gt;&quot;jabber.org&quot;,
                              mode=&gt;&quot;passthru&quot;);
</pre> <h3>Browse DB Functions</h3>
<pre>    $Con-&gt;BrowseDBDelete(&quot;jabber.org&quot;);
    $Con-&gt;BrowseDBDelete(Net::Jabber::JID);
    $presence  = $Con-&gt;BrowseDBQuery(jid=&gt;&quot;bob\@jabber.org&quot;);
    $presence  = $Con-&gt;BrowseDBQuery(jid=&gt;Net::Jabber::JID);
    $presence  = $Con-&gt;BrowseDBQuery(jid=&gt;&quot;users.jabber.org&quot;,
                                     timeout=&gt;10);
    $presence  = $Con-&gt;BrowseDBQuery(jid=&gt;&quot;conference.jabber.org&quot;,
                                     refresh=&gt;1);
</pre> <h3>Bystreams Functions</h3>
<pre>    %hash = $Con-&gt;ByteStreamsProxyRequest(jid=&gt;&quot;proxy.server&quot;); 
    %hash = $Con-&gt;ByteStreamsProxyRequest(jid=&gt;&quot;proxy.server&quot;,
                                          timeout=&gt;10); 
    $id = $Con-&gt;ByteStreamsProxyRequest(jid=&gt;&quot;proxy.server&quot;,
                                        mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;ByteStreamsProxyRequest(jid=&gt;&quot;proxy.server&quot;,
                                        mode=&gt;&quot;passthru&quot;);
    
    %hash = $Con-&gt;ByteStreamsProxyParse($query);
    
    $status = $Con-&gt;ByteStreamsProxyActivate(sid=&gt;&quot;stream_id&quot;,
                                             jid=&gt;&quot;proxy.server&quot;); 
    $status = $Con-&gt;ByteStreamsProxyActivate(sid=&gt;&quot;stream_id&quot;,
                                             jid=&gt;&quot;proxy.server&quot;,
                                            timeout=&gt;10); 
    $id = $Con-&gt;ByteStreamsProxyActivate(sid=&gt;&quot;stream_id&quot;,
                                         jid=&gt;&quot;proxy.server&quot;,
                                        mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;ByteStreamsProxyActivate(sid=&gt;&quot;stream_id&quot;,
                                         jid=&gt;&quot;proxy.server&quot;,
                                        mode=&gt;&quot;passthru&quot;); 
    $jid = $Con-&gt;ByteStreamsOffer(sid=&gt;&quot;stream_id&quot;,
                                  streamhosts=&gt;[{jid=&gt;&quot;jid&quot;,
                                                 host=&gt;&quot;host&quot;,
                                                 port=&gt;&quot;port&quot;,
                                                 zeroconf=&gt;&quot;zero&quot;,
                                                },
                                                ...
                                               ],
                                  jid=&gt;&quot;bob\@jabber.org&quot;); 
    $jid = $Con-&gt;ByteStreamsOffer(sid=&gt;&quot;stream_id&quot;,
                                  streamhosts=&gt;[{},{},...],
                                  jid=&gt;&quot;bob\@jabber.org&quot;,
                                  timeout=&gt;10); 
    $id = $Con-&gt;ByteStreamsOffer(sid=&gt;&quot;stream_id&quot;,
                                 streamhosts=&gt;[{},{},...],
                                 jid=&gt;&quot;bob\@jabber.org&quot;,
                                 mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;ByteStreamsOffer(sid=&gt;&quot;stream_id&quot;,
                                 streamhosts=&gt;[{},{},...],
                                 jid=&gt;&quot;bob\@jabber.org&quot;,
                                 mode=&gt;&quot;passthru&quot;);
</pre> <h3>Disco Functions</h3>
<pre>    %hash = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;);
    %hash = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                   node=&gt;&quot;node...&quot;);
    %hash = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                   node=&gt;&quot;node...&quot;,
                                   timeout=&gt;10);
    $id = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                 mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                 node=&gt;&quot;node...&quot;,
                                 mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                 mode=&gt;&quot;passthru&quot;);
    $id = $Con-&gt;DiscoInfoRequest(jid=&gt;&quot;jabber.org&quot;,
                                 node=&gt;&quot;node...&quot;,
                                 mode=&gt;&quot;passthru&quot;);
    
    %hash = $Con-&gt;DiscoInfoParse($query);
    %hash = $Con-&gt;DiscoItemsRequest(jid=&gt;&quot;jabber.org&quot;);
    %hash = $Con-&gt;DiscoItemsRequest(jid=&gt;&quot;jabber.org&quot;,
                                    timeout=&gt;10);
    $id = $Con-&gt;DiscoItemsRequest(jid=&gt;&quot;jabber.org&quot;,
                                  mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;DiscoItemsRequest(jid=&gt;&quot;jabber.org&quot;,
                                  mode=&gt;&quot;passthru&quot;);
    
    %hash = $Con-&gt;DiscoItemsParse($query);
</pre> <h3>Feature Negotiation Functions</h3>
<pre>    %hash = $Con-&gt;FeatureNegRequest(jid=&gt;&quot;jabber.org&quot;,
                                    features=&gt;{ feat1=&gt;[&quot;opt1&quot;,&quot;opt2&quot;,...],
                                                feat2=&gt;[&quot;optA&quot;,&quot;optB&quot;,...]
                                              }
                                   );
    %hash = $Con-&gt;FeatureNegRequest(jid=&gt;&quot;jabber.org&quot;,
                                    features=&gt;{ ... },
                                    timeout=&gt;10);
    $id = $Con-&gt;FeatureNegRequest(jid=&gt;&quot;jabber.org&quot;,
                                  features=&gt;{ ... },
                                  mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;FeatureNegRequest(jid=&gt;&quot;jabber.org&quot;,
                                  features=&gt;{ ... },
                                  mode=&gt;&quot;passthru&quot;);
    my $query = $self-&gt;FeatureNegQuery(\{ ... });
    $iq-&gt;AddQuery($query);
    %hash = $Con-&gt;FeatureNegParse($query);
</pre> <h3>File Transfer Functions</h3>
<pre>    $method = $Con-&gt;FileTransferOffer(jid=&gt;&quot;bob\@jabber.org&quot;,
                                      sid=&gt;&quot;stream_id&quot;,
                                      filename=&gt;&quot;/path/to/file&quot;,
                                      methods=&gt;[&quot;http://jabber.org/protocol/si/profile/bytestreams&quot;,
                                                &quot;jabber:iq:oob&quot;,
                                                ...
                                               ]
                                     );
    $method = $Con-&gt;FileTransferOffer(jid=&gt;&quot;bob\@jabber.org&quot;,
                                      sid=&gt;&quot;stream_id&quot;,
                                      filename=&gt;&quot;/path/to/file&quot;,
                                      methods=&gt;\@methods,
                                      timeout=&gt;&quot;10&quot;);
    $id = $Con-&gt;FileTransferOffer(jid=&gt;&quot;bob\@jabber.org&quot;,
                                  sid=&gt;&quot;stream_id&quot;,
                                  filename=&gt;&quot;/path/to/file&quot;,
                                  methods=&gt;\@methods,
                                  mode=&gt;&quot;nonblock&quot;);
    $id = $Con-&gt;FileTransferOffer(jid=&gt;&quot;bob\@jabber.org&quot;,
                                  sid=&gt;&quot;stream_id&quot;,
                                  filename=&gt;&quot;/path/to/file&quot;,
                                  methods=&gt;\@methods,
                                  mode=&gt;&quot;passthru&quot;);
</pre> <h3>Last Functions</h3>
<pre>    $Con-&gt;LastQuery();
    $Con-&gt;LastQuery(to=&gt;&quot;bob@jabber.org&quot;);
    %result = $Con-&gt;LastQuery(mode=&gt;&quot;block&quot;);
    %result = $Con-&gt;LastQuery(to=&gt;&quot;bob@jabber.org&quot;,
                              mode=&gt;&quot;block&quot;);
    %result = $Con-&gt;LastQuery(to=&gt;&quot;bob@jabber.org&quot;,
                              mode=&gt;&quot;block&quot;,
                              timeout=&gt;10);
    %result = $Con-&gt;LastQuery(mode=&gt;&quot;block&quot;,
                              timeout=&gt;10);
    $Con-&gt;LastSend(to=&gt;&quot;bob@jabber.org&quot;);
    $seconds = $Con-&gt;LastActivity();
</pre> <h3>Multi-User Chat Functions</h3>
<pre>    $Con-&gt;MUCJoin(room=&gt;&quot;jabber&quot;,
                  server=&gt;&quot;conference.jabber.org&quot;,
                  nick=&gt;&quot;nick&quot;);
    $Con-&gt;MUCJoin(room=&gt;&quot;jabber&quot;,
                  server=&gt;&quot;conference.jabber.org&quot;,
                  nick=&gt;&quot;nick&quot;,
                  password=&gt;&quot;secret&quot;);
</pre> <h3>Register Functions</h3>
<pre>    @result = $Con-&gt;RegisterSendData(&quot;users.jabber.org&quot;,
                                     first=&gt;&quot;Bob&quot;,
                                     last=&gt;&quot;Smith&quot;,
                                     nick=&gt;&quot;bob&quot;,
                                     email=&gt;&quot;foo@bar.net&quot;);
</pre> <h3>RPC Functions</h3>
<pre>    $query = $Con-&gt;RPCEncode(type=&gt;&quot;methodCall&quot;,
                             methodName=&gt;&quot;methodName&quot;,
                             params=&gt;[param,param,...]);
    $query = $Con-&gt;RPCEncode(type=&gt;&quot;methodResponse&quot;,
                             params=&gt;[param,param,...]);
    $query = $Con-&gt;RPCEncode(type=&gt;&quot;methodResponse&quot;,
                             faultCode=&gt;4,
                             faultString=&gt;&quot;Too many params&quot;);
    @response = $Con-&gt;RPCParse($iq);
    @response = $Con-&gt;RPCCall(to=&gt;&quot;dataHouse.jabber.org&quot;,
                              methodname=&gt;&quot;numUsers&quot;,
                              params=&gt;[ param,param,... ]
                             );
    $Con-&gt;RPCResponse(to=&gt;&quot;you\@jabber.org&quot;,
                      params=&gt;[ param,param,... ]);
    $Con-&gt;RPCResponse(to=&gt;&quot;you\@jabber.org&quot;,
                      faultCode=&gt;&quot;4&quot;,
                      faultString=&gt;&quot;Too many parameters&quot;
                     );
    $Con-&gt;RPCSetCallBacks(myMethodA=&gt;\&amp;methoda,
                          myMethodB=&gt;\&amp;do_somthing,
                          etc...
                         );
</pre> <h3>Search Functions</h3>
<pre>    %fields = $Con-&gt;SearchRequest();
    %fields = $Con-&gt;SearchRequest(to=&gt;&quot;users.jabber.org&quot;);
    %fields = $Con-&gt;SearchRequest(to=&gt;&quot;users.jabber.org&quot;,
                                  timeout=&gt;10);
    $Con-&gt;SearchSend(to=&gt;&quot;somewhere&quot;,
                     name=&gt;&quot;&quot;,
                     first=&gt;&quot;Bob&quot;,
                     last=&gt;&quot;&quot;,
                     nick=&gt;&quot;bob&quot;,
                     email=&gt;&quot;&quot;,
                     key=&gt;&quot;some key&quot;);
    $Con-&gt;SearchSendData(&quot;users.jabber.org&quot;,
                         first=&gt;&quot;Bob&quot;,
                         last=&gt;&quot;&quot;,
                         nick=&gt;&quot;bob&quot;,
                         email=&gt;&quot;&quot;);
</pre> <h3>Time Functions</h3>
<pre>    $Con-&gt;TimeQuery();
    $Con-&gt;TimeQuery(to=&gt;&quot;bob@jabber.org&quot;);
    %result = $Con-&gt;TimeQuery(mode=&gt;&quot;block&quot;);
    %result = $Con-&gt;TimeQuery(to=&gt;&quot;bob@jabber.org&quot;,
                              mode=&gt;&quot;block&quot;);
    $Con-&gt;TimeSend(to=&gt;&quot;bob@jabber.org&quot;);
</pre> <h3>Version Functions</h3>
<pre>    $Con-&gt;VersionQuery();
    $Con-&gt;VersionQuery(to=&gt;&quot;bob@jabber.org&quot;);
    %result = $Con-&gt;VersionQuery(mode=&gt;&quot;block&quot;);
    %result = $Con-&gt;VersionQuery(to=&gt;&quot;bob@jabber.org&quot;,
                                 mode=&gt;&quot;block&quot;);
    $Con-&gt;VersionSend(to=&gt;&quot;bob@jabber.org&quot;,
                      name=&gt;&quot;Net::Jabber&quot;,
                      ver=&gt;&quot;1.0a&quot;,
                      os=&gt;&quot;Perl&quot;);
</pre> <h2>METHODS</h2> <h3>Basic Functions</h3>
<pre>    Info(name=&gt;string,    - Set some information so that Net::Jabber
         version=&gt;string)   can auto-reply to some packets for you to
                            reduce the work you have to do.
                            NOTE: This requires that you use the
                            SetIQCallBacks methodology and not the
                            SetCallBacks for &lt;iq/&gt; packets.
</pre> <h3>IQ Functions</h3> <h3>Agents Functions</h3>
<pre>    ********************************
    *                              *
    * Deprecated in favor of Disco *
    *                              *
    ********************************
    AgentsGet(to=&gt;string, - takes all of the information and
    AgentsGet()             builds a Net::Jabber::IQ::Agents packet.
                            It then sends that packet either to the
                            server, or to the specified transport,
                            with an ID and waits for that ID to return.
                            Then it looks in the resulting packet and
                            builds a hash that contains the values
                            of the agent list.  The hash is layed out
                            like this:  (NOTE: the jid is the key to
                            distinguish the various agents)
                              $hash{&lt;JID&gt;}-&gt;{order} = 4
                                          -&gt;{name} = &quot;ICQ Transport&quot;
                                          -&gt;{transport} = &quot;ICQ #&quot;
                                          -&gt;{description} = &quot;ICQ..blah..&quot;
                                          -&gt;{service} = &quot;icq&quot;
                                          -&gt;{register} = 1
                                          -&gt;{search} = 1
                                        etc...
                            The order field determines the order that
                            it came from the server in... in case you
                            care.  For more info on the valid fields
                            see the Net::Jabber::Query jabber:iq:agent
                            namespace.
</pre> <h3>Browse Functions</h3>
<pre>    ********************************
    *                              *
    * Deprecated in favor of Disco *
    *                              *
    ********************************
    BrowseRequest(jid=&gt;string, - sends a jabber:iq:browse request to
                  mode=&gt;string,  the jid passed as an argument.
                  timeout=&gt;int)  Returns a hash with the resulting
                                 tree if mode is set to &quot;block&quot;:
                $browse{'category'} = &quot;conference&quot;
                $browse{'children'}-&gt;[0]
                $browse{'children'}-&gt;[1]
                $browse{'children'}-&gt;[11]
                $browse{'jid'} = &quot;conference.jabber.org&quot;
                $browse{'name'} = &quot;Jabber.org Conferencing Center&quot;
                $browse{'ns'}-&gt;[0]
                $browse{'ns'}-&gt;[1]
                $browse{'type'} = &quot;public&quot;
                                 The ns array is an array of the
                                 namespaces that this jid supports.
                                 The children array points to hashs
                                 of this form, and represent the fact
                                 that they can be browsed to.
                                 See MODES above for using the mode
                                 and timeout.
</pre> <h3>Browse DB Functions</h3>
<pre>    BrowseDBDelete(string|Net::Jabber::JID) - delete thes JID browse
                                              data from the DB.
    BrowseDBQuery(jid=&gt;string | NJ::JID, - returns the browse data
                  timeout=&gt;integer,        for the requested JID.  If
                  refresh=&gt;0|1)            the DB does not contain
                                           the data for the JID, then
                                           it attempts to fetch the
                                           data via BrowseRequest().
                                           The timeout is passed to
                                           the BrowseRequest() call,
                                           and refresh tells the DB
                                           to request the data, even
                                           if it already has some.
</pre> <h3>Bytestreams Functions</h3>
<pre>    ByteStreamsProxyRequest(jid=&gt;string, - sends a bytestreams request
                            mode=&gt;string,  to the jid passed as an
                            timeout=&gt;int)  argument.  Returns an array
                                           ref with the resulting tree
                                           if mode is set to &quot;block&quot;.
                                           See ByteStreamsProxyParse
                                           for the format of the
                                           resulting tree.
                                           See MODES above for using
                                           the mode and timeout.
    ByteStreamsProxyParse(Net::Jabber::Query) - parses the query and
                                                returns an array ref
                                                to the resulting tree:
                $host[0]-&gt;{jid} = &quot;bytestreams1.proxy.server&quot;;
                $host[0]-&gt;{host} = &quot;proxy1.server&quot;;
                $host[0]-&gt;{port} = &quot;5006&quot;;
                $host[1]-&gt;{jid} = &quot;bytestreams2.proxy.server&quot;;
                $host[1]-&gt;{host} = &quot;proxy2.server&quot;;
                $host[1]-&gt;{port} = &quot;5007&quot;;
                ...
    ByteStreamsProxyActivate(jid=&gt;string, - sends a bytestreams activate
                             sid=&gt;string,   to the jid passed as an
                             mode=&gt;string,  argument.  Returns 1 if the
                             timeout=&gt;int)  proxy activated (undef if
                                            it did not) if mode is set
                                            to &quot;block&quot;.
                                            sid is the stream id that
                                            is being used to talk about
                                            this stream.
                                            See MODES above for using
                                            the mode and timeout.
    ByteStreamsOffer(jid=&gt;string,         - sends a bytestreams offer
                     sid=&gt;string,           to the jid passed as an
                     streamhosts=&gt;arrayref  argument.  Returns the jid
                     mode=&gt;string,          of the streamhost that the
                     timeout=&gt;int)          user selected if mode is set
                                            to &quot;block&quot;.
                                            streamhosts is the same
                                            format as the array ref
                                            returned from
                                            ByteStreamsProxyParse.
                                            See MODES above for using
                                            the mode and timeout.
</pre> <h3>Disco Functions</h3>
<pre>    DiscoInfoRequest(jid=&gt;string, - sends a disco#info request to
                     node=&gt;string,  the jid passed as an argument,
                     mode=&gt;string,  and the node if specified.
                     timeout=&gt;int)  Returns a hash with the resulting
                                    tree if mode is set to &quot;block&quot;.
                                    See DiscoInfoParse for the format
                                    of the resulting tree.
                                    
                                    See MODES above for using the mode
                                    and timeout.
    DiscoInfoParse(Net::Jabber::Query) - parses the query and
                                         returns a hash ref
                                         to the resulting tree:
             $info{identity}-&gt;[0]-&gt;{category} = &quot;groupchat&quot;;
             $info{identity}-&gt;[0]-&gt;{name} = &quot;Public Chatrooms&quot;;
             $info{identity}-&gt;[0]-&gt;{type} = &quot;public&quot;;
             $info{identity}-&gt;[1]-&gt;{category} = &quot;groupchat&quot;;
             $info{identity}-&gt;[1]-&gt;{name} = &quot;Private Chatrooms&quot;;
             $info{identity}-&gt;[1]-&gt;{type} = &quot;private&quot;;
             $info{feature}-&gt;{http://jabber.org/protocol/disco#info} = 1;
             $info{feature}-&gt;{http://jabber.org/protocol/muc#admin} = 1;
                                    
    DiscoItemsRequest(jid=&gt;string, - sends a disco#items request to
                      mode=&gt;string,  the jid passed as an argument.
                      timeout=&gt;int)  Returns a hash with the resulting
                                     tree if mode is set to &quot;block&quot;.
                                     See DiscoItemsParse for the format
                                     of the resulting tree.
                                    
                                     See MODES above for using the mode
                                     and timeout.
    DiscoItemsParse(Net::Jabber::Query) - parses the query and
                                          returns a hash ref
                                          to the resulting tree:
             $items{jid}-&gt;{node} = name;
             $items{&quot;proxy.server&quot;}-&gt;{&quot;&quot;} = &quot;Bytestream Proxy Server&quot;;
             $items{&quot;conf.server&quot;}-&gt;{&quot;public&quot;} = &quot;Public Chatrooms&quot;;
             $items{&quot;conf.server&quot;}-&gt;{&quot;private&quot;} = &quot;Private Chatrooms&quot;;
</pre> <h3>Feature Negotiation Functions</h3>
<pre>    FeatureNegRequest(jid=&gt;string,       - sends a feature negotiation to
                      features=&gt;hash ref,  the jid passed as an argument,
                      mode=&gt;string,        using the features specified.
                      timeout=&gt;int)        Returns a hash with the resulting
                                           tree if mode is set to &quot;block&quot;.
                                           See DiscoInfoQuery for the format
                                           of the features hash ref.
                                    
                                           See DiscoInfoParse for the format
                                           of the resulting tree.
                                    
                                           See MODES above for using the mode
                                           and timeout.
    FeatureNegParse(Net::Jabber::Query) - parses the query and
                                          returns a hash ref
                                          to the resulting tree:
             $features-&gt;{feat1} = [&quot;opt1&quot;,&quot;opt2&quot;,...];
             $features-&gt;{feat2} = [&quot;optA&quot;,&quot;optB&quot;,...];
             ....
                                          If this is a result:
             $features-&gt;{feat1} = &quot;opt2&quot;;
             $features-&gt;{feat2} = &quot;optA&quot;;
             ....
    FeatureNeqQuery(hash ref) - takes a hash ref and turns it into a
                                feature negotiation query that you can
                                AddQuery into your packaet.  The format
                                of the hash ref is as follows:
             $features-&gt;{feat1} = [&quot;opt1&quot;,&quot;opt2&quot;,...];
             $features-&gt;{feat2} = [&quot;optA&quot;,&quot;optB&quot;,...];
             ....
</pre> <h3>File Transfer Functions</h3>
<pre>    FileTransferOffer(jid=&gt;string,         - sends a file transfer stream
                      sid=&gt;string,           initiation to the jid passed
                      filename=&gt;string,      as an argument.  Returns the
                      mode=&gt;string,          method (if the users accepts),
                      timeout=&gt;int)          undef (if the user declines),
                                             if the mode is set to &quot;block&quot;.
                                             See MODES above for using
                                             the mode and timeout.
</pre> <h3>Last Functions</h3>
<pre>    LastQuery(to=&gt;string,     - asks the jid specified for its last
              mode=&gt;string,     activity.  If the to is blank, then it
              timeout=&gt;int)     queries the server.  Returns a hash with
    LastQuery()                 the various items set if mode is set to
                                &quot;block&quot;:
                                  $last{seconds} - Seconds since activity
                                  $last{message} - Message for activity
                                See MODES above for using the mode
                                and timeout.
    LastSend(to=&gt;string, - sends the specified last to the specified jid.
             hash)         the hash is the seconds and message as shown
                           in the Net::Jabber::Query man page.
    LastActivity() - returns the number of seconds since the last activity
                     by the user.
</pre> <h3>Multi-User Chat Functions</h3>
<pre>    MUCJoin(room=&gt;string,    - Sends the appropriate MUC protocol to join
            server=&gt;string,    the specified room with the specified nick.
            nick=&gt;string,
            password=&gt;string)
</pre> <h3>Register Functions</h3>
<pre>    RegisterSendData(string|JID, - takes the contents of the hash and
                     hash)         builds a jabebr:x:data return packet
                                   which it sends in a Net::Jabber::Query
                                   jabber:iq:register namespace packet.
                                   The first argument is the JID to send
                                   the packet to.  This function returns
                                   an array that looks like this:
                                     [ type , message ]
                                   If type is &quot;ok&quot; then registration was
                                   successful, otherwise message contains
                                   a little more detail about the error.
</pre> <h3>RPC Functions</h3>
<pre>    RPCParse(IQ object) - returns an array.  The first argument tells
                          the status &quot;ok&quot; or &quot;fault&quot;.  The second
                          argument is an array if &quot;ok&quot;, or a hash if
                          &quot;fault&quot;.
    RPCCall(to=&gt;jid|string,     - takes the methodName and params,
            methodName=&gt;string,   builds the RPC calls and sends it
            params=&gt;array,        to the specified address.  Returns
            mode=&gt;string,         the above data from RPCParse.
            timeout=&gt;int)         
                                  See MODES above for using the mode
                                  and timeout.
    RPCResponse(to=&gt;jid|string,      - generates a response back to
                params=&gt;array,         the caller.  If any part of
                faultCode=&gt;int,        fault is specified, then it
                faultString=&gt;string)   wins.
    Note: To ensure that you get the correct type for a param sent
          back, you can specify the type by prepending the type to
          the value:
            &quot;i4:5&quot; or &quot;int:5&quot;
            &quot;boolean:0&quot;
            &quot;string:56&quot;
            &quot;double:5.0&quot;
            &quot;datetime:20020415T11:11:11&quot;
            &quot;base64:....&quot;
    RPCSetCallBacks(method=&gt;function, - sets the callback functions
                    method=&gt;function,   for the specified methods.
                    etc...)             The method comes from the
                                        &lt;methodName/&gt; and is case
                                        sensitive.  The single
                                        arguemnt is a ref to an
                                        array that contains the
                                        &lt;params/&gt;.  The function you
                                        write should return one of two
                                        things:
                                          [&quot;ok&quot;, [...] ]
                                        The [...] is a list of the
                                        &lt;params/&gt; you want to return.
                                          [&quot;fault&quot;, {faultCode=&gt;1,
                                                     faultString=&gt;...} ]
                                        If you set the function to undef,
                                        then the method is removed from
                                        the list.
</pre> <h3>Search Functions</h3>
<pre>    SearchRequest(to=&gt;string,  - send an &lt;iq/&gt; request to the specified
                  mode=&gt;string,  server/transport, if not specified it
                  timeout=&gt;int)  sends to the current active server.
    SearchRequest()              The function returns a hash that
                                 contains the required fields.   Here
                                 is an example of the hash:
                                 $hash{fields}    - The raw fields from
                                                    the iq:register.  To
                                                    be used if there is
                                                    no x:data in the
                                                    packet.
                                 $hash{instructions} - How to fill out
                                                       the form.
                                 $hash{form}   - The new dynamic forms.
                                 In $hash{form}, the fields that are
                                 present are the required fields the
                                 server needs.
                                
                                 See MODES above for using the mode
                                 and timeout.
    SearchSend(to=&gt;string|JID, - takes the contents of the hash and
               hash)             passes it to the SetSearch function
                                 in the Net::Jabber::Query
                                 jabber:iq:search namespace.  And then
                                 sends the packet.
    SearchSendData(string|JID, - takes the contents of the hash and
                   hash)         builds a jabebr:x:data return packet
                                 which it sends in a Net::Jabber::Query
                                 jabber:iq:search namespace packet.
                                 The first argument is the JID to send
                                 the packet to.
</pre> <h3>Time Functions</h3>
<pre>    TimeQuery(to=&gt;string,     - asks the jid specified for its localtime.
              mode=&gt;string,     If the to is blank, then it queries the
              timeout=&gt;int)     server.  Returns a hash with the various
    TimeQuery()                 items set if mode is set to &quot;block&quot;:
                                  $time{utc}     - Time in UTC
                                  $time{tz}      - Timezone
                                  $time{display} - Display string
                                See MODES above for using the mode
                                and timeout.
    TimeSend(to=&gt;string) - sends the current UTC time to the specified
                           jid.
</pre> <h3>Version Functions</h3>
<pre>    VersionQuery(to=&gt;string,     - asks the jid specified for its
                 mode=&gt;string,     client version information.  If the
                 timeout=&gt;int)     to is blank, then it queries the
    VersionQuery()                 server.  Returns ahash with the
                                   various items set if mode is set to
                                   &quot;block&quot;:
                                     $version{name} - Name
                                     $version{ver}  - Version
                                     $version{os}   - Operating System/
                                                        Platform
                                  See MODES above for using the mode
                                  and timeout.
    VersionSend(to=&gt;string,   - sends the specified version information
                name=&gt;string,   to the jid specified in the to.
                ver=&gt;string,
                os=&gt;string)
</pre> <h2>AUTHOR</h2>
<p>Ryan Eatmon</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
