---
title: "hypothesis-client-groups-fetch(1)"
name: "hypothesis-client-groups-fetch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis-client-groups-fetch/"
description: "hypothesis-client groups fetch – Fetch a single Group resource"
---

<p>hypothesis-client groups fetch – Fetch a single Group resource</p> <h2>SYNOPSIS</h2>
<pre><code>hypothesis-client groups fetch [OPTIONS] &lt;ID&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Fetch a single Group resource</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;ID&gt;</dd> 
 
<dd>unique Group ID</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-e</b>, <b>--expand</b> &lt;EXPAND&gt;</p>
<dl> 
 
<dd>Expand the organization, scope, or both</dd> 
 
<dd>Possible values: - organization: Expand `organization` field to `Org` - scopes: Expand `scopes` field to `Scope`</dd>
</dl>
<p><b>-o</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>write group to this file in JSON format</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
