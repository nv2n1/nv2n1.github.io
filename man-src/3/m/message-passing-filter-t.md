---
title: "Message::Passing::Filter::T(3)"
name: "message-passing-filter-t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-t/"
description: "Message::Passing::Filter::T – Send a message stream to multiple outputs."
---

<p>Message::Passing::Filter::T – Send a message stream to multiple outputs.</p> <h2>DESCRIPTION</h2>
<p>This filter is used to duplicate a message stream to two or more outputs.</p>
<p>All messages are duplicated to all output streams, so you may want to follow this with Message::Passing::Filter::Key to one or more of those streams.</p> <h2>ATTRIBUTES</h2> <h3>output_to</h3>
<p>Just like a normal Message::Passing::Role::Input class, except takes an array of outputs.</p> <h2>METHODS</h2> <h3>consume</h3>
<p>Sends the consumed message to all output_to instances.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
