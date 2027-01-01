---
title: "Log::Message::Handlers(3)"
name: "log-message-handlers"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-message-handlers/"
description: "Log::Message::Handlers – Message handlers for Log::Message"
---

<p>Log::Message::Handlers – Message handlers for Log::Message</p> <h2>SYNOPSIS</h2>
<pre><code>    # Implicitly used by Log::Message to serve as handlers for
    # Log::Message::Item objects
    # Create your own file with a package called
    # Log::Message::Handlers to add to the existing ones, or to even
    # overwrite them
    $item-&gt;carp;
    $item-&gt;trace;</code></pre><h2>DESCRIPTION</h2>
<p>Log::Message::Handlers provides handlers for Log::Message::Item objects. The handler corresponding to the level (see Log::Message::Item manpage for an explanation about levels) will be called automatically upon storing the error.</p>
<p>Handlers may also explicitly be called on an Log::Message::Item object if one so desires (see the Log::Message manpage on how to retrieve the Item objects).</p> <h2>Default Handlers</h2> <h3>log</h3>
<p>Will simply log the error on the stack, and do nothing special</p> <h3>carp</h3>
<p>Will carp (see the Carp manpage) with the error, and add the timestamp of when it occurred.</p> <h3>croak</h3>
<p>Will croak (see the Carp manpage) with the error, and add the timestamp of when it occurred.</p> <h3>cluck</h3>
<p>Will cluck (see the Carp manpage) with the error, and add the timestamp of when it occurred.</p> <h3>confess</h3>
<p>Will confess (see the Carp manpage) with the error, and add the timestamp of when it occurred</p> <h3>die</h3>
<p>Will simply die with the error message of the item</p> <h3>warn</h3>
<p>Will simply warn with the error message of the item</p> <h3>trace</h3>
<p>Will provide a traceback of this error item back to the first one that occurred, clucking with every item as it comes across it.</p> <h2>Custom Handlers</h2>
<p>If you wish to provide your own handlers, you can simply do the following:</p>
<ul> <li>Create a file that holds a package by the name of &quot;Log::Message::Handlers&quot;</li> <li>Create subroutines with the same name as the levels you wish to handle in the Log::Message module (see the Log::Message manpage for explanation on levels)</li> <li>Require that file in your program, or add it in your configuration (see the Log::Message::Config manpage for explanation on how to use a config file)</li>
</ul>
<p>And that is it, the handler will now be available to handle messages for you.</p>
<p>The arguments a handler may receive are those specified by the &quot;extra&quot; key, when storing the message. See the Log::Message manpage for details on the arguments.</p> <h2>SEE ALSO</h2>
<p>Log::Message, Log::Message::Item, Log::Message::Config</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>Acknowledgements</h2>
<p>Thanks to Ann Barcomb for her suggestions.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2002 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
