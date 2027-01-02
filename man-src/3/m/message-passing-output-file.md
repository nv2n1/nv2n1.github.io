---
title: "Message::Passing::Output::File(3)"
name: "message-passing-output-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-file/"
description: "Message::Passing::Output::File – File output"
---

<p>Message::Passing::Output::File – File output</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --output File --output_options '{"filename": "/tmp/my.log"}'
    {"foo": "bar"}
    {"foo":"bar"}</code></pre><h2>DESCRIPTION</h2>
<p>Output messages to File</p> <h2>METHODS</h2> <h3>append</h3>
<p>A boolean attribute for if the output file should be re-created, or appended to. Default true.</p> <h3>filename</h3>
<p>An attribute for the file name to write to.</p> <h3>consume</h3>
<p>Consumes a message by JSON encoding it and printing it, followed by \n</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
