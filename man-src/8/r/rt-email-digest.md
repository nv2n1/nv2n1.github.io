---
title: "rt-email-digest(8)"
name: "rt-email-digest"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-email-digest/"
description: "rt-email-digest – dispatches all deferred RT notifications as a per-user digest"
---

<p>rt-email-digest – dispatches all deferred RT notifications as a per-user digest</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-email-digest -m (daily|weekly) [--print] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a tool to dispatch all deferred RT notifications as a per-user object.</p> <h2>OPTIONS</h2>
<dl> 
<dt>mode</dt> 
<dd>Specify whether this is a daily or weekly run. <p>--mode is equal to -m</p> </dd> 
<dt>print</dt> 
<dd>Print the resulting digest messages to STDOUT; don't mail them. Do not mark them as sent <p>--print is equal to -p</p> </dd> 
<dt>help</dt> 
<dd>Print this message <p>--help is equal to -h</p> </dd>
</dl>
