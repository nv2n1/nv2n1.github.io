---
title: "Net::XMPP::Roster(3)"
name: "net-xmpp-roster"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-roster/"
description: "Net::XMPP::Roster – XMPP Roster Object"
---

<p>Net::XMPP::Roster – XMPP Roster Object</p> <h2>SYNOPSIS</h2>
<p>Net::XMPP::Roster is a module that provides a developer an easy interface to an XMPP roster. It provides high level functions to query, update, and manage a user's roster.</p><h2>DESCRIPTION</h2>
<p>The Roster object seeks to provide an easy to use API for interfacing with a user's roster. When you instantiate it, it automatically registers with the connection to receivce the correct packets so that it can track all roster updates, and presence packets.</p> <h3>Basic Functions</h3>
<pre>  my $Client = Net::XMPP::Client-&gt;new(...);
  my $Roster = Net::XMPP::Roster-&gt;new(connection=&gt;$Client);
    or
  my $Roster = $Client-&gt;Roster();
  $Roster-&gt;clear();
  if ($Roster-&gt;exists('bob@jabber.org')) { ... }
  if ($Roster-&gt;exists(Net::XMPP::JID)) { ... }
  if ($Roster-&gt;groupExists(&quot;Friends&quot;)) { ... }
  my @groups = $Roster-&gt;groups();
  my @jids    = $Roster-&gt;jids();
  my @friends = $Roster-&gt;jids(&quot;group&quot;,&quot;Friends&quot;);
  my @unfiled = $Roster-&gt;jids(&quot;nogroup&quot;);
  if ($Roster-&gt;online('bob@jabber.org')) { ... }
  if ($Roster-&gt;online(Net::XMPP::JID)) { ... }
  my %hash = $Roster-&gt;query('bob@jabber.org');
  my %hash = $Roster-&gt;query(Net::XMPP::JID);
  my $name = $Roster-&gt;query('bob@jabber.org',&quot;name&quot;);
  my $ask  = $Roster-&gt;query(Net::XMPP::JID,&quot;ask&quot;);
  my $resource = $Roster-&gt;resource('bob@jabber.org');
  my $resource = $Roster-&gt;resource(Net::XMPP::JID);
  my %hash = $Roster-&gt;resourceQuery('bob@jabber.org',&quot;Home&quot;);
  my %hash = $Roster-&gt;resourceQuery(Net::XMPP::JID,&quot;Club&quot;);
  my $show   = $Roster-&gt;resourceQuery('bob@jabber.org',&quot;Home&quot;,&quot;show&quot;);
  my $status = $Roster-&gt;resourceQuery(Net::XMPP::JID,&quot;Work&quot;,&quot;status&quot;);
  my @resource = $Roster-&gt;resources('bob@jabber.org');
  my @resource = $Roster-&gt;resources(Net::XMPP::JID);
  $Roster-&gt;resourceStore('bob@jabber.org',&quot;Home&quot;,&quot;gpgkey&quot;,key);
  $Roster-&gt;resourceStore(Net::XMPP::JID,&quot;logged on&quot;,&quot;2004/04/07 ...&quot;);
  $Roster-&gt;store('bob@jabber.org',&quot;avatar&quot;,avatar);
  $Roster-&gt;store(Net::XMPP::JID,&quot;display_name&quot;,&quot;Bob&quot;);
</pre> <h3>Advanced Functions</h3>
<p>These functions are only needed if you want to manually control the Roster.</p>

<pre>  $Roster-&gt;add('bob@jabber.org',
               name=&gt;&quot;Bob&quot;,
               groups=&gt;[&quot;Friends&quot;]
              );
  $Roster-&gt;add(Net::XMPP::JID);
  $Roster-&gt;addResource('bob@jabber.org',
                       &quot;Home&quot;,
                       show=&gt;&quot;dnd&quot;,
                       status=&gt;&quot;Working&quot;
                      );
  $Roster-&gt;addResource(Net::XMPP::JID,&quot;Work&quot;);
  $Roster-&gt;remove('bob@jabber.org');
  $Roster-&gt;remove(Net::XMPP::JID);
  $Roster-&gt;removeResource('bob@jabber.org',&quot;Home&quot;);
  $Roster-&gt;removeResource(Net::XMPP::JID,&quot;Work&quot;);
  $Roster-&gt;handler(Net::XMPP::IQ);
  $Roster-&gt;handler(Net::XMPP::Presence);
</pre> <h2>METHODS</h2> <h3>Basic Functions</h3>
<dl> 
<dt>new</dt> 
<dd> <pre>  new(connection=&gt;object)
    </pre> <p>This creates and initializes the Roster object. The connection object is required so that the Roster can interact with the main connection object. It needs to be an object that inherits from Net::XMPP::Connection.</p> </dd> 
<dt>clear</dt> 
<dd> <pre>  clear()
    </pre> <p>removes everything from the database.</p> </dd> 
<dt>exists</dt> 
<dd> <pre>  exists(jid)
    </pre> <p>return 1 if the JID exists in the database, undef otherwise. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>groupExists</dt> 
<dd> <pre>  groupExists(group)
    </pre> <p>return 1 if the group exists in the database, undef otherwise.</p> </dd> 
<dt>groups</dt> 
<dd> <pre>  groups()
    </pre> <p>Returns a list of all of the roster groups.</p> </dd> 
<dt>jids</dt> 
<dd> <pre>  jids([type, [group]])
    </pre> <p>returns a list of all of the matching JIDs. The valid types are:</p>  <pre>                    all     - return all JIDs in the roster. (default)
                    nogroup - return all JIDs not in a roster group.
                    group   - return all of the JIDs in the specified
                              roster group.
    </pre> </dd> 
<dt>online</dt> 
<dd> <pre>  online(jid)
    </pre> <p>return 1 if the JID is online, undef otherwise. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>query</dt> 
<dd> <pre>  query(jid, [key])
    </pre> <p>return a hash representing all of the data in the DB for this JID. The jid can either be a string, or a Net::XMPP::JID object. If you specify a key, then only the value for that key is returned.</p> </dd> 
<dt>resource</dt> 
<dd> <pre>  resource(jid)
    </pre> <p>return the string representing the resource with the highest priority for the JID. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>resourceQuery</dt> 
<dd> <pre>  resourceQuery(jid,     
                resource,
                [key])
    </pre> <p>return a hash representing all of the data the DB for the resource for this JID. The jid can either be a string, or a Net::XMPP::JID object. If you specify a key, then only the value for that key is returned.</p> </dd> 
<dt>resources</dt> 
<dd> <pre>  resources(jid)
    </pre> <p>returns the list of resources for the JID in order of highest priority to lowest priority. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>resourceStore</dt> 
<dd> <pre>  resourceStore(jid,     
                resource,
                key,     
                value)
    </pre> <p>store the specified value in the DB under the specified key for the resource for this JID. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd> 
<dt>store</dt> 
<dd> <pre>  store(jid, key, value)
    </pre> <p>store the specified value in the DB under the specified key for this JID. The jid can either be a string, or a Net::XMPP::JID object.</p> </dd>
</dl> <h3>Advanced Functions</h3>
<p>add(jid, - Manually adds the JID to the Roster with the <br/> ask=&gt;string, specified roster item settings. This does not <br/> groups=&gt;arrayref handle subscribing to other users, only <br/> name=&gt;string, manipulating the Roster object. The jid <br/> subscription=&gt;string) can either be a string or a Net::XMPP::JID.</p>
<p>addResource(jid, - Manually add the resource to the JID in the <br/> resource, Roster with the specified presence settings. <br/> priority=&gt;int, This does not handle subscribing to other <br/> show=&gt;string, users, only manipulating the Roster object. <br/> status=&gt;string) The jid can either be a string or a <br/> Net::XMPP::JID.</p>
<p>remove(jid) - Removes all reference to the JID from the Roster object. <br/> The jid can either be a string or a Net::XMPP::JID.</p>
<p>removeResource(jid, - Removes the resource from the jid in the <br/> resource) Roster object. The jid can either be a string <br/> or a Net::XMPP::JID.</p>
<p>handler(packet) - Take either a Net::XMPP::IQ or Net::XMPP::Presence <br/> packet and parse them according to the rules of the <br/> Roster object. Note, that it will only waste CPU time <br/> if you pass in IQs or Presences that are not roster <br/> related.</p> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
