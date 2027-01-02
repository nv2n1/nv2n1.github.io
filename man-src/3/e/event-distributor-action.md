---
title: "Event::Distributor::Action(3)"
name: "event-distributor-action"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-distributor-action/"
description: "\"Event::Distributor::Action\" – an event that requires one subscriber"
---

<p>&quot;Event::Distributor::Action&quot; – an event that requires one subscriber</p> <h2>DESCRIPTION</h2>
<p>This subclass of Event::Distributor::_Event requires exactly one subscriber at the time that it is invoked. It passes on the caller's arguments to the subscriber, and the subscriber's return value back to the caller.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
