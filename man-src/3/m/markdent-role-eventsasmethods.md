---
title: "Markdent::Role::EventsAsMethods(3)"
name: "markdent-role-eventsasmethods"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-eventsasmethods/"
description: "Markdent::Role::EventsAsMethods – Turns events into method calls"
---

<p>Markdent::Role::EventsAsMethods – Turns events into method calls</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role takes an object which does Markdent::Role::Event role and turns it into a method call.</p> <h2>METHODS</h2>
<p>This role provides the following methods:</p> <h3>$object-&gt;handle_event($event)</h3>
<p>Given an object which does Markdent::Role::Event role, this method makes a method call on $object based on the event's name.</p>
<p>The method name is the same as the value of &quot;$event-&gt;event_name&quot;. The hash reference returned by &quot;$event-&gt;attributes&quot; is turned into a set of named parameters for the method. However, any keys starting with &quot;!&quot; in the attributes will not be passed to the method.</p>
<p>So, for example, a Markdent::Event::StartLink event turns into a method call like this:</p>

<pre>  $handler-&gt;start_link(
      uri            =&gt; $event-&gt;uri,
      title          =&gt; $title,                     # optional
      id             =&gt; $id,                        # optional
      is_implicit_id =&gt; $event-&gt;is_implicit_id,
  );
</pre> <h2>ROLES</h2>
<p>This role does the Markdent::Role::Handler role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
