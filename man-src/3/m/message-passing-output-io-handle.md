---
title: "Message::Passing::Output::IO::Handle(3)"
name: "message-passing-output-io-handle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-io-handle/"
description: "Message::Passing::Output::IO::Handle – output to an IO handle"
---

<p>Message::Passing::Output::IO::Handle – output to an IO handle</p> <h2>SYNOPSIS</h2>
<pre><code>    my $out = Message::Passing::Output::IO::Handle-&gt;new(
        fh =&gt; \*STDOUT,
        append =&gt; "\n",
    );
    # $out will now act like Message::Passing::Output::STDOUT</code></pre><h2>DESCRIPTION</h2>
<p>Output messages to an IO::Handle like handle, i.e. any class which implements a &quot;-&gt;print($stuff)&quot; method.</p> <h2>ATTRIBUTES</h2> <h3>fh</h3>
<p>The file handle object. Required.</p> <h3>append</h3>
<p>String to append to each message. Defaults to &quot;\n&quot;</p> <h2>METHODS</h2> <h3>consume</h3>
<p>Consumes a message by printing it, followed by \n</p> <h2>SEE ALSO</h2>
<p>Message::Passing</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
