---
title: "Net::Jabber::Loudmouth::Message(3)"
name: "net-jabber-loudmouth-message"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth-message/"
description: "Net::Jabber::Loudmouth::Message – Jabber message"
---

<p>Net::Jabber::Loudmouth::Message – Jabber message</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Net::Jabber::Loudmouth::Message
</pre> <h2>METHODS</h2> <h3>message = Net::Jabber::Loudmouth::Message-&gt;<b>new</b> ($to, $type)</h3>
<ul> <li>$to (string)</li> <li>$type (Net::Jabber::Loudmouth::MessageType)</li>
</ul> <h3>message = Net::Jabber::Loudmouth::Message-&gt;<b>new_with_sub_type</b> ($to, $type, $sub_type)</h3>
<ul> <li>$to (string)</li> <li>$type (Net::Jabber::Loudmouth::MessageType)</li> <li>$sub_type (Net::Jabber::Loudmouth::MessageSubType)</li>
</ul> <h3>messagenode = $message-&gt;<b>get_node</b></h3> <h3>messagesubtype = $message-&gt;<b>get_sub_type</b></h3> <h3>messagetype = $message-&gt;<b>get_type</b></h3> <h2>ENUMS AND FLAGS</h2> <h3>enum Net::Jabber::Loudmouth::MessageSubType</h3>
<ul> <li>'not-set' / 'LM_MESSAGE_SUB_TYPE_NOT_SET'</li> <li>'available' / 'LM_MESSAGE_SUB_TYPE_AVAILABLE'</li> <li>'normal' / 'LM_MESSAGE_SUB_TYPE_NORMAL'</li> <li>'chat' / 'LM_MESSAGE_SUB_TYPE_CHAT'</li> <li>'groupchat' / 'LM_MESSAGE_SUB_TYPE_GROUPCHAT'</li> <li>'headline' / 'LM_MESSAGE_SUB_TYPE_HEADLINE'</li> <li>'unavailable' / 'LM_MESSAGE_SUB_TYPE_UNAVAILABLE'</li> <li>'probe' / 'LM_MESSAGE_SUB_TYPE_PROBE'</li> <li>'subscribe' / 'LM_MESSAGE_SUB_TYPE_SUBSCRIBE'</li> <li>'unsubscribe' / 'LM_MESSAGE_SUB_TYPE_UNSUBSCRIBE'</li> <li>'subscribed' / 'LM_MESSAGE_SUB_TYPE_SUBSCRIBED'</li> <li>'unsubscribed' / 'LM_MESSAGE_SUB_TYPE_UNSUBSCRIBED'</li> <li>'get' / 'LM_MESSAGE_SUB_TYPE_GET'</li> <li>'set' / 'LM_MESSAGE_SUB_TYPE_SET'</li> <li>'result' / 'LM_MESSAGE_SUB_TYPE_RESULT'</li> <li>'error' / 'LM_MESSAGE_SUB_TYPE_ERROR'</li>
</ul> <h3>enum Net::Jabber::Loudmouth::MessageType</h3>
<ul> <li>'message' / 'LM_MESSAGE_TYPE_MESSAGE'</li> <li>'presence' / 'LM_MESSAGE_TYPE_PRESENCE'</li> <li>'iq' / 'LM_MESSAGE_TYPE_IQ'</li> <li>'stream' / 'LM_MESSAGE_TYPE_STREAM'</li> <li>'stream-error' / 'LM_MESSAGE_TYPE_STREAM_ERROR'</li> <li>'stream-features' / 'LM_MESSAGE_TYPE_STREAM_FEATURES'</li> <li>'auth' / 'LM_MESSAGE_TYPE_AUTH'</li> <li>'challenge' / 'LM_MESSAGE_TYPE_CHALLENGE'</li> <li>'response' / 'LM_MESSAGE_TYPE_RESPONSE'</li> <li>'success' / 'LM_MESSAGE_TYPE_SUCCESS'</li> <li>'failure' / 'LM_MESSAGE_TYPE_FAILURE'</li> <li>'proceed' / 'LM_MESSAGE_TYPE_PROCEED'</li> <li>'starttls' / 'LM_MESSAGE_TYPE_STARTTLS'</li> <li>'unknown' / 'LM_MESSAGE_TYPE_UNKNOWN'</li>
</ul> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
