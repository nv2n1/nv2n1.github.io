---
title: "Message::Passing::Output::Callback(3)"
name: "message-passing-output-callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-callback/"
description: "Message::Passing::Output::Callback – Output to call back into your code"
---

<p>Message::Passing::Output::Callback – Output to call back into your code</p> <h2>SYNOPSIS</h2>
<pre><code>    Message::Passing::Output::Callback-&gt;new(
        cb =&gt; sub {
            my $message = shift;
        },
    );</code></pre><h2>METHODS</h2> <h3>cb</h3>
<p>The callback to be called when a message is received.</p> <h3>consume ($msg)</h3>
<p>Calls the callback with the message as its first parameter.</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
