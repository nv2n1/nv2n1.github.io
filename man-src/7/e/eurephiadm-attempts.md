---
title: "eurephiadm-attempts(7)"
name: "eurephiadm-attempts"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-attempts/"
description: "eurephiadm-attempts – Manage the attempts log in eurephia"
---

<p><b>eurephiadm-attempts - Manage the attempts log in eurephia</b></p> <h2>DESCRIPTION</h2>
<p>When a remote user fails to authenticate correctly, the attempt will be logged. After a certain amount of attempts the IP address, certificate and/or user account will be blocked. The <b>eurephiadm attempts</b> command is used to get an overview over what is registered as failed attempts and to give the possibility to reset or delete the registered attempts counter.</p>
<p>Available modes for the attempts command are:</p>
<dl> 
<dt><b>-D</b> | <b>--delete</b></dt> 
<dd>Delete a registered login attempt</dd> 
<dt><b>-R</b> | <b>--reset</b></dt> 
<dd>Reset a registered login attempt</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all registered login attempts</dd> 
<dt><b>-h</b> | <b>--help</b> &lt;mode&gt;</dt> 
<dd>Show help</dd>
</dl> <h2>DELETE MODE</h2>
<p>The attempts delete mode will remove a record from the attempts log.</p> <h3>One of the following parameters must be given (only one):</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name to delete</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest to delete</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;IP address&gt;</dt> 
<dd>IP address to delete</dd> 
<dt><b>-a</b> | <b>--attemptid</b> &lt;ID&gt;</dt> 
<dd>Attempts record ID to delete</dd>
</dl> <h2>RESET MODE</h2>
<p>The attempts reset mode will reset the attempt counter.</p> <h3>One of the following parameters must be given (only one):</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name to reset</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest to reset</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;IP address&gt;</dt> 
<dd>IP address to reset</dd> 
<dt><b>-a</b> | <b>--attemptid</b> &lt;ID&gt;</dt> 
<dd>Attempts record ID to reset</dd>
</dl> <h2>LIST MODE</h2>
<p>The attempts list mode will show all registered login attempts.</p>
<dl> 
<dt><b>-v</b> | <b>--verbose</b></dt> 
<dd>Show more details</dd>
</dl> <h3>Filters:</h3>
<dl> 
<dt><b>-u</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>List only attempts matching the given user name</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>List only attempts matching the given SHA1 certificate digest</dd> 
<dt><b>-i</b> | <b>--ipaddr</b> &lt;IP address&gt;</dt> 
<dd>List only attempts matching the given IP address</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-blacklist/">eurephiadm-blacklist</a></b>(7), <b>eurephia-config</b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
