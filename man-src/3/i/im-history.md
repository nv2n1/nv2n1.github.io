---
title: "IM::History(3)"
name: "im-history"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-history/"
description: "IM::History – mail/news history database handler"
---

<p>IM::History – mail/news history database handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::History;
 history_open($with_lock);
 history_dump();
 history_store($msgid, $folder);
 history_lookup($msgid, LookUpAll);
 history_lookup($msgid, LookUpMsg);
 history_delete($msgid, $folder);
 history_rename($id, $m1, $m2);
 history_link($id, $m1, $m2);
 history_close();</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::History</i> module handles mail/news database.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
