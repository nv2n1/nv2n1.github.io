---
title: "celery-shell(1)"
name: "celery-shell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-shell/"
description: "celery-shell – Start shell session with convenient access..."
---

<p>celery-shell – Start shell session with convenient access...</p> <h2>SYNOPSIS</h2>
<pre><code>celery shell [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Start shell session with convenient access to celery symbols.</p>
<p>The following symbols will be added to the main globals: - ``celery``: the current application. - ``chord``, ``group``, ``chain``, ``chunks``, <br/> ``xmap``, ``xstarmap`` ``subtask``, ``Task`` - all registered tasks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I,</b> --ipython</dt> 
<dd>Force IPython.</dd> 
<dt><b>-B,</b> --bpython</dt> 
<dd>Force bpython.</dd> 
<dt><b>--python</b></dt> 
<dd>Force default Python shell.</dd> 
<dt><b>-T,</b> --without-tasks</dt> 
<dd>Don't add tasks to locals.</dd> 
<dt><b>--eventlet</b></dt> 
<dd>Use eventlet.</dd> 
<dt><b>--gevent</b></dt> 
<dd>Use gevent.</dd>
</dl>
