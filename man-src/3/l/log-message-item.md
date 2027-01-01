---
title: "Log::Message::Item(3)"
name: "log-message-item"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-message-item/"
description: "Log::Message::Item – Message objects for Log::Message"
---

<p>Log::Message::Item – Message objects for Log::Message</p> <h2>SYNOPSIS</h2>
<pre><code>    # Implicitly used by Log::Message to create Log::Message::Item objects
    print "this is the message's id: ",     $item-&gt;id;
    print "this is the message stored: ",   $item-&gt;message;
    print "this is when it happened: ",     $item-&gt;when;
    print "the message was tagged: ",       $item-&gt;tag;
    print "this was the severity level: ",  $item-&gt;level;
    $item-&gt;remove;  # delete the item from the stack it was on
    # Besides these methods, you can also call the handlers on
    # the object specifically.
    # See the Log::Message::Handlers manpage for documentation on what
    # handlers are available by default and how to add your own</code></pre><h2>DESCRIPTION</h2>
<p>Log::Message::Item is a class that generates generic Log items. These items are stored on a Log::Message stack, so see the Log::Message manpage about details how to retrieve them.</p>
<p>You should probably not create new items by yourself, but use the storing mechanism provided by Log::Message.</p>
<p>However, the accessors and handlers are of interest if you want to do fine tuning of how your messages are handled.</p>
<p>The accessors and methods are described below, the handlers are documented in the Log::Message::Handlers manpage.</p> <h2>Methods and Accessors</h2> <h3>remove</h3>
<p>Calling remove will remove the object from the stack it was on, so it will not show up any more in subsequent fetches of messages.</p>
<p>You can still call accessors and handlers on it however, to handle it as you will.</p> <h3>id</h3>
<p>Returns the internal ID of the item. This may be useful for comparing since the ID is incremented each time a new item is created. Therefore, an item with ID 4 must have been logged before an item with ID 9.</p> <h3>when</h3>
<p>Returns the timestamp of when the message was logged</p> <h3>message</h3>
<p>The actual message that was stored</p> <h3>level</h3>
<p>The severity type of this message, as well as the name of the handler that was called upon storing it.</p> <h3>tag</h3>
<p>Returns the identification tag that was put on the message.</p> <h3>shortmess</h3>
<p>Returns the equivalent of a &quot;Carp::shortmess&quot; for this item. See the &quot;Carp&quot; manpage for details.</p> <h3>longmess</h3>
<p>Returns the equivalent of a &quot;Carp::longmess&quot; for this item, which is essentially a stack trace. See the &quot;Carp&quot; manpage for details.</p> <h3>parent</h3>
<p>Returns a reference to the Log::Message object that stored this item. This is useful if you want to have access to the full stack in a handler.</p> <h2>SEE ALSO</h2>
<p>Log::Message, Log::Message::Handlers, Log::Message::Config</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>Acknowledgements</h2>
<p>Thanks to Ann Barcomb for her suggestions.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2002 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
