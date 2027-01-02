---
title: "AnyEvent::XMPP::Ext::MUC::Room(3)"
name: "anyevent-xmpp-ext-muc-room"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-muc-room/"
description: "AnyEvent::XMPP::Ext::MUC::Room – Room class"
---

<p>AnyEvent::XMPP::Ext::MUC::Room – Room class</p>  <h2>DESCRIPTION</h2>
<p>This module represents a room handle for a MUC.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
 
<dt><b>get_user ($nick)</b></dt> 
<dd>This method returns the user with the $nick in the room.</dd> 
<dt><b>get_me</b></dt> 
<dd>This method returns the AnyEvent::XMPP::Ext::MUC::User object of yourself in the room. If will return undef if we are not in the room anymore.</dd> 
<dt><b>get_user_jid ($jid)</b></dt> 
<dd>This method looks whether a user with the JID $jid exists in the room. That means whether the node and domain part of the JID match the rooms node and domain part, and the resource part of the JID matches a joined nick.</dd> 
<dt><b>get_users</b></dt> 
<dd>This method returns the list of occupants as AnyEvent::XMPP::Ext::MUC::User objects.</dd> 
<dt><b>make_instant ($cb)</b></dt> 
<dd>If you just created a room you can create an instant room with this method instead of going through room configuration for a reserved room. <p>If you want to create a reserved room instead don't forget to unset the &quot;create_instant&quot; argument of the &quot;join_room&quot; method of AnyEvent::XMPP::Ext::MUC!</p> <p>See also the &quot;request_configuration&quot; method below for the reserved room config.</p> <p>$cb is the callback that will be called when the instant room creation is finished. If successful the first argument will be this room object ($self), if unsuccessful the first argument will be undef and the second will be a AnyEvent::XMPP::Error::IQ object.</p> </dd> 
<dt><b>request_configuration ($cb)</b></dt> 
<dd>This method requests the room configuration. When the configuration form or an error arrives $cb will be called. The first argument to the callback will be a AnyEvent::XMPP::Ext::DataForm with the room configuration form or undef in case of an error. The second argument will be a AnyEvent::XMPP::Error::MUC error object if an error occurred or undef if no error occurred. <p>If you made an answer form you can send it via the &quot;send_configuration&quot; method below.</p> <p>Here is an example:</p>  <pre>   $room-&gt;request_configuration (sub {
      my ($form, $err) = @_;
      $form or return;
      my $af = AnyEvent::XMPP::Ext::DataForm-&gt;new;
      $af-&gt;make_answer_form ($form);
      $af-&gt;set_field_value ('muc#roomconfig_maxusers', 20);
      $af-&gt;clear_empty_fields;
      $roomhdl-&gt;send_configuration ($af, sub {
         # ...
      });
   });
    </pre> </dd> 
<dt>&quot;send_configuration ($answer_form, $cb)&quot;</dt> 
<dd>This method sends the answer form to a configuration request to the room. $answer_form should be a AnyEvent::XMPP::Ext::DataForm object containig the answer form with the changed configuration. <p>The first argument of $cb will be a true value if the configuration change was successful. The second argument of $cb will be a &quot;AnyEvent::XMPP::Error::IQ&quot; object if the configuration change was not successful.</p> </dd> 
<dt><b>make_message (%args)</b></dt> 
<dd>This method constructs a AnyEvent::XMPP::Ext::MUC::Message with a connection to this room. <p>%args are further arguments for the constructor of AnyEvent::XMPP::Ext::MUC::Message. The default &quot;to&quot; argument for the message is the room and the &quot;type&quot; will be 'groupchat'.</p> </dd> 
<dt><b>send_part ($msg, </b><b>$cb</b><b>, </b><b>$timeout</b><b>)</b></dt> 
<dd>This lets you part the room, $msg is an optional part message and can be undef if no custom message should be generated. <p>$cb is called when we successfully left the room or after $timeout seconds. The default for $timeout is 60.</p> <p>The first argument to the call of $cb will be undef if we successfully parted, or a true value when the timeout hit. Even if we timeout we consider ourself parted (and a 'leave' event is generated).</p> </dd> 
<dt><b>users</b></dt> 
<dd>Returns a list of AnyEvent::XMPP::Ext::MUC::User objects which are in this room.</dd> 
<dt><b>jid</b></dt> 
<dd>Returns the bare JID of this room.</dd> 
<dt><b>nick_jid</b></dt> 
<dd>Returns the full JID of yourself in the room.</dd> 
<dt><b>is_connected</b></dt> 
<dd>Returns true if this room is still connected (but maybe not joined (yet)).</dd> 
<dt><b>connection</b></dt> 
<dd>If the room is still joined this method will return the connection on which the room is connected.</dd> 
<dt><b>is_joined</b></dt> 
<dd>Returns true if this room is still joined (and connected).</dd> 
<dt><b>change_nick ($newnick)</b></dt> 
<dd>This method lets you change your nickname in this room.</dd> 
<dt><b>change_subject ($newsubject)</b></dt> 
<dd>This methods changes the subject of the room.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
