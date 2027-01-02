---
title: "Message::Passing::Input::FileTail(3)"
name: "message-passing-input-filetail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-input-filetail/"
description: "Message::Passing::Input::FileTail – File tailing input"
---

<p>Message::Passing::Input::FileTail – File tailing input</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input FileTail --input_options '{"filename": "/var/log/foo.log"} --output STDOUT
    {"filename":"/var/log/foo.log","message":"example line","hostname":"www.example.com","epochtime":"1346705476","type":"log_line"}</code></pre> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>The filename of the file to tail.</p> <h3>raw</h3>
<p>If the file data should be output raw (as just a line). Normally lines are output as a hash of data including the fields showing in the SYNOPSIS.</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
