---
title: "CiderWebmail::Controller::Message(3)"
name: "ciderwebmail-controller-message"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-controller-message/"
description: "CiderWebmail::Controller::Message – Catalyst Controller"
---

<p>CiderWebmail::Controller::Message – Catalyst Controller</p> <h2>DESCRIPTION</h2>
<p>Catalyst Controller.</p> <h2>METHODS</h2> <h3>setup</h3>
<p>Gets the selected message from the URI path and sets up the stash.</p> <h3>view</h3> <h3>download attachment</h3> <h3>render part</h3> <h3>download header</h3> <h3>view_source</h3> <h3>toggle_important</h3>
<p>toggle the important/flagged IMAP flag, send the new flag icon to the client.</p> <h3>delete</h3>
<p>Move a message to the trash (if available) or delete a message from the trash.</p> <h3>move</h3>
<p>Move a message to a different folder</p> <h3>compose</h3>
<p>Compose a new message for sending</p> <h3>reply</h3>
<p>Reply to a message suggesting receiver, subject and message text</p> <h3>forward</h3>
<p>Forward a mail as attachment</p> <h3>send</h3>
<p>Send a mail</p> <h2>AUTHOR</h2>
<p>,,,</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
