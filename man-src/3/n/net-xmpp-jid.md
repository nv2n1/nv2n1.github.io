---
title: "Net::XMPP::JID(3)"
name: "net-xmpp-jid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-jid/"
description: "Net::XMPP::JID – XMPP JID Module"
---

<p>Net::XMPP::JID – XMPP JID Module</p> <h2>SYNOPSIS</h2>
<p>Net::XMPP::JID is a companion to the Net::XMPP module. It provides the user a simple interface to set and retrieve all parts of a Jabber ID (userid on a server).</p><h2>DESCRIPTION</h2>
<p>To initialize the JID you must pass it the string that represents the jid from the XML packet. Inside the XMPP modules this is done automatically and the JID object is returned instead of a string. For example, in the callback function for the XMPP object foo:</p>

<pre>    use Net::XMPP;
    sub foo {
      my $foo = Net::XMPP::Foo-&gt;new(@_);
      my $from = $foo-&gt;GetFrom();
      my $JID = Net::XMPP::JID-&gt;new($from);
      .
      .
      .
    }
</pre>
<p>You now have access to all of the retrieval functions available.</p>
<p>To create a new JID to send to the server:</p>

<pre>    use Net::XMPP;
    $JID = Net::XMPP::JID-&gt;new();
</pre>
<p>Now you can call the creation functions below to populate the tag before sending it.</p> <h3>Retrieval functions</h3>
<pre>    $userid   = $JID-&gt;GetUserID();
    $server   = $JID-&gt;GetServer();
    $resource = $JID-&gt;GetResource();
    $JID      = $JID-&gt;GetJID();
    $fullJID  = $JID-&gt;GetJID(&quot;full&quot;);
    $baseJID  = $JID-&gt;GetJID(&quot;base&quot;);
</pre> <h3>Creation functions</h3>
<pre>    $JID-&gt;SetJID(userid=&gt;&quot;bob&quot;,
                 server=&gt;&quot;jabber.org&quot;,
                 resource=&gt;&quot;Work&quot;);
    $JID-&gt;SetJID('blue@moon.org/Home');
    $JID-&gt;SetUserID(&quot;foo&quot;);
    $JID-&gt;SetServer(&quot;bar.net&quot;);
    $JID-&gt;SetResource(&quot;Foo Bar&quot;);
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<dl> 
<dt>GetUserID</dt> 
<dd> <pre>  GetUserID()
    </pre> <p>returns a string with the userid of the JID. If the string is an address (bob%jabber.org) then the function will return it as an address (bob@jabber.org).</p> </dd> 
<dt>GetServer</dt> 
<dd> <pre>  GetServer()
    </pre> <p>returns a string with the server of the JID.</p> </dd> 
<dt>GerResource</dt> 
<dd> <pre>  GetResource()
    </pre> <p>returns a string with the resource of the JID.</p> </dd> 
<dt>GetJID</dt> 
<dd> <pre>  GetJID()      
  GetJID(&quot;full&quot;)
  GetJID(&quot;base&quot;)
returns a string that represents the JID stored
within.  If the &quot;full&quot; string is specified, then
you get the full JID, including Resource, which
should be used to send to the server.  If the &quot;base&quot;,
string is specified, then you will just get
user@server, or the base JID.
    </pre> </dd>
</dl> <h3>Creation functions</h3>
<dl> 
<dt>SetJID</dt> 
<dd> <pre>  SetJID(userid=&gt;string,  
         server=&gt;string,  
         resource=&gt;string)
  SetJID(string)
    </pre> <p>set multiple fields in the jid at one time. This is a cumulative and over writing action. If you set the &quot;userid&quot; attribute twice, the second setting is what is used. If you set the server, and then set the resource then both will be in the jid. If all you pass is a string, then that string is used as the JID. For valid settings read the specific Set functions below.</p> </dd> 
<dt>SetUserID</dt> 
<dd> <pre>  SetUserID(string)
    </pre> <p>sets the userid. Must be a valid userid or the server will complain if you try to use this JID to talk to the server. If the string is an address then it will be converted to the % form suitable for using as a User ID.</p> </dd> 
<dt>SerServer</dt> 
<dd> <pre>  SetServer(string)
    </pre> <p>sets the server. Must be a valid host on the network or the server will not be able to talk to it.</p> </dd> 
<dt>SetResource</dt> 
<dd> <pre>  SetResource(string)
    </pre> <p>sets the resource of the userid to talk to.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
