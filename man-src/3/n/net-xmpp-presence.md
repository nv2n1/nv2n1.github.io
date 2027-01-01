---
title: "Net::XMPP::Presence(3)"
name: "net-xmpp-presence"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-presence/"
description: "Net::XMPP::Presence – XMPP Presence Module"
---

<p>Net::XMPP::Presence – XMPP Presence Module</p> <h2>SYNOPSIS</h2>
<p>Net::XMPP::Presence is a companion to the Net::XMPP module. It provides the user a simple interface to set and retrieve all parts of an XMPP Presence.</p><h2>DESCRIPTION</h2>
<p>A Net::XMPP::Presence object is passed to the callback function for the message. Also, the first argument to the callback functions is the session ID from XML::Streams. There are some cases where you might want this information, like if you created a Client that connects to two servers at once, or for writing a mini server.</p>

<pre>    use Net::XMPP;
    sub presence {
      my ($sid,$Pres) = @_;
      .
      .
      .
    }
</pre>
<p>You now have access to all of the retrieval functions available.</p>
<p>To create a new presence to send to the server:</p>

<pre>    use Net::XMPP;
    $Pres = Net::XMPP::Presence-&gt;new();
</pre>
<p>Now you can call the creation functions below to populate the tag before sending it.</p> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<dl> 
<dt>GetTo</dt> 
<dd> <pre>  GetTo()
    </pre> <p>returns the value in the to='' attribute for the &lt;presence/&gt;.</p>  <pre>  GetTo(&quot;jid&quot;)
    </pre> <p>If you specify &quot;jid&quot; as an argument then a Net::XMPP::JID object is returned and you can easily parse the parts of the JID.</p>  <pre>  $to    = $Pres-&gt;GetTo();
  $toJID = $Pres-&gt;GetTo(&quot;jid&quot;);
    </pre> </dd> 
<dt>GetFrom</dt> 
<dd> <pre>  GetFrom()
    </pre> <p>returns the value in the from='' attribute for the &lt;presence/&gt;.</p>  <pre>  GetFrom(&quot;jid&quot;)
    </pre> <p>If you specify &quot;jid&quot; as an argument then a Net::XMPP::JID object is returned and you can easily parse the parts of the JID.</p>  <pre>  $from    = $Pres-&gt;GetFrom();
  $fromJID = $Pres-&gt;GetFrom(&quot;jid&quot;);
    </pre> </dd> 
<dt>GetType</dt> 
<dd> <pre>  GetType()
    </pre> <p>returns the type='' attribute of the &lt;presence/&gt;. Each presence is one of seven types:</p>  <pre>  available       available to receive messages; default
  unavailable     unavailable to receive anything
  subscribe       ask the recipient to subscribe you
  subscribed      tell the sender they are subscribed
  unsubscribe     ask the recipient to unsubscribe you
  unsubscribed    tell the sender they are unsubscribed
  probe           probe
  $type = $Pres-&gt;GetType();
    </pre> </dd> 
<dt>GetStatus</dt> 
<dd> <pre>  GetStatus()
    </pre> <p>returns a string with the current status of the resource.</p>  <pre>  $status = $Pres-&gt;GetStatus();
    </pre> </dd> 
<dt>GetPriority</dt> 
<dd> <pre>  GetPriority()
    </pre> <p>returns an integer with the priority of the resource The default is 0 if there is no priority in this presence.</p>  <pre>  $priority = $Pres-&gt;GetPriority();
    </pre> </dd> 
<dt>GetShow</dt> 
<dd> <pre>  GetShow()
    </pre> <p>Returns a string with the state the client should show.</p>  <pre>  $show = $Pres-&gt;GetShow();
    </pre> </dd>
</dl> <h3>Creation functions</h3>
<dl> 
<dt>SetPresence</dt> 
<dd> <pre>  SetPresence(to=&gt;string|JID    
              from=&gt;string|JID, 
              type=&gt;string,     
              status=&gt;string,   
              priority=&gt;integer,
              meta=&gt;string,     
              icon=&gt;string,     
              show=&gt;string,     
              loc=&gt;string)
    </pre> <p>set multiple fields in the &lt;presence/&gt; at one time. This is a cumulative and over writing action. If you set the &quot;to&quot; attribute twice, the second setting is what is used. If you set the status, and then set the priority then both will be in the &lt;presence/&gt; tag. For valid settings read the specific Set functions below.</p>  <pre>  $Pres-&gt;SetPresence(TYPE=&gt;&quot;away&quot;, StatuS=&gt;&quot;Out for lunch&quot;);
    </pre> </dd> 
<dt>SetTo</dt> 
<dd> <pre>  SetTo(string)
  SetTo(JID)
    </pre> <p>sets the to attribute. You can either pass a string or a JID object. They must be valid JIDs or the server will return an error message. (ie. bob@jabber.org/Silent Bob, etc...)</p>  <pre>  $Pres-&gt;SetTo(&quot;bob\@jabber.org&quot;);
    </pre> </dd> 
<dt>SetFrom</dt> 
<dd> <pre>  SetFrom(string)
    </pre> <p>sets the from='' attribute. You can either pass</p>  <pre>  SetFrom(JID)
    </pre> <p>A string or a JID object. They must be valid JIDs or the server will return an error message. (ie. jabber:bob@jabber.org/Work) This field is not required if you are writing a Client since the server will put the JID of your connection in there to prevent spamming.</p>  <pre>  $Pres-&gt;SetFrom(&quot;jojo\@jabber.org&quot;);
    </pre> </dd> 
<dt>SetType</dt> 
<dd> <pre>  SetType(string)
    </pre> <p>sets the type attribute. Valid settings are:</p>  <pre>  available      available to receive messages; default
  unavailable    unavailable to receive anything
  subscribe      ask the recipient to subscribe you
  subscribed     tell the sender they are subscribed
  unsubscribe    ask the recipient to unsubscribe you
  unsubscribed   tell the sender they are unsubscribed
  probe          probe
  $Pres-&gt;SetType(&quot;unavailable&quot;);
    </pre> </dd> 
<dt>SetStatus</dt> 
<dd> <pre>  SetStatus(string)
    </pre> <p>sets the status tag to be whatever string the user wants associated with that resource.</p>  <pre>  $Pres-&gt;SetStatus(&quot;Taking a nap&quot;);
    </pre> </dd> 
<dt>SetPriority</dt> 
<dd> <pre>  SetPriority(integer)
    </pre> <p>sets the priority of this resource. The highest resource attached to the xmpp account is the one that receives the messages.</p>  <pre>  $Pres-&gt;SetPriority(10);
    </pre> </dd> 
<dt>SetShow</dt> 
<dd> <pre>  SetShow(string)
    </pre> <p>Sets the name of the icon or string to display for this resource.</p>  <pre>  $Pres-&gt;SetShow(&quot;away&quot;);
    </pre> </dd> 
<dt>Reply</dt> 
<dd> <pre>  Reply(hash)
    </pre> <p>creates a new Presence object and populates the to/from fields. If you specify a hash the same as with SetPresence then those values will override the Reply values.</p>  <pre>  $Reply = $Pres-&gt;Reply();
  $Reply = $Pres-&gt;Reply(type=&gt;&quot;subscribed&quot;);
    </pre> </dd>
</dl> <h3>Removal functions</h3>
<dl> 
<dt>RemoveTo</dt> 
<dd>removes the to attribute from the &lt;presence/&gt;.  <pre>  $Pres-&gt;RemoveTo();
    </pre> </dd> 
<dt>RemoveFrom</dt> 
<dd>removes the from attribute from the &lt;presence/&gt;.  <pre> $Pres-&gt;RemoveFrom();
    </pre> </dd> 
<dt>RemoveType</dt> 
<dd>removes the type attribute from the &lt;presence/&gt;.  <pre> $Pres-&gt;RemoveType();
    </pre> </dd> 
<dt>RemoveStatus</dt> 
<dd>removes the &lt;status/&gt; element from the &lt;presence/&gt;.  <pre> $Pres-&gt;RemoveStatus();
    </pre> </dd> 
<dt>RemovePriority</dt> 
<dd>removes the &lt;priority/&gt; element from the &lt;presence/&gt;.  <pre> $Pres-&gt;RemovePriority();
    </pre> </dd> 
<dt>RemoveShow</dt> 
<dd>removes the &lt;show/&gt; element from the &lt;presence/&gt;.  <pre>  $Pres-&gt;RemoveShow();
    </pre> </dd>
</dl> <h3>Test functions</h3>
<dl> 
<dt>DefinedTo</dt> 
<dd>returns 1 if the to attribute is defined in the &lt;presence/&gt;, 0 otherwise.  <pre>  $test = $Pres-&gt;DefinedTo();
    </pre> </dd> 
<dt>DefinedFrom</dt> 
<dd>returns 1 if the from attribute is defined in the &lt;presence/&gt;, 0 otherwise.  <pre> $test = $Pres-&gt;DefinedFrom();
    </pre> </dd> 
<dt>DefinedType</dt> 
<dd>returns 1 if the type attribute is defined in the &lt;presence/&gt;, 0 otherwise.  <pre>  $test = $Pres-&gt;DefinedType();
    </pre> </dd> 
<dt>DefinedStatus</dt> 
<dd>returns 1 if &lt;status/&gt; is defined in the &lt;presence/&gt;, 0 otherwise.  <pre>  $test = $Pres-&gt;DefinedStatus();
    </pre> </dd> 
<dt>DefinedPriority</dt> 
<dd>returns 1 if &lt;priority/&gt; is defined in the &lt;presence/&gt;, 0 otherwise.  <pre>  $test = $Pres-&gt;DefinedPriority();
    </pre> </dd> 
<dt>DefinedShow</dt> 
<dd>returns 1 if &lt;show/&gt; is defined in the &lt;presence/&gt;, 0 otherwise.  <pre>  $test = $Pres-&gt;DefinedShow();
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
