---
title: "hypothesis-client-groups-members(1)"
name: "hypothesis-client-groups-members"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis-client-groups-members/"
description: "hypothesis-client groups members – Fetch a list of all members (users) in a group."
---

<p>hypothesis-client groups members – Fetch a list of all members (users) in a group.</p> <h2>SYNOPSIS</h2>
<pre><code>hypothesis-client groups members [OPTIONS] &lt;ID&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Fetch a list of all members (users) in a group.</p>
<p>Returned user resource only contains public-facing user data. Authenticated user must have read access to the group. Does not require authentication for reading members of public groups. Returned members are unsorted.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;ID&gt;</dd> 
 
<dd>unique Group ID</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>json file to write groups members to, writes to stdout if not given</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
