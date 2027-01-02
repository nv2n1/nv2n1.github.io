---
title: "Message::Passing::Input::STDIN(3)"
name: "message-passing-input-stdin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-input-stdin/"
description: "Message::Passing::Input::STDIN – STDIN input"
---

<p>Message::Passing::Input::STDIN – STDIN input</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --output STDOUT
    {"foo": "bar"}
    {"foo":"bar"}</code></pre><h2>DESCRIPTION</h2>
<p>An input which gets messages from STDIN.</p>
<p>Messages are expected to be c&lt;\n&gt; separated, and if EOF is encountered then this input will call &quot;exit&quot; to terminate the program.</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
