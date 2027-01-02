---
title: "Net::Jabber::Loudmouth::Connection(3)"
name: "net-jabber-loudmouth-connection"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth-connection/"
description: "Net::Jabber::Loudmouth::Connection – Jabber connection"
---

<p>Net::Jabber::Loudmouth::Connection – Jabber connection</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Net::Jabber::Loudmouth::Connection
</pre> <h2>METHODS</h2> <h3>connection = Net::Jabber::Loudmouth::Connection-&gt;<b>new</b> ($server)</h3>
<dl> 
<dt>•</dt> 
<dd>$server (string)</dd>
</dl> <h3>connection = Net::Jabber::Loudmouth::Connection-&gt;<b>new_with_context</b> ($server, $context)</h3>
<ul> <li>$server (string)</li> <li>$context (Glib::MainContext thingamabob)</li>
</ul> <h3>boolean = $connection-&gt;<b>authenticate</b> ($username, $password, $resource, $auth_cb, $user_data=undef)</h3>
<ul> <li>$username (string)</li> <li>$password (string)</li> <li>$resource (string)</li> <li>$auth_cb (scalar)</li> <li>$user_data (scalar)</li>
</ul> <h3>boolean = $connection-&gt;<b>authenticate_and_block</b> ($username, $password, $resource)</h3>
<ul> <li>$username (string)</li> <li>$password (string)</li> <li>$resource (string)</li>
</ul> <h3>$connection-&gt;<b>cancel_open</b></h3> <h3>boolean = $connection-&gt;<b>close</b></h3> <h3>$connection-&gt;<b>set_disconnect_function</b> ($disconnect_cb, $user_data=undef)</h3>
<ul> <li>$disconnect_cb (scalar)</li> <li>$user_data (scalar)</li>
</ul> <h3>boolean = $connection-&gt;<b>is_authenticated</b></h3> <h3>boolean = $connection-&gt;<b>is_open</b></h3> <h3>string = $connection-&gt;<b>get_jid</b></h3> <h3>$connection-&gt;<b>set_jid</b> ($jid)</h3>
<dl> 
<dt>•</dt> 
<dd>$jid (string)</dd>
</dl> <h3>$connection-&gt;<b>set_keep_alive_rate</b> ($rate)</h3>
<dl> 
<dt>•</dt> 
<dd>$rate (integer)</dd>
</dl> <h3>boolean = $connection-&gt;<b>open</b> ($result_cb, $user_data=undef)</h3>
<ul> <li>$result_cb (scalar)</li> <li>$user_data (scalar)</li>
</ul> <h3>boolean = $connection-&gt;<b>open_and_block</b></h3> <h3>integer = $connection-&gt;<b>get_port</b></h3> <h3>$connection-&gt;<b>set_port</b> ($port)</h3>
<dl> 
<dt>•</dt> 
<dd>$port (integer)</dd>
</dl> <h3>proxy = $connection-&gt;<b>get_proxy</b></h3> <h3>$connection-&gt;<b>set_proxy</b> ($proxy)</h3>
<dl> 
<dt>•</dt> 
<dd>$proxy (Net::Jabber::Loudmouth::Proxy or undef)</dd>
</dl> <h3>messagehandler = $connection-&gt;<b>register_message_handler</b> ($type, $priority, $handler_cb, $user_data=undef)</h3>
<ul> <li>$type (Net::Jabber::Loudmouth::MessageType)</li> <li>$priority (Net::Jabber::Loudmouth::HandlerPriority)</li> <li>$handler_cb (scalar)</li> <li>$user_data (scalar)</li>
</ul> <h3>boolean = $connection-&gt;<b>send</b> ($message)</h3>
<dl> 
<dt>•</dt> 
<dd>$message (Net::Jabber::Loudmouth::Message)</dd>
</dl> <h3>boolean = $connection-&gt;<b>send_raw</b> ($str)</h3>
<dl> 
<dt>•</dt> 
<dd>$str (string)</dd>
</dl> <h3>boolean = $connection-&gt;<b>send_with_reply</b> ($message, $handler)</h3>
<ul> <li>$message (Net::Jabber::Loudmouth::Message)</li> <li>$handler (Net::Jabber::Loudmouth::MessageHandler)</li>
</ul> <h3>message = $connection-&gt;<b>send_with_reply_and_block</b> ($message)</h3>
<dl> 
<dt>•</dt> 
<dd>$message (Net::Jabber::Loudmouth::Message)</dd>
</dl> <h3>string = $connection-&gt;<b>get_server</b></h3> <h3>$connection-&gt;<b>set_server</b> ($server)</h3>
<dl> 
<dt>•</dt> 
<dd>$server (string)</dd>
</dl> <h3>ssl = $connection-&gt;<b>get_ssl</b></h3> <h3>$connection-&gt;<b>set_ssl</b> ($ssl)</h3>
<dl> 
<dt>•</dt> 
<dd>$ssl (Net::Jabber::Loudmouth::SSL or undef)</dd>
</dl> <h3>connectionstate = $connection-&gt;<b>get_state</b></h3> <h3>$connection-&gt;<b>unregister_message_handler</b> ($type, $handler)</h3>
<ul> <li>$type (Net::Jabber::Loudmouth::MessageType)</li> <li>$handler (Net::Jabber::Loudmouth::MessageHandler)</li>
</ul> <h2>ENUMS AND FLAGS</h2> <h3>enum Net::Jabber::Loudmouth::ConnectionState</h3>
<ul> <li>'closed' / 'LM_CONNECTION_STATE_CLOSED'</li> <li>'opening' / 'LM_CONNECTION_STATE_OPENING'</li> <li>'open' / 'LM_CONNECTION_STATE_OPEN'</li> <li>'authenticating' / 'LM_CONNECTION_STATE_AUTHENTICATING'</li> <li>'authenticated' / 'LM_CONNECTION_STATE_AUTHENTICATED'</li>
</ul> <h3>enum Net::Jabber::Loudmouth::HandlerPriority</h3>
<ul> <li>'last' / 'LM_HANDLER_PRIORITY_LAST'</li> <li>'normal' / 'LM_HANDLER_PRIORITY_NORMAL'</li> <li>'first' / 'LM_HANDLER_PRIORITY_FIRST'</li>
</ul> <h3>enum Net::Jabber::Loudmouth::MessageType</h3>
<ul> <li>'message' / 'LM_MESSAGE_TYPE_MESSAGE'</li> <li>'presence' / 'LM_MESSAGE_TYPE_PRESENCE'</li> <li>'iq' / 'LM_MESSAGE_TYPE_IQ'</li> <li>'stream' / 'LM_MESSAGE_TYPE_STREAM'</li> <li>'stream-error' / 'LM_MESSAGE_TYPE_STREAM_ERROR'</li> <li>'stream-features' / 'LM_MESSAGE_TYPE_STREAM_FEATURES'</li> <li>'auth' / 'LM_MESSAGE_TYPE_AUTH'</li> <li>'challenge' / 'LM_MESSAGE_TYPE_CHALLENGE'</li> <li>'response' / 'LM_MESSAGE_TYPE_RESPONSE'</li> <li>'success' / 'LM_MESSAGE_TYPE_SUCCESS'</li> <li>'failure' / 'LM_MESSAGE_TYPE_FAILURE'</li> <li>'proceed' / 'LM_MESSAGE_TYPE_PROCEED'</li> <li>'starttls' / 'LM_MESSAGE_TYPE_STARTTLS'</li> <li>'unknown' / 'LM_MESSAGE_TYPE_UNKNOWN'</li>
</ul> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
