---
title: "celery-purge(1)"
name: "celery-purge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-purge/"
description: "celery-purge – Erase all messages from all known task..."
---

<p>celery-purge – Erase all messages from all known task...</p> <h2>SYNOPSIS</h2>
<pre><code>celery purge [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Erase all messages from all known task queues.</p>
<p>Warning:</p>
<p> <br/> There's no undo operation for this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f,</b> --force</dt> 
<dd>Don't prompt for verification.</dd> 
<dt><b>-Q,</b> --queues COMMA SEPARATED LIST</dt> 
<dd>Comma separated list of queue names to purge.</dd> 
<dt><b>-X,</b> --exclude-queues COMMA SEPARATED LIST</dt> 
<dd>Comma separated list of queues names not to purge.</dd>
</dl>
