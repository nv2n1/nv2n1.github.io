---
title: "Event::Distributor::Query(3)"
name: "event-distributor-query"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-distributor-query/"
description: "\"Event::Distributor::Query\" – an event that collects a result"
---

<p>&quot;Event::Distributor::Query&quot; – an event that collects a result</p> <h2>DESCRIPTION</h2>
<p>This subclass of Event::Distributor::_Event invokes each of its subscribers in turn, yielding either the (first) successful and non-empty result, or a failure if they all fail. Yields a (successful) empty result if there are no subscribers.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
