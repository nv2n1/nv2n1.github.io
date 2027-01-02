---
title: "AnyEvent::XMPP::Ext::MUC(3)"
name: "anyevent-xmpp-ext-muc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-muc/"
description: "AnyEvent::XMPP::Ext::MUC – Implements XEP-0045: Multi-User Chat"
---

<p>AnyEvent::XMPP::Ext::MUC – Implements XEP-0045: Multi-User Chat</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::Connection-&gt;new (...);
   $con-&gt;add_extension (my $disco = AnyEvent::XMPP::Ext::Disco-&gt;new);
   $con-&gt;add_extension (my $muc = AnyEvent::XMPP::Ext::MUC-&gt;new (disco =&gt; $disco));
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module handles multi user chats and provides new events to catch multi user chat messages. It intercepts messages from the connection so they don't interfere with your other callbacks on the connection.</p>
<p>This extension requires the AnyEvent::XMPP::Ext::Disco extension for service discovery.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>This is the constructor for a MUC extension object. It takes no further arguments.</dd> 
<dt><b>is_conference ($con, </b><b>$jid</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>TODO</dd> 
<dt><b>is_room ($con, </b><b>$jid</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method sends a information discovery to the $jid, via the connection $con. $cb is called when the information arrives or with an error after the usual IQ timeout. <p>When the $jid was a room $cb is called with the first argument being a AnyEvent::XMPP::Ext::MUC::RoomInfo object. If the destination wasn't reachable, the room doesn't exist or some other error happened the first argument will be undefined and the second a AnyEvent::XMPP::Error::IQ object.</p> </dd> 
<dt><b>join_room ($con, </b><b>$jid</b><b>, </b><b>$nick</b><b>, </b><b>%args</b><b>)</b></dt> 
<dd>This method joins a room. <p>$con should be the AnyEvent::XMPP::IM::Connection object that is to be used to send the necessary stanzas. $jid should be the bare JID of the room. $nick should be your desired nickname in the room.</p> <p>When you successfully entered the room a &quot;enter&quot; event is emitted. In case you created the room, and it is locked, a &quot;locked&quot; event is emitted. Please look in the &quot;EVENTS&quot; section below for more details about how to handle &quot;locked&quot; rooms. (You won't have to care about locked rooms if you didn't disable the &quot;create_instant&quot; flag in %args).</p> <p>If an error occurred and we couldn't join the room, the first two arguments are undef and the third is a AnyEvent::XMPP::Error::MUC object signalling the error.</p> <p>%args hash can contain one of the following keys:</p> </dd>
</dl> <dl> 
<dt>timeout =&gt; $timeout_in_secs</dt> 
<dd>This is the timeout for joining the room. The default timeout is 60 seconds if the timeout is not specified.</dd> 
<dt>history =&gt; {}</dt> 
<dd>Manage MUC-history from XEP-0045 (7.1.16) Hash can contain of the following keys: &quot;chars&quot;, &quot;stanzas&quot;, &quot;seconds&quot; <p>Example:</p>  <pre>        history =&gt; {chars =&gt; 0} # don't load history
        history =&gt; {stanzas =&gt; 3} # load last 3 history elements
        history =&gt; {seconds =&gt; 300, chars =&gt; 500}
                # load history in last 5 minutes, but max 500 characters
    </pre> <p>TODO: add &quot;since&quot; attributes</p> </dd> 
<dt>create_instant =&gt; $bool</dt> 
<dd>If you set $bool to a true value we try to establish an instant room on joining if it doesn't already exist. <p>XXX XXX XXX XXX XXX XXX XXX XXX XXX XXX XXX XXX</p> <p>The default for this flag is true! So if you want to create an reserved room with custom creation in the beginning you have to pass a false value as $bool.</p> <p><b>PLEASE NOTE:</b> If you set $bool to a <b>false</b> value you have to check the &quot;did_create_room&quot; status flag on your own instance of AnyEvent::XMPP::Ext::MUC::User (provided as the second argument to the callback) to see whether you need to finish room creation! If you don't do this the room <b>may stay LOCKED for ever</b>.</p> <p>See also the &quot;make_instant&quot; and &quot;request_configuration&quot; methods of AnyEvent::XMPP::Ext::MUC.</p> </dd> 
<dt>password =&gt; $password</dt> 
<dd>The password for the room.</dd> 
<dt>nickcollision_cb =&gt; $cb</dt> 
<dd>If the join to the room results in a nickname collision the $cb will be called with the nickname that collided and the return value will be used as alternate nickname and the join is retried. <p>This function is called <i>everytime</i> the nickname collides on join, so you should take care of possible endless retries.</p> </dd>
</dl> 
<dl> 
<dt><b>get_room ($con, </b><b>$jid</b><b>)</b></dt> 
<dd>This returns the AnyEvent::XMPP::Ext::MUC::Room object for the bare part of the $jid if we are joining or have joined such a room. <p>If we are not joined undef is returned.</p> </dd> 
<dt><b>get_rooms ($con)</b></dt> 
<dd>Returns a list of AnyEvent::XMPP::Ext::MUC::Room objects for the connection $con.</dd>
</dl> <h2>EVENTS</h2>
<p>These are the events that are issued by this MUC extension:</p>
<p>$room is the AnyEvent::XMPP::Ext::MUC::Room object which the event belongs to.</p>
<dl> 
<dt>message =&gt; $room, $msg, $is_echo</dt> 
<dd>This event is emitted when a message was received from the room. $msg is a AnyEvent::XMPP::Ext::MUC::Message object and $is_echo is true if the message is an echo. <p><b>NOTE:</b> Please note that some conferences send messages already before you have finished joining a room. That means that you might already get a &quot;message&quot; event for a room that you haven't got an &quot;enter&quot; for event yet. That means that methods like &quot;get_me&quot; might return undef.</p> </dd> 
<dt>subject_change =&gt; $room, $msg, $is_echo</dt> 
<dd>This event is emitted when a user changes the room subject. $msg is a AnyEvent::XMPP::Ext::MUC::Message object and $is_echo is true if the message is an echo. <p>The room subject is the subject of that $msg.</p> </dd> 
<dt>subject_change_error =&gt; $room, $error</dt> 
<dd>If you weren't allowed to change the subject or some other error occurred you will receive this event. $error is a AnyEvent::XMPP::Error::MUC object.</dd> 
<dt>error =&gt; $room, $error</dt> 
<dd>This event is emitted when any error occurred. $error is a AnyEvent::XMPP::Error::MUC object.</dd> 
<dt>join_error =&gt; $room, $error</dt> 
<dd>This event is emitted when a error occurred when joining a room. $error is a AnyEvent::XMPP::Error::MUC object.</dd> 
<dt>locked =&gt; $room</dt> 
<dd>This event is emitted when you disabled the 'create_instant' flag when calling &quot;join_room&quot;. It means that you just created a new room, which is locked. You need to configure it before it is unlocked and others can enter. <p>Please consult the methods &quot;make_instant&quot;, &quot;request_configuration&quot; and &quot;send_configuration&quot; of AnyEvent::XMPP::Ext::MUC::Room for more information about how to configure a room.</p> <p><b>NOTE:</b> You won't get another event when you finished configuring the room, so you maybe want to call this on the &quot;AnyEvent::XMPP::Ext::MUC&quot; object when you finished configuring the room successfully:</p>  <pre>   $muc-&gt;event (enter =&gt; $room, $room-&gt;get_me);
    </pre> <p>That could be helpful if you want to place some generic stuff in your &quot;enter&quot; event handlers.</p> <p><b>NOTE2:</b> If you didn't disable the &quot;create_instant&quot; flag of &quot;join_room&quot; you won't have to care about a &quot;locked&quot; event, as everything will be internally handled for you and you will get an &quot;enter&quot; event if the room is finally setted up.</p> </dd> 
<dt>enter =&gt; $room, $user</dt> 
<dd>This event is emitted when we successfully joined the room. $user is a AnyEvent::XMPP::Ext::MUC::User object which is the user handle for ourself.</dd> 
<dt>join =&gt; $room, $user</dt> 
<dd>This event is emitted when a new user joins the room. $user is the AnyEvent::XMPP::Ext::MUC::User object of that user.</dd> 
<dt>nick_change =&gt; $room, $user, $oldnick, $newnick</dt> 
<dd>This event is emitted when a user changed his nickname. $user is the AnyEvent::XMPP::Ext::MUC::User object of that user. $oldnick is the old nickname and $newnick is the new nickname.</dd> 
<dt>presence =&gt; $room, $user</dt> 
<dd>This event is emitted when a user changes it's presence status (eg. affiliation or role, or away status). $user is the AnyEvent::XMPP::Ext::MUC::User object of that user.</dd> 
<dt>part =&gt; $room, $user</dt> 
<dd>This event is emitted when a user leaves the channel. $user is the AnyEvent::XMPP::Ext::MUC::User of that user, but please note that you shouldn't send any messages to this user anymore.</dd> 
<dt>leave =&gt; $room, $user</dt> 
<dd>This event is emitted when we leave the room. $user is your AnyEvent::XMPP::Ext::MUC::User handle.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
