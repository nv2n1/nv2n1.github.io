---
title: "Event::Distributor::Signal(3)"
name: "event-distributor-signal"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-distributor-signal/"
description: "\"Event::Distributor::Signal\" – an event that returns no result"
---

<p>&quot;Event::Distributor::Signal&quot; – an event that returns no result</p> <h2>DESCRIPTION</h2>
<p>This subclass of Event::Distributor::_Event invokes each of its subscribers in turn, ensuring each has a chance to be invoked regardless of the result of the others.</p>
<p>Its Future succeeds (with no value) if no subscriber failed. If one subscriber failed, the &quot;Future&quot; fails in the same way. If two or more subscribers fail, the resulting &quot;Future&quot; fails with a message composed by combining all the individual messages, in the &quot;distributor&quot; category, whose failure details are a list of the failed component futures.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
