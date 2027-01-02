---
title: "POE::Component::DBIAgent::Queue(3)"
name: "poe-component-dbiagent-queue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-dbiagent-queue/"
description: "POE::Component::DBIAgent::Queue – Helper class for managing a round-robin queue of Po:Co:DBIAgent:Helper's."
---

<p>POE::Component::DBIAgent::Queue -- Helper class for managing a round-robin queue of Po:Co:DBIAgent:Helper's.</p>  <h2>DESCRIPTION</h2> <h3>Methods</h3>
<p>This are the methods we recognize:</p>
<dl> 
<dt>init</dt> 
<dd>init the queue (currently noop)</dd> 
<dt>add</dt> 
<dd>append argument to the queue</dd> 
<dt>clear</dt> 
<dd>Clear the queue</dd> 
<dt>find_by_pid</dt> 
<dd>Find the index of helper with specified pid</dd> 
<dt>find_by_wheelid</dt> 
<dd>Find the index of helper with specified wheel id</dd> 
<dt>remove_by_pid</dt> 
<dd>Remove helper with specified pid</dd> 
<dt>remove_by_wheelid</dt> 
<dd>Remove helper with specified wheel id</dd> 
<dt>next</dt> 
<dd>Get next helper off the head of the queue (and put it back on the end (round robin))</dd> 
<dt>make_next</dt> 
<dd>Force the helper with the specified wheel id to the head of the queue.</dd> 
<dt>exit_all</dt> 
<dd>Tell all our helpers to exit gracefully.</dd> 
<dt>kill_all</dt> 
<dd>Send the specified signal (default SIGTERM) to all helper processes</dd>
</dl> <h2>AUTHOR</h2>
<p>This module has been fine-tuned and packaged by Rob Bloodgood &lt;robb@empire2.com&gt;. However, most of the code came <i>directly</i> from Fletch &lt;fletch@phydeaux.org&gt; and adapted for the release of POE::Component::DBIAgent. Thank you, Fletch!</p>
<p>However, I own all of the bugs.</p>
<p>This module is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
