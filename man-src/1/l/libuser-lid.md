---
title: "libuser-lid(1)"
name: "libuser-lid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libuser-lid/"
description: "lid – Display user's groups or group's users"
---

<p>lid – Display user's groups or group's users</p>
 <h2>SYNOPSIS</h2>
<pre><code>lid [OPTION]... [name]</code></pre><h2>DESCRIPTION</h2>
<p>Displays information about groups containing user <i>name</i>, or users contained in group <i>name</i>.</p>
<p>By default <b>lid</b> lists groups containing user <i>name</i>, or groups containing the invoking user if <i>name</i> is not specified; the mode of operation can be changed using the <b>-g</b> option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b>, <b>--group</b></dt> 
<dd>List users in a group <i>name</i>, or in the invoking user's primary group if <i>name</i> is not specified.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-n</b>, <b>--onlynames</b></dt> 
<dd>List only group or user names. By default the corresponging user or group IDs are listed too.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, 1 on error.</p>
