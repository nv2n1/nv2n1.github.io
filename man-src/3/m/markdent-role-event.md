---
title: "Markdent::Role::Event(3)"
name: "markdent-role-event"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-event/"
description: "Markdent::Role::Event – Implements behavior shared by all events"
---

<p>Markdent::Role::Event – Implements behavior shared by all events</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role provides shared behavior for all event classes. It is actually somewhat of a hack, as it is a parameterized role that generates methods for each class that consumes it.</p> <h2>METHODS</h2>
<p>This role provides the following methods:</p> <h3>$event-&gt;is_start</h3> <h3>$event-&gt;is_end</h3> <h3>$event-&gt;is_inline</h3>
<p>These all returns booleans indicating whether the event is of the specified type.</p> <h3>$event-&gt;event_name</h3>
<p>This returns a name like &quot;start_blockquote&quot;, &quot;end_strong&quot;, or &quot;text&quot;.</p> <h3>$event-&gt;kv_pairs_for_attributes</h3>
<p>This returns a hash representing the data stored in the object's attributes. If an attribute is not required and has not been set, it will not be present in the hash.</p> <h3>$event-&gt;debug_dump</h3>
<p>Returns a string representation of the event suitable for debugging output.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
