---
title: "Message::Passing::Filter::ToLogstash(3)"
name: "message-passing-filter-tologstash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-tologstash/"
description: "Method::Passing::Filter::ToLogstash"
---

<p>Method::Passing::Filter::ToLogstash</p> <h2>DESCRIPTION</h2>
<p>This filter changes the message format to comply with LogStash. Duplicate tags will be removed.</p> <h2>ATTRIBUTES</h2> <h3>default_tags</h3>
<p>This is the list of tags which get added to the messages' @tags field in case none have been included already.</p> <h3>add_tags</h3>
<p>This is the list of tags which get added to the messages' @tags field in all cases.</p> <h2>METHODS</h2> <h3>filter</h3>
<p>Filter the message.</p>
