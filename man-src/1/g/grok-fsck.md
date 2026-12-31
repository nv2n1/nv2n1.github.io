---

title: "grok-fsck(1)"
name: "grok-fsck"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-fsck/"
description: "GROK-FSCK – Optimize mirrored repositories and check for corruption"
---

<p>GROK-FSCK - Optimize mirrored repositories and check for corruption</p> <h2>SYNOPSIS</h2>
<pre><code>grok-fsck -c /path/to/grokmirror.conf</code></pre><h2>DESCRIPTION</h2>
<p>Git repositories should be routinely repacked and checked for corruption. This utility will perform the necessary optimizations and report any problems to the email defined via fsck.report_to ('root' by default). It should run weekly from cron or from the systemd timer (see contrib).</p>
<p>Please examine the example grokmirror.conf file for various things you can tweak.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing</dd> 
<dt><b>-f<b>,</b><b> --force</b></b></dt> 
<dd>Force immediate run on all repositories.</dd> 
<dt><b>-c</b><i> CONFIG,<b></b></i><b><b> --config</b><b>=</b></b><i><b>CONFIG</b></i></dt> 
<dd>Location of fsck.conf</dd> 
<dt><b>--repack-only</b></dt> 
<dd>Only find and repack repositories that need optimizing (nightly run mode)</dd> 
<dt><b>--connectivity</b></dt> 
<dd>(Assumes --force): Run git fsck on all repos, but only check connectivity</dd> 
<dt><b>--repack-all-quick</b></dt> 
<dd>(Assumes --force): Do a quick repack of all repos</dd> 
<dt><b>--repack-all-full</b></dt> 
<dd>(Assumes --force): Do a full repack of all repos</dd>
</dl>
<h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-manifest/">grok-manifest</a>(1)</li> <li><a href="/docs/linux/man/1-grok-pull/">grok-pull</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
