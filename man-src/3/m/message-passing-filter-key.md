---
title: "Message::Passing::Filter::Key(3)"
name: "message-passing-filter-key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-key/"
description: "Message::Passing::Filter::Key – Filter a subset of messages out."
---

<p>Message::Passing::Filter::Key – Filter a subset of messages out.</p> <h2>DESCRIPTION</h2>
<p>This filter just removes messages which do not have a key matching a certain value.</p> <h2>ATTRIBUTES</h2> <h3>key</h3>
<p>The name of the key. You may use a &quot; foo.bar &quot; syntax to indicate variables below the top level of the hash (i.e. the example would look in &quot;$msg-&gt;{foo}-&gt;{bar}&quot;.).</p> <h3>match</h3>
<p>The value to match to determine if the message should be passed onto the next stage or filtered out.</p> <h3>match_type</h3>
<p>The type of match to perform, valid values are 'regex' or 'eq', and the latter is the default.</p> <h2>METHODS</h2> <h3>filter</h3>
<p>Does the actual filtering work.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
