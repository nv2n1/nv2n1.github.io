---
title: "eurephiadm-blacklist(7)"
name: "eurephiadm-blacklist"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-blacklist/"
description: "eurephiadm-blacklist – Manage the eurephia blacklist"
---

<p><b>eurephiadm-blacklist - Manage the eurephia blacklist</b></p> <h2>DESCRIPTION</h2>
<p>After a configured amount of failed attempts, IP addresses, certificates and/or user names will get blacklisted. The <b>eurephiadm blacklist</b> command can be used to delete blacklist entries, or even explicitly add new blacklist entries manually.</p>
<p>Available modes for the blacklist command are:</p>
<dl> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all entries on the blacklist</dd> 
<dt><b>-A</b> | <b>--add</b></dt> 
<dd>Add an entry to the blacklist</dd> 
<dt><b>-D</b> | <b>--delete</b></dt> 
<dd>Delete an entry from the blacklist</dd> 
<dt><b>-h</b> | <b>--help</b> [&lt;mode&gt;]</dt> 
<dd>Show help</dd>
</dl> <h2>LIST MODE</h2>
<p>The blacklist list mode will show registered entries in the blacklist.</p>
<dl> 
<dt><b>-v</b> | <b>--verbose</b></dt> 
<dd>Show more details</dd>
</dl> <h3>Filters:</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;ip address&gt;</dt> 
<dd>IP address</dd>
</dl> <h2>ADD MODE</h2>
<p>The blacklist add mode will register a new entry to be blacklisted.</p> <h3>One of the following parameters must be given (only one):</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;ip address&gt;</dt> 
<dd>IP address</dd>
</dl> <h2>DELETE MODE</h2>
<p>The blacklist delete mode will remove a blacklisted entry.</p> <h3>One of the following parameters must be given (only one):</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;ip address&gt;</dt> 
<dd>IP address</dd> 
<dt><b>-b</b> | <b>--blid</b> &lt;ID&gt;</dt> 
<dd>Blacklist record ID</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-attempts/">eurephiadm-attempts</a></b>(7), <b>eurephia-config</b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
