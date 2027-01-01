---
title: "Net::XMPP::Protocol(3)"
name: "net-xmpp-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-protocol/"
description: "Net::XMPP::Protocol – XMPP Protocol Module"
---

<p>Net::XMPP::Protocol – XMPP Protocol Module</p> <h2>SYNOPSIS</h2>
<p>Net::XMPP::Protocol is a module that provides a developer easy access to the XMPP Instant Messaging protocol. It provides high level functions to the Net::XMPP Client object. These functions are inherited by that modules.</p><h2>DESCRIPTION</h2>
<p>Protocol.pm seeks to provide enough high level APIs and automation of the low level APIs that writing a XMPP Client in Perl is trivial. For those that wish to work with the low level you can do that too, but those functions are covered in the documentation for each module.</p>
<p>Net::XMPP::Protocol provides functions to login, send and receive messages, set personal information, create a new user account, manage the roster, and disconnect. You can use all or none of the functions, there is no requirement.</p>
<p>For more information on how the details for how Net::XMPP is written please see the help for Net::XMPP itself.</p>
<p>For more information on writing a Client see Net::XMPP::Client.</p> <h3>Modes</h3>
<p>Several of the functions take a mode argument that let you specify how the function should behave:</p>
<dl> 
<dt>block</dt> 
<dd>send the packet with an ID, and then block until an answer comes back. You can optionally specify a timeout so that you do not block forever.</dd> 
<dt>nonblock</dt> 
<dd>send the packet with an ID, but then return that id and control to the master program. Net::XMPP is still tracking this packet, so you must use the CheckID function to tell when it comes in. (This might not be very useful...)</dd> 
<dt>passthru</dt> 
<dd>send the packet with an ID, but do NOT register it with Net::XMPP, then return the ID. This is useful when combined with the XPath function because you can register a one shot function tied to the id you get back.</dd>
</dl> <h3>Basic Functions</h3>
<pre>    use Net::XMPP qw( Client );
    $Con = Net::XMPP::Client-&gt;new();                  # From
    $status = $Con-&gt;Connect(hostname=&gt;&quot;jabber.org&quot;); # Net::XMPP::Client
    $Con-&gt;SetCallBacks(send=&gt;\&amp;sendCallBack,
                       receive=&gt;\&amp;receiveCallBack,
                       message=&gt;\&amp;messageCallBack,
                       iq=&gt;\&amp;handleTheIQTag);
    $Con-&gt;SetMessageCallBacks(normal=&gt;\&amp;messageNormalCB,
                              chat=&gt;\&amp;messageChatCB);
    $Con-&gt;SetPresenceCallBacks(available=&gt;\&amp;presenceAvailableCB,
                               unavailable=&gt;\&amp;presenceUnavailableCB);
    $Con-&gt;SetIQCallBacks(&quot;custom-namespace&quot;=&gt;
                                             {
                                                 get=&gt;\&amp;iqCustomGetCB,
                                                 set=&gt;\&amp;iqCustomSetCB,
                                                 result=&gt;\&amp;iqCustomResultCB,
                                             },
                                             etc...
                                            );
    $Con-&gt;SetXPathCallBacks(&quot;/message[@type='chat']&quot;=&gt;&amp;messageChatCB,
                            &quot;/message[@type='chat']&quot;=&gt;&amp;otherMessageChatCB,
                            ...
                           );
    $Con-&gt;RemoveXPathCallBacks(&quot;/message[@type='chat']&quot;=&gt;&amp;otherMessageChatCB);
    $Con-&gt;SetDirectXPathCallBacks(&quot;/anything&quot;=&gt;&amp;anythingCB,
                                  &quot;/anotherthing[@foo='bar']&quot;=&gt;&amp;anotherthingFooBarCB,
                                  ...
                                 );
    $Con-&gt;RemoveDirectXPathCallBacks(&quot;/message[@type='chat']&quot;=&gt;&amp;otherMessageChatCB);
    $error = $Con-&gt;GetErrorCode();
    $Con-&gt;SetErrorCode(&quot;Timeout limit reached&quot;);
    $status = $Con-&gt;Process();
    $status = $Con-&gt;Process(5);
    $Con-&gt;Send($object);
    $Con-&gt;Send(&quot;&lt;tag&gt;XML&lt;/tag&gt;&quot;);
    $Con-&gt;Send($object,1);
    $Con-&gt;Send(&quot;&lt;tag&gt;XML&lt;/tag&gt;&quot;,1);
    $Con-&gt;Disconnect();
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
</pre> <h3>Namespace Functions</h3>
<pre>    $Con-&gt;AddNamespace(ns=&gt;&quot;foo:bar&quot;,
                       tag=&gt;&quot;myfoo&quot;,
                       xpath=&gt;{Foo=&gt;{ path=&gt; &quot;foo/text()&quot; },
                               Bar=&gt;{ path=&gt; &quot;bar/text()&quot; },
                               FooBar=&gt;{ type=&gt; &quot;master&quot; },
                              }
                      );
</pre> <h3>Message Functions</h3>
<pre>    $Con-&gt;MessageSend(to=&gt;&quot;bob@jabber.org&quot;,
                      subject=&gt;&quot;Lunch&quot;,
                      body=&gt;&quot;Let's go grab some...\n&quot;,
                      thread=&gt;&quot;ABC123&quot;,
                      priority=&gt;10);
</pre> <h3>Presence Functions</h3>
<pre>    $Con-&gt;PresenceSend();
    $Con-&gt;PresenceSend(type=&gt;&quot;unavailable&quot;);
    $Con-&gt;PresenceSend(show=&gt;&quot;away&quot;);
    $Con-&gt;PresenceSend(signature=&gt;...signature...);
</pre> <h3>Subscription Functions</h3>
<pre>    $Con-&gt;Subscription(type=&gt;&quot;subscribe&quot;,
                       to=&gt;&quot;bob@jabber.org&quot;);
    $Con-&gt;Subscription(type=&gt;&quot;unsubscribe&quot;,
                       to=&gt;&quot;bob@jabber.org&quot;);
    $Con-&gt;Subscription(type=&gt;&quot;subscribed&quot;,
                       to=&gt;&quot;bob@jabber.org&quot;);
    $Con-&gt;Subscription(type=&gt;&quot;unsubscribed&quot;,
                       to=&gt;&quot;bob@jabber.org&quot;);
</pre> <h3>Presence DB Functions</h3>
<pre>    $Con-&gt;PresenceDB();
    $Con-&gt;PresenceDBParse(Net::XMPP::Presence);
    $Con-&gt;PresenceDBDelete(&quot;bob\@jabber.org&quot;);
    $Con-&gt;PresenceDBDelete(Net::XMPP::JID);
    $Con-&gt;PresenceDBClear();
    $presence  = $Con-&gt;PresenceDBQuery(&quot;bob\@jabber.org&quot;);
    $presence  = $Con-&gt;PresenceDBQuery(Net::XMPP::JID);
    @resources = $Con-&gt;PresenceDBResources(&quot;bob\@jabber.org&quot;);
    @resources = $Con-&gt;PresenceDBResources(Net::XMPP::JID);
</pre> <h3>IQ Functions</h3> <h3>Auth Functions</h3>
<pre>    @result = $Con-&gt;AuthSend();
    @result = $Con-&gt;AuthSend(username=&gt;&quot;bob&quot;,
                             password=&gt;&quot;bobrulez&quot;,
                             resource=&gt;&quot;Bob&quot;);
</pre> <h3>Register Functions</h3>
<pre>    %hash   = $Con-&gt;RegisterRequest();
    %hash   = $Con-&gt;RegisterRequest(to=&gt;&quot;transport.jabber.org&quot;);
    %hash   = $Con-&gt;RegisterRequest(to=&gt;&quot;transport.jabber.org&quot;,
                                    timeout=&gt;10);
    @result = $Con-&gt;RegisterSend(to=&gt;&quot;somewhere&quot;,
                                 username=&gt;&quot;newuser&quot;,
                                 resource=&gt;&quot;New User&quot;,
                                 password=&gt;&quot;imanewbie&quot;,
                                 email=&gt;&quot;newguy@new.com&quot;,
                                 key=&gt;&quot;some key&quot;);
</pre> <h3>Roster Functions</h3>
<pre>    $Roster = $Con-&gt;Roster();
    %roster = $Con-&gt;RosterParse($iq);
    %roster = $Con-&gt;RosterGet();
    $Con-&gt;RosterRequest();
    $Con-&gt;RosterAdd(jid=&gt;&quot;bob\@jabber.org&quot;,
                    name=&gt;&quot;Bob&quot;);
    $Con-&gt;RosterRemove(jid=&gt;&quot;bob@jabber.org&quot;);
</pre> <h3>Roster DB Functions</h3>
<pre>    $Con-&gt;RosterDB();
    $Con-&gt;RosterDBParse(Net::XMPP::IQ);
    $Con-&gt;RosterDBAdd(&quot;bob\@jabber.org&quot;,
                      name=&gt;&quot;Bob&quot;,
                      groups=&gt;[&quot;foo&quot;]
                     );
    $Con-&gt;RosterDBRemove(&quot;bob\@jabber.org&quot;);
    $Con-&gt;RosterDBRemove(Net::XMPP::JID);
    $Con-&gt;RosterDBClear();
    if ($Con-&gt;RosterDBExists(&quot;bob\@jabber.org&quot;)) { ...
    if ($Con-&gt;RosterDBExists(Net::XMPP::JID)) { ...
    @jids = $Con-&gt;RosterDBJIDs();
    if ($Con-&gt;RosterDBGroupExists(&quot;foo&quot;)) { ...
    @groups = $Con-&gt;RosterDBGroups();
    @jids = $Con-&gt;RosterDBGroupJIDs(&quot;foo&quot;);
    @jids = $Con-&gt;RosterDBNonGroupJIDs();
    %hash = $Con-&gt;RosterDBQuery(&quot;bob\@jabber.org&quot;);
    %hash = $Con-&gt;RosterDBQuery(Net::XMPP::JID);
    $value = $Con-&gt;RosterDBQuery(&quot;bob\@jabber.org&quot;,&quot;name&quot;);
    $value = $Con-&gt;RosterDBQuery(Net::XMPP::JID,&quot;groups&quot;);
</pre> <h2>METHODS</h2> <h3>Basic Functions</h3>
<dl> 
<dt><b>GetErrorCode()</b></dt> 
<dd>returns a string that will hopefully contain some useful information about why a function returned an undef to you.</dd> 
<dt>SetErrorCode</dt> 
<dd> <pre>  SetErrorCode(string)
    </pre> <p>set a useful error message before you return an undef to the caller.</p> </dd> 
<dt>SetCallBacks</dt> 
<dd> <pre>  SetCallBacks(message=&gt;function, 
                 presence=&gt;function,
                 iq=&gt;function,      
                 send=&gt;function,    
                 receive=&gt;function, 
                 update=&gt;function)
    </pre> <p>sets the callback functions for the top level tags listed. The available tags to look for are &lt;message/&gt;, &lt;presence/&gt;, and &lt;iq/&gt;. If a packet is received with an ID which is found in the registered ID list (see RegisterID below) then it is not sent to these functions, instead it is inserted into a LIST and can be retrieved by some functions we will mention later.</p> <p>send and receive are used to log what XML is sent and received. update is used as way to update your program while waiting for a packet with an ID to be returned (useful for GUI apps).</p> <p>A major change that came with the last release is that the session id is passed to the callback as the first argument. This was done to facilitate the Server module.</p> <p>The next argument depends on which callback you are talking about. message, presence, and iq all get passed in Net::XMPP objects that match those types. send and receive get passed in strings. update gets passed nothing, not even the session id.</p> <p>If you set the function to undef, then the callback is removed from the list.</p> </dd> 
<dt>SetPresenceCallBacks</dt> 
<dd> <pre>  SetPresenceCallBacks(type=&gt;function etc...)
    </pre> <p>sets the callback functions for the specified presence type. The function takes types as the main key, and lets you specify a function for each type of packet you can get.</p>  <pre>  &quot;available&quot;
  &quot;unavailable&quot;
  &quot;subscribe&quot;
  &quot;unsubscribe&quot;
  &quot;subscribed&quot;
  &quot;unsubscribed&quot;
  &quot;probe&quot;
  &quot;error&quot;
    </pre> <p>When it gets a &lt;presence/&gt; packet it checks the type='' for a defined callback. If there is one then it calls the function with two arguments:</p>  <pre>  the session ID, and the
  Net::XMPP::Presence object.
    </pre> <p>If you set the function to undef, then the callback is removed from the list.</p> <p>NOTE: If you use this, which is a cleaner method, then you must *NOT* specify a callback for presence in the SetCallBacks function.</p>  <pre> Net::XMPP defines a few default
 callbacks for various types:
 &quot;subscribe&quot; -
   replies with subscribed
 &quot;unsubscribe&quot; -
   replies with unsubscribed
 &quot;subscribed&quot; -
   replies with subscribed
 &quot;unsubscribed&quot; -
   replies with unsubscribed
    </pre> </dd> 
<dt>SetMessageCallBacks</dt> 
<dd> <pre>    SetMessageCallBacks(type=&gt;function, etc...)
    </pre> <p>sets the callback functions for the specified message type. The function takes types as the main key, and lets you specify a function for each type of packet you can get.</p>  <pre> &quot;normal&quot;
 &quot;chat&quot;
 &quot;groupchat&quot;
 &quot;headline&quot;
 &quot;error&quot;
    </pre> <p>When it gets a &lt;message/&gt; packet it checks the type='' for a defined callback. If there is one then it calls the function with two arguments:</p>  <pre>  the session ID, and the
  Net::XMPP::Message object.
    </pre> <p>If you set the function to undef, then the callback is removed from the list.</p> <p>NOTE: If you use this, which is a cleaner method, then you must *NOT* specify a callback for message in the SetCallBacks function.</p> </dd> 
<dt>SetIQCallBacks</dt> 
<dd> <pre>  SetIQCallBacks(namespace=&gt;{      
                     get=&gt;function,  
                     set=&gt;function,  
                     result=&gt;function
                   },                
                   etc...)
    </pre> <p>sets the callback functions for the specified namespace. The function takes namespaces as the main key, and lets you specify a function for each type of packet you can get.</p>  <pre>  &quot;get&quot;
  &quot;set&quot;
  &quot;result&quot;
    </pre> <p>When it gets an &lt;iq/&gt; packet it checks the type='' and the xmlns='' for a defined callback. If there is one then it calls the function with two arguments: the session ID, and the Net::XMPP::xxxx object.</p> <p>If you set the function to undef, then the callback is removed from the list.</p> <p>NOTE: If you use this, which is a cleaner method, then you must *NOT* specify a callback for iq in the SetCallBacks function.</p> </dd> 
<dt>SetXPathCallBacks</dt> 
<dd> <pre>  SetXPathCallBacks(xpath=&gt;function, etc...)
    </pre> <p>registers a callback function for each xpath specified. If Net::XMPP matches the xpath, then it calls the function with two arguments:</p>  <pre>  the session ID, and the
  Net::XMPP::Message object.
    </pre> <p>Xpaths are rooted at each packet:</p>  <pre>  /message[@type=&quot;chat&quot;]
  /iq/*[xmlns=&quot;jabber:iq:roster&quot;][1]
  ...
    </pre> </dd> 
<dt>RemoveXPathCallBacks</dt> 
<dd> <pre> RemoveXPathCallBacks(xpath=&gt;function, etc...)
    </pre> <p>unregisters a callback function for each xpath specified.</p> </dd> 
<dt>SetDirectXPathCallBacks</dt> 
<dd> <pre> SetDirectXPathCallBacks(xpath=&gt;function, etc...)
    </pre> <p>registers a callback function for each xpath specified. If Net::XMPP matches the xpath, then it calls the function with two arguments:</p>  <pre>  the session ID, and the
  XML::Stream::Node object.
    </pre> <p>Xpaths are rooted at each packet:</p>  <pre>  /anything
  /anotherthing/foo/[1]
  ...
    </pre> <p>The big difference between this and regular XPathCallBacks is the fact that this passes in the XML directly and not a Net::XMPP based object.</p> </dd> 
<dt>RemoveDirectXPathCallBacks</dt> 
<dd> <pre>  RemoveDirectXPathCallBacks(xpath=&gt;function, etc...)
    </pre> <p>unregisters a callback function for each xpath specified.</p> </dd> 
<dt>Process</dt> 
<dd> <pre>    Process(integer)
takes the timeout period as an argument.  If no
timeout is listed then the function blocks until
a packet is received.  Otherwise it waits that
number of seconds and then exits so your program
can continue doing useful things.  NOTE: This is
important for GUIs.  You need to leave time to
process GUI commands even if you are waiting for
packets.  The following are the possible return
values, and what they mean:
    1   - Status ok, data received.
    0   - Status ok, no data received.
  undef - Status not ok, stop processing.
    </pre> <p>IMPORTANT: You need to check the output of every Process. If you get an undef then the connection died and you should behave accordingly.</p> </dd> 
<dt>Send</dt> 
<dd> <pre>    Send(object, ignoreActivity) 
    Send(string, ignoreActivity)
    </pre> <p>takes either a Net::XMPP::xxxxx object or an XML string as an argument and sends it to the server. If you set ignoreActivty to 1, then the XML::Stream module will not record this packet as couting towards user activity.</p> </dd>
</dl> <h3>ID Functions</h3>
<dl> 
<dt>SendWithID</dt> 
<dd> <pre>    SendWithID(object)
    SendWithID(string)
    </pre> <p>takes either a Net::XMPP::xxxxx object or an XML string as an argument, adds the next available ID number and sends that packet to the server. Returns the ID number assigned.</p> </dd> 
<dt>SendAndReceiveWithID</dt> 
<dd> <pre>    SendAndReceiveWithID(object, timeout)
    SendAndReceiveWithID(string, timeout)
    </pre> <p>uses SendWithID and WaitForID to provide a complete way to send and receive packets with IDs. Can take either a Net::XMPP::xxxxx object or an XML string. Returns the proper Net::XMPP::xxxxx object based on the type of packet received. The timeout is passed on to WaitForID, see that function for how the timeout works.</p> </dd> 
<dt>ReceivedID</dt> 
<dd> <pre> ReceivedID(integer)
    </pre> <p>returns 1 if a packet has been received with specified ID, 0 otherwise.</p> </dd> 
<dt>GetID</dt> 
<dd> <pre>    GetID(integer)
    </pre> <p>returns the proper Net::XMPP::xxxxx object based on the type of packet received with the specified ID. If the ID has been received the GetID returns 0.</p> </dd> 
<dt>WaitForID</dt> 
<dd> <pre>  WaitForID(integer, timeout)
    </pre> <p>blocks until a packet with the ID is received. Returns the proper Net::XMPP::xxxxx object based on the type of packet received. If the timeout limit is reached then if the packet does come in, it will be discarded.</p> <p>NOTE: Only &lt;iq/&gt; officially support ids, so sending a &lt;message/&gt;, or &lt;presence/&gt; with an id is a risk. The server will ignore the id tag and pass it through, so both clients must support the id tag for these functions to be useful.</p> </dd>
</dl> <h3>Namespace Functions</h3>
<dl> 
<dt>AddNamespace</dt> 
<dd> <pre>    AddNamespace(ns=&gt;string, 
                 tag=&gt;string,
                 xpath=&gt;hash)
    </pre> <p>This function is very complex. It is a little too complex to discuss within the confines of this small paragraph. Please refer to the man page for Net::XMPP::Namespaces for the full documentation on this subject.</p> </dd>
</dl> <h3>Message Functions</h3>
<dl> 
<dt>MessageSend</dt> 
<dd> <pre>    MessageSend(hash)
    </pre> <p>takes the hash and passes it to SetMessage in Net::XMPP::Message (refer there for valid settings). Then it sends the message to the server.</p> </dd>
</dl> <h3>Presence Functions</h3>
<dl> 
<dt>PresenceSend</dt> 
<dd> <pre>  PresenceSend()
  PresenceSend(hash, signature=&gt;string)
    </pre> <p>No arguments will send an empty Presence to the server to tell it that you are available. If you provide a hash, then it will pass that hash to the <b>SetPresence()</b> function as defined in the Net::XMPP::Presence module. Optionally, you can specify a signature and a jabber:x:signed will be placed in the &lt;presence/&gt;.</p> </dd>
</dl> <h3>Subscription Functions</h3>
<dl> 
<dt>Subscription</dt> 
<dd> <pre> Subscription(hash)
    </pre> <p>taks the hash and passes it to SetPresence in Net::XMPP::Presence (refer there for valid settings). Then it sends the subscription to server.</p> <p>The valid types of subscription are:</p>  <pre>  subscribe    - subscribe to JID's presence
  unsubscribe  - unsubscribe from JID's presence
  subscribed   - response to a subscribe
  unsubscribed - response to an unsubscribe
    </pre> </dd>
</dl> <h3>Presence DB Functions</h3>
<dl> 
<dt>PresenceDB</dt> 
<dd> <pre> PresenceDB()
    </pre> <p>Tell the object to initialize the callbacks to automatically populate the Presence DB.</p> </dd> 
<dt>PresenceDBParse</dt> 
<dd> <pre>  PresenceDBParse(Net::XMPP::Presence)
    </pre> <p>for every presence that you receive pass the Presence object to the DB so that it can track the resources and priorities for you. Returns either the presence passed in, if it not able to parsed for the DB, or the current presence as found by the PresenceDBQuery function.</p> </dd> 
<dt>PresenceDBDelete</dt> 
<dd> <pre>  PresenceDBDelete(string|Net::XMPP::JID)
    </pre> <p>delete thes JID entry from the DB.</p> </dd> 
<dt>PresenceDBClear</dt> 
<dd> <pre> PresenceDBClear()
    </pre> <p>delete all entries in the database.</p> </dd> 
<dt>PresenceDBQuery</dt> 
<dd> <pre>  PresenceDBQuery(string|Net::XMPP::JID)
    </pre> <p>returns the NX::Presence that was last received for the highest priority of this JID. You can pass it a string or a NX::JID object.</p> </dd> 
<dt>PresenceDBResources</dt> 
<dd> <pre>  PresenceDBResources(string|Net::XMPP::JID)
    </pre> <p>returns an array of resources in order from highest priority to lowest.</p> </dd>
</dl> <h3>IQ Functions</h3> <h3>Auth Functions</h3>
<dl> 
<dt>AuthSend</dt> 
<dd> <pre>    AuthSend(username=&gt;string,
             password=&gt;string,
             resource=&gt;string)
    </pre> <p>takes all of the information and builds a Net::XMPP::IQ::Auth packet. It then sends that packet to the server with an ID and waits for that ID to return. Then it looks in resulting packet and determines if authentication was successful for not. The array returned from AuthSend looks like this:</p>  <pre>  [ type , message ]
    </pre> <p>If type is &quot;ok&quot; then authentication was successful, otherwise message contains a little more detail about the error.</p> </dd>
</dl> <h3>IQ::Register Functions</h3>
<dl> 
<dt>RegisterRequest</dt> 
<dd> <pre> RegisterRequest(to=&gt;string,  timeout=&gt;int)
 RegisterRequest()
    </pre> <p>send an &lt;iq/&gt; request to the specified server/transport, if not specified it sends to the current active server. The function returns a hash that contains the required fields. Here is an example of the hash:</p> <p>$hash{fields} - The raw fields from <br/> the iq:register. <br/> To be used if there <br/> is no x:data in the <br/> packet.</p> <p>$hash{instructions} - How to fill out <br/> the form.</p> <p>$hash{form} - The new dynamic forms.</p> <p>In $hash{form}, the fields that are present are the required fields the server needs.</p> </dd> 
<dt>RegisterSend</dt> 
<dd> <pre>  RegisterSend(hash)
    </pre> <p>takes the contents of the hash and passes it to the SetRegister function in the module Net::XMPP::Query jabber:iq:register namespace. This function returns an array that looks like this:</p>  <pre>  [ type , message ]
    </pre> <p>If type is &quot;ok&quot; then registration was successful, otherwise message contains a little more detail about the error.</p> </dd>
</dl> <h3>Roster Functions</h3>
<dl> 
<dt>Roster</dt> 
<dd> <pre>    Roster()
    </pre> <p>returns a Net::XMPP::Roster object. This will automatically intercept all of the roster and presence packets sent from the server and give you an accurate Roster. For more information please read the man page for Net::XMPP::Roster.</p> </dd> 
<dt>RosterParse</dt> 
<dd> <pre>    RosterParse(IQ object)
    </pre> <p>returns a hash that contains the roster parsed into the following data structure:</p>  <pre>  $roster{'bob@jabber.org'}-&gt;{name}
                      - Name you stored in the roster
  $roster{'bob@jabber.org'}-&gt;{subscription}
                      - Subscription status
                        (to, from, both, none)
  $roster{'bob@jabber.org'}-&gt;{ask}
                      - The ask status from this user
                        (subscribe, unsubscribe)
  $roster{'bob@jabber.org'}-&gt;{groups}
                      - Array of groups that
                        bob@jabber.org is in
    </pre> </dd> 
<dt>RosterGet</dt> 
<dd> <pre>  RosterGet()
    </pre> <p>sends an empty Net::XMPP::IQ::Roster tag to the server so the server will send the Roster to the client. Returns the above hash from RosterParse.</p> </dd> 
<dt>RosterRequest</dt> 
<dd> <pre>  RosterRequest()
    </pre> <p>sends an empty Net::XMPP::IQ::Roster tag to the server so the server will send the Roster to the client.</p> </dd> 
<dt>RosterAdd</dt> 
<dd> <pre>    RosterAdd(hash)
    </pre> <p>sends a packet asking that the jid be added to the roster. The hash format is defined in the SetItem function in the Net::XMPP::Query jabber:iq:roster namespace.</p> </dd> 
<dt>RosterRemove</dt> 
<dd> <pre> RosterRemove(hash)
    </pre> <p>sends a packet asking that the jid be removed from the roster. The hash format is defined in the SetItem function in the Net::XMPP::Query jabber:iq:roster namespace.</p> </dd>
</dl> <h3>Roster DB Functions</h3>
<dl> 
<dt>RosterDB</dt> 
<dd> <pre>    RosterDB()
    </pre> <p>Tell the object to initialize the callbacks to automatically populate the Roster DB. If you do this, then make sure that you call <b>RosterRequest()</b> instead of <b>RosterGet()</b> so that the callbacks can catch it and parse it.</p> </dd> 
<dt>RosterDBParse</dt> 
<dd> <pre>    RosterDBParse(IQ object)
    </pre> <p>If you want to manually control the database, then you can pass in all iq packets with jabber:iq:roster queries to this function.</p> </dd> 
<dt>RosterDBAdd</dt> 
<dd> <pre>  RosterDBAdd(jid,hash)
    </pre> <p>Add a new JID into the roster DB. The JID is either a string, or a Net::XMPP::JID object. The hash must be the same format as the has returned by RosterParse above, and is the actual hash, not a reference.</p> </dd> 
<dt>RosterDBRemove</dt> 
<dd> <pre>  RosterDBRemove(jid)
    </pre> <p>Remove a JID from the roster DB. The JID is either a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>RosterDBClear</dt> 
<dd>Remove all JIDs from the roster DB.</dd> 
<dt>RosterDBExists</dt> 
<dd> <pre> RosterDBExists(jid)
    </pre> <p>return 1 if the JID exists in the roster DB, undef otherwise. The JID is either a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>RosterDBJIDs</dt> 
<dd> <pre>  RosterDBJIDs()
    </pre> <p>returns a list of Net::XMPP::JID objects that represents all of the JIDs in the DB.</p> </dd> 
<dt>RosterDBGroups</dt> 
<dd>returns the complete list of roster groups in the roster.</dd> 
<dt>RosterDBGroupExists</dt> 
<dd> <pre>    RosterDBGroupExists(group)
    </pre> <p>return 1 if the group is a group in the roster DB, undef otherwise.</p> </dd> 
<dt>RosterDBGroupJIDs</dt> 
<dd> <pre>    RosterDBGroupJIDs(group)
    </pre> <p>returns a list of Net::XMPP::JID objects that represents all of the JIDs in the specified roster group.</p> </dd> 
<dt>RosterDBNonGroupJIDs</dt> 
<dd>returns a list of Net::XMPP::JID objects that represents all of the JIDs not in a roster group.</dd> 
<dt>RosterDBQuery</dt> 
<dd> <pre>  RosterDBQuery(jid)
    </pre> <p>returns a hash containing the data from the roster DB for the specified JID. The JID is either a string, or a Net::XMPP::JID object. The hash format the same as in RosterParse above.</p> </dd> 
<dt>RosterDBQuery</dt> 
<dd> <pre>  RosterDBQuery(jid,key)
    </pre> <p>returns the entry from the above hash for the given key. The available keys are: <br/> name, ask, subsrcription and groups The JID is either a string, or a Net::XMPP::JID object.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
