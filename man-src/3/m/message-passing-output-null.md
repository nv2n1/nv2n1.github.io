---
title: "Message::Passing::Output::Null(3)"
name: "message-passing-output-null"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-null/"
description: "Message::Passing::Output::Null – /dev/null for messages"
---

<p>Message::Passing::Output::Null – /dev/null for messages</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --output Null
    {"foo": "bar"}
    # Note noting is printed...</code></pre><h2>DESCRIPTION</h2>
<p>Throws away all messages passed to it.</p> <h2>METHODS</h2> <h3>consume</h3>
<p>Takes a message and discards it silently.</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
