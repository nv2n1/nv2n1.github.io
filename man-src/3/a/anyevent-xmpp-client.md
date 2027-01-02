---
title: "AnyEvent::XMPP::Client(3)"
name: "anyevent-xmpp-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-client/"
description: "AnyEvent::XMPP::Client – XMPP Client abstraction"
---

<p>AnyEvent::XMPP::Client – XMPP Client abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Client;
   use AnyEvent;
   my $j = AnyEvent-&gt;condvar;
   my $cl = AnyEvent::XMPP::Client-&gt;new;
   $cl-&gt;start;
   $j-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to implement a straight forward and easy to use API to communicate with XMPP entities. AnyEvent::XMPP::Client handles connections and timeouts and all such stuff for you.</p>
<p>For more flexibility please have a look at AnyEvent::XMPP::Connection and AnyEvent::XMPP::IM::Connection, they allow you to control what and how something is being sent more precisely.</p> <h2>METHODS</h2> <h3>new (%args)</h3>
<p>Following arguments can be passed in %args:</p>
<dl> 
<dt>debug =&gt; 1</dt> 
<dd>This will install callbacks which produce debugging output. This will require XML::Twig to be installed (as it is used for pretty printing the &quot;XML&quot; output).</dd>
</dl> <h3>add_account ($jid, $password, $host, $port, $connection_args)</h3>
<p>This method adds a jabber account for connection with the JID $jid and the password $password.</p>
<p>$host and $port can be undef and their default will be the domain of the $jid and the default for the &quot;port&quot; parameter to the constructor of AnyEvent::XMPP::Connection (look there for details about DNS-SRV lookups).</p>
<p>$connection_args must either be undef or a hash reference to additional arguments for the constructor of the AnyEvent::XMPP::IM::Connection that will be used to connect the account.</p>
<p>Returns 1 on success and undef when the account already exists.</p> <h3>start ()</h3>
<p>This method initiates the connections to the XMPP servers.</p> <h3>update_connections ()</h3>
<p>This method tries to connect all unconnected accounts.</p> <h3>disconnect ($msg)</h3>
<p>Disconnect all accounts.</p> <h3>remove_accounts ($reason)</h3>
<p>Removes all accounts and disconnects. $reason should be some descriptive reason why this account was removed (just for logging purposes).</p> <h3>remove_account ($acc, $reason)</h3>
<p>Removes and disconnects account $acc (which is a AnyEvent::XMPP::IM::Account object). The reason for the removal can be given via $reason.</p> <h3>set_accounts (%$accounts)</h3>
<p>Sets the set of (to be connected) accounts. $accounts must be a hash reference which contains the JIDs of the accounts as keys and the values for $password, $domain, $port and $connection_args as described in &quot;add_account&quot; above.</p>
<p>If the account is not yet connected it will be connected on the next call to &quot;update_connections&quot; and if an account is connected that is not in $accounts it will be disconnected.</p> <h3>send_message ($msg, $dest_jid, $src, $type)</h3>
<p>Sends a message to the destination $dest_jid. $msg can either be a string or a AnyEvent::XMPP::IM::Message object. If $msg is such an object $dest_jid is optional, but will, when passed, override the destination of the message.</p>
<p>NOTE: $dest_jid is transformed into a bare JID and the routing is done by the conversation tracking mechanism which keeps track of which resource should get the message.</p>
<p>$src is optional. It specifies which account to use to send the message. If it is not passed AnyEvent::XMPP::Client will try to find an account itself. First it will look through all rosters to find $dest_jid and if none found it will pick any of the accounts that are connected.</p>
<p>$src can either be a JID or a AnyEvent::XMPP::IM::Account object as returned by &quot;add_account&quot; and &quot;get_account&quot;.</p>
<p>$type is optional but overrides the type of the message object in $msg if $msg is such an object.</p>
<p>$type should be 'chat' for normal chatter. If no $type is specified the type of the message defaults to the value documented in AnyEvent::XMPP::IM::Message (should be 'normal').</p> <h3>get_account ($jid)</h3>
<p>Returns the AnyEvent::XMPP::IM::Account account object for the JID $jid if there is any such account added. (returns undef otherwise).</p> <h3>get_accounts ()</h3>
<p>Returns a list of AnyEvent::XMPP::IM::Accounts.</p> <h3>get_connected_accounts ()</h3>
<p>Returns a list of connected AnyEvent::XMPP::IM::Accounts.</p>
<p>Same as:</p>

<pre>  grep { $_-&gt;is_connected } $client-&gt;get_accounts ();
</pre> <h3>find_account_for_dest_jid ($jid)</h3>
<p>This method tries to find any account that has the contact $jid on his roster. If no account with $jid on his roster was found it takes the first one that is connected. (Return value is a AnyEvent::XMPP::IM::Account object).</p>
<p>If no account is connected it returns undef.</p> <h3>get_contacts_for_jid ($jid)</h3>
<p>This method returns all contacts that we are connected to. That means: It joins the contact lists of all account's rosters that we are connected to.</p> <h3>get_priority_presence_for_jid ($jid)</h3>
<p>This method returns the presence for the contact $jid with the highest priority.</p>
<p>If the contact $jid is on multiple account's rosters it's undefined which roster the presence belongs to.</p> <h3>set_presence ($show, $status, $priority)</h3>
<p>This sets the presence of all accounts. For a meaning of $show, $status and $priority see the description of the %attrs hash in &quot;send_presence&quot; method of AnyEvent::XMPP::Writer.</p> <h2>EVENTS</h2>
<p>In the following event descriptions the argument $account is always a AnyEvent::XMPP::IM::Account object.</p>
<p>All events from AnyEvent::XMPP::IM::Connection are forwarded to the client, only that the first argument for every event is a $account object.</p>
<p>Aside fom those, these events can be registered on with &quot;reg_cb&quot;:</p>
<dl> 
<dt>connected =&gt; $account</dt> 
<dd>This event is sent when the $account was successfully connected.</dd> 
<dt>connect_error =&gt; $account, $reason</dt> 
<dd>This event is emitted when an error occured in the connection process for the account $account.</dd> 
<dt>error =&gt; $account, $error</dt> 
<dd>This event is emitted when any error occured while communicating over the connection to the $account - after a connection was established. <p>$error is an error object which is derived from AnyEvent::XMPP::Error. It will reveal human readable information about the error by calling the &quot;string ()&quot; method (which returns a descriptive error string about the nature of the error).</p> </dd> 
<dt>added_account =&gt; $account</dt> 
<dd>Called whenever an account is added.</dd> 
<dt>removed_account =&gt; $account</dt> 
<dd>Called whenever an account is removed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
