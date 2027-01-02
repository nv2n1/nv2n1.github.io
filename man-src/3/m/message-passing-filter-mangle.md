---
title: "Message::Passing::Filter::Mangle(3)"
name: "message-passing-filter-mangle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-mangle/"
description: "Message::Passing::Filter::Mangle – Filter and/or mangle messages the way you want."
---

<p>Message::Passing::Filter::Mangle – Filter and/or mangle messages the way you want.</p> <h2>DESCRIPTION</h2>
<p>This filter takes a sub which is called with the same arguments as &quot;filter&quot; in Message::Passing::Role::Filter minus $self.</p>
<p>It's intended for use with Message::Passing::DSL when you don't want to write a named filter.</p> <h2>ATTRIBUTES</h2> <h3>filter_function</h3> <h2>METHODS</h2> <h3>filter</h3>
<p>Calls filter_function passing on all received arguments but $self.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
