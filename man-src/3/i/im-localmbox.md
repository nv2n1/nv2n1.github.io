---
title: "IM::LocalMbox(3)"
name: "im-localmbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-localmbox/"
description: "IM::LocalMbox – local mailbox managing"
---

<p>IM::LocalMbox – local mailbox managing</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::LocalMbox;
 $num_msgs = &amp;local_get_msg(source_mailbox, destination_folder, access_mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::LocalMbox</i> module handles local mailbox. MH folder, MMDF file, mbox, and Maildir are supported.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> $mbox = 'local:/var/mail/motonori';
 $folder = '+inbox'
 $num_msgs = &amp;local_get_msg($mbox, $folder, 'get');
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
