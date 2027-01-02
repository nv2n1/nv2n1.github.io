---
title: "celery-call(1)"
name: "celery-call"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-call/"
description: "celery-call – Call a task by name."
---

<p>celery-call – Call a task by name.</p> <h2>SYNOPSIS</h2>
<pre><code>celery call [OPTIONS] NAME</code></pre><h2>DESCRIPTION</h2>
<p>Call a task by name.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a,</b> --args JSON ARRAY</dt> 
<dd>Positional arguments.</dd> 
<dt><b>-k,</b> --kwargs JSON OBJECT</dt> 
<dd>Keyword arguments.</dd> 
<dt><b>--eta</b> ISO-86091</dt> 
<dd>scheduled time.</dd> 
<dt><b>--countdown</b> FLOAT</dt> 
<dd>eta in seconds from now.</dd> 
<dt><b>--expires</b> ISO-86091 OR FLOAT</dt> 
<dd>expiry time.</dd> 
<dt><b>--serializer</b> TEXT</dt> 
<dd>task serializer.</dd> 
<dt><b>--queue</b> TEXT</dt> 
<dd>custom queue name.</dd> 
<dt><b>--exchange</b> TEXT</dt> 
<dd>custom exchange name.</dd> 
<dt><b>--routing-key</b> TEXT</dt> 
<dd>custom routing key.</dd>
</dl>
