---
title: "fs_discon(1)"
name: "fs_discon"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_discon/"
description: "fs_discon – Manage client \"disconnected mode\""
---

<p>fs_discon – Manage client &quot;disconnected mode&quot;</p> <h2>SYNOPSIS</h2>
<p>fs discon -mode &lt;offline | online&gt; [-policy &lt;client | server&gt;] [-force] [-uid &lt;uid&gt;] [-help]</p><p>fs disc -m &lt;offline | online&gt; [-p &lt;client | server&gt;] [-f] [-u &lt;uid&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs discon</b> command configures &quot;disconnected mode&quot; in the OpenAFS Cache Manager. Disconnected mode allows you to keep reading and writing files in AFS without a network connection, and any changes to files are recorded locally. When the network connection is restored and disconnected mode is turned off, any locally recorded changes are sent to the relevant server.</p>
<p>This command was introduced in OpenAFS 1.5.38.</p> <h2>CAUTIONS</h2>
<p>The &quot;disconnected mode&quot; of the OpenAFS cache manager is still considered an experimental feature. It can be a bit rough around the edges, and you may lose or corrupt data you have written while in disconnected mode. Use with caution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-mode</b> &lt;offline | online&gt;</dt> 
<dd>This turns &quot;disconnected mode&quot; on or off. If &quot;offline&quot; is specified, the client will go into disconnected mode, and the client will no longer make any effort to reach any server over the network. <p>If &quot;online&quot; is specified, the client will come out of disconnected mode, and any pending changes will be sent to the relevant server. If there are errors when synchronizing changes to the server, the client will stay in disconnected mode, unless the <b>-force</b> flag is also given. See <b>-force</b>.</p> </dd> 
<dt><b>-policy</b> &lt;client | server&gt;</dt> 
<dd>This specifies the conflict resolution policy when resynchronizing data afer coming back online. A conflict resolution policy is needed when changes have been made locally on the client while in disconnected mode, and different changes have occurred on the server while we were in disconnected mode. When this happens, there are two different possible results: <p>If &quot;client&quot; is specified, the local changes on the client will overwrite any conflicting changes on the server. This means that if we change a file locally while in disconnected mode, and another user changes the same file in the same place on the fileserver while we are disconnected, the other user's changes will be lost.</p> <p>If &quot;server&quot; is specified, the conflicting changes on the server will overwrite our local changes. This means that if we change a file locally while in disconnected mode, and another user changes the same file in the same place on the fileserver while we are disconnected, our local changes will be lost.</p> <p>The default value is &quot;server&quot;.</p> </dd> 
<dt><b>-force</b></dt> 
<dd>If <b>-force</b> is specified when coming back online, any errors during resynchronization are ignored by throwing away our local changes. That is, if we write our local pending changes to a server while coming back online, and there is an error while writing those changes, those changes will be lost. <p>Without <b>-force</b>, such an error causes the client to stay offline.</p> </dd> 
<dt><b>-uid</b> &lt;<i>uid</i>&gt;</dt> 
<dd>When resynchronizing local pending changes to the relevant fileserver, by default we use the credentials of the user issuing <b>fs discon</b> to send the changes to the fileserver. If <b>-uid</b> is specified, we will instead use the credentials for the specified uid. <p>Note that this will only use the PAG-less credentials of the specified uid. It is currently not possible to specify an arbitrary PAG here.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>
