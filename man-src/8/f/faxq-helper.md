---
title: "faxq-helper(8)"
name: "faxq-helper"
section: "8"
letter: "f"
url: "/docs/linux/man/8-faxq-helper/"
description: "faxq-helper – privileged helper process to access the fax queue"
---

<p>faxq-helper – privileged helper process to access the fax queue</p> <h2>SYNOPSIS</h2>
<pre><code>faxq-helper &lt;command&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>faxq-helper</i> is part of the internal workings of <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1).</p>
<p>Formerly, the /var/spool/fax/outgoing directory was world-writeable, leading to all sort of funny symlink attacks against <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) and faxrunq(8).</p>
<p>These days, it's owned by the user ``uucp'', and only this user can write to it. To be able to put jobs there, <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) calls <i>faxq-helper</i> for very clearly defined purposes:</p>
<p> <br/> - make a new queue directory</p>
<p> <br/> - put a new fax G3 file into this queue directory</p>
<p> <br/> - put a JOB file into this queue directory, and activate the fax job</p>
<p>and possibly:</p>
<p> <br/> - remove a fax job from the queue (to be used by faxrm and in case of errors)</p>
<p> <br/> - re-queue a job that has been suspended due to repeated failures (faxq -r)</p>
<p>To achieve this, <i>faxq-helper</i> is installed set-user-id uucp. If you remove the suid bit, or chown the fax queue directory to a different user, it will stop working.</p>
 <h2>RETURN VALUES</h2>
<p><i>faxq-helper</i> has the following exit() values:</p>

<dl> 
<dt><b>0</b></dt> 
<dd>everything went fine  </dd> 
<dt><b>1</b></dt> 
<dd>invalid JOB ID specified on the command line  </dd> 
<dt><b>2</b></dt> 
<dd>some problem with the directory setup of the outgoing queue dir, /var/spool/fax/outgoing (it will print a detailed error message)  </dd> 
<dt><b>3</b></dt> 
<dd>some problems with the user ID setup of the ``uucp'' user (it will print a detailed error message)  </dd> 
<dt><b>10</b></dt> 
<dd>failure to process the specified command (it will print a detailed error message)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/1-faxq/">faxq</a>(1), <a href="/docs/linux/man/1-faxrm/">faxrm</a>(1), <a href="/docs/linux/man/5-faxqueue/">faxqueue</a>(5)</p> <h2>AUTHOR</h2>
<p><i>faxq-helper</i> is Copyright (C) 2004-2006 by Gert Doering, &lt;gert@greenie.muc.de&gt;.</p>
