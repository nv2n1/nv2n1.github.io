---
title: "fs_uuid(1)"
name: "fs_uuid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_uuid/"
description: "fs_uuid – Prints the uuid of the client or generates a new one"
---

<p>fs_uuid – Prints the uuid of the client or generates a new one</p> <h2>SYNOPSIS</h2>
<pre><code>fs uuid [-generate] [-help]</code></pre><h2>DESCRIPTION</h2>
<p><b>fs uuid</b> prints the current UUID of an OpenAFS client. It can optionally force the generation of a new UUID, if needed. The client UUID is used by the <b>fileserver</b> to differentiate clients with the same IP address.</p> <h2>CAUTIONS</h2>
<p>The <b>fs uuid</b> command is only available in OpenAFS versions after 1.4.5 and 1.5.8. The behavior differs slightly between versions. In OpenAFS 1.4.5 and later, the <b>-generate</b> option is required and the UUID for the client machine is never printed. OpenAFS versions 1.5.8 and later will print the UUID.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-generate</b></dt> 
<dd>Generates a new UUID for the cache manager. This is useful if two clients share the same UUID (if systems were cloned incorrectly, for example). <b>-generate</b> is optional in OpenAFS versions 1.5.8 and later, but it is required in OpenAFS versions 1.4.5 and later.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p><b>fs uuid</b> prints out the current UUID for the client or the new UUID if the <b>-generate</b> option is passed to it.</p> <h2>EXAMPLES</h2>
<p>There are only two ways to invoke <b>fs uuid</b> under 1.5.8 and later:</p>

<pre>   % fs uuid
   UUID: 8ac66f9308a8e-47d7-80f7-50d0040cddc2
   % fs uuid -generate
   New UUID: 436bd660-1720-429508e470cff38f5c6fb0
</pre>
<p>Here is the only way to invoke <b>fs uuid</b> under OpenAFS 1.4.5 and later:</p>

<pre>   % fs uuid -generate
   New uuid generated.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged on as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
