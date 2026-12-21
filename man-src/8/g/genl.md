---
title: "genl(8)"
name: "genl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genl/"
description: "genl – generic netlink utility frontend"
---

<p>genl – generic netlink utility frontend</p> <h2>SYNOPSIS</h2>
<p>genl[ OPTIONS ] OBJECT genl { -V[ersion] | -h[elp] }</p><p>OPTIONS := { -s[tatistics] | -d[etails] | -j[son] | -p[retty] }</p><p>OBJECT := { ctrl CTRL_OPTS }</p><p>CTRL_OPTS := { help | list | monitor | get PARMS }</p><p>PARMS := { name NAME | id ID }</p><h2>DESCRIPTION</h2>
<p>The <b>genl</b> utility provides a simple frontend to the generic netlink library. Although it's designed to support multiple <i>OBJECT</i>s, for now only the <b>ctrl</b> object is available, which is used to query the generic netlink controller.</p> <h3>ctrl</h3>
<p>The generic netlink controller can be queried in various ways:</p>
<dl> 
<dt><b>help</b></dt> 
<dd>This command just prints a help text for the <b>ctrl</b> object.</dd> 
<dt><b>list</b></dt> 
<dd>Show the registered netlink users.</dd> 
<dt><b>monitor</b></dt> 
<dd>Listen for generic netlink notifications.</dd> 
<dt><b>get</b></dt> 
<dd>Query the controller for a given user, identified either by <b>name</b> or <b>id</b>.</dd>
</dl> <h2>OPTIONS</h2>
<p>genl supports the following options.</p>
<dl> 
<dt><b>-h, -help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, -Version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-s, -stats, -statistics</b></dt> 
<dd>Show object statistics.</dd> 
<dt><b>-d, -details</b></dt> 
<dd>Show object details.</dd> 
<dt><b>-j, -json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).</dd> 
<dt><b>-p, -pretty</b></dt> 
<dd>Add indentation for readability.</dd> 
<dt><b>-r, -raw</b></dt> 
<dd>Dump raw output only.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p> <h2>AUTHOR</h2>
<p>genl was written by Jamal Hadi Salim &lt;hadi@cyberus.ca&gt;.</p>
<p>This manual page was written by Petr Sabata &lt;contyk@redhat.com&gt;.</p>
