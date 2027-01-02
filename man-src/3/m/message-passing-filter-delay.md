---
title: "Message::Passing::Filter::Delay(3)"
name: "message-passing-filter-delay"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-delay/"
description: "Message::Passing::Filter::Delay – Delay messages for some time."
---

<p>Message::Passing::Filter::Delay – Delay messages for some time.</p> <h2>DESCRIPTION</h2>
<p>This filter passes all incoming messages through with no changes, however not immediately - they are delayed .</p>
<p>You would normally never want to use this, but it can be useful for testing occasionally, or avoiding race conditions.</p> <h2>ATTRIBUTES</h2> <h3>delay_for</h3>
<p>Floating point number, indicating how many seconds to delay messages for.</p> <h2>METHODS</h2> <h3>consume ($msg)</h3>
<p>Sets up a timed callback in the event loop, which passes the message to the output (and deletes itself) once the timeout has expired</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
