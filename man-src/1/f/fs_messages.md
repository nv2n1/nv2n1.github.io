---
title: "fs_messages(1)"
name: "fs_messages"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_messages/"
description: "fs_messages – Sets whether the Cache Manager writes log messages"
---

<p>fs_messages – Sets whether the Cache Manager writes log messages</p> <h2>SYNOPSIS</h2>
<p>fs messages [-show (user|console|all|none)] [-help]</p><p>fs me [-s (user|console|all|none)] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs messages</b> command controls whether the Cache Manager displays status and warning messages on user screens, the client machine console, on both, or on neither.</p>
<p>There are two types of Cache Manager messages:</p>
<ul> <li>User messages provide user-level status and warning information, and the Cache Manager directs them to user screens.</li> <li>Console messages provide system-level status and warning information, and the Cache Manager directs them to the client machine's designated console.</li>
</ul>
<p>Disabling messaging completely is not recommended, because the messages provide useful status and warning information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-show</b> (user|console|all|none)</dt> 
<dd>Specifies the types of messages to display. Choose one of the following values:</dd>
</dl> <dl> 
<dt>user</dt> 
<dd>Send user messages to user screens.</dd> 
<dt>console</dt> 
<dd>Send console messages to the console.</dd> 
<dt>all</dt> 
<dd>Send user messages to user screens and console messages to the console (the default if the <b>-show</b> argument is omitted).</dd> 
<dt>none</dt> 
<dd>Do not send any messages to user screens or the console.</dd>
</dl> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command instructs the Cache Manager to display both types of messages:</p>

<pre>   % fs messages -show all
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
