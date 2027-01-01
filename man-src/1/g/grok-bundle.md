---
title: "grok-bundle(1)"
name: "grok-bundle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-bundle/"
description: "GROK-BUNDLE – Create clone.bundle files for use with \"repo\""
---

<p>GROK-BUNDLE - Create clone.bundle files for use with &quot;repo&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>grok-bundle [options] -c grokmirror.conf -o path</code></pre><h2>DESCRIPTION</h2>
<p>Android's &quot;repo&quot; tool will check for the presence of clone.bundle files before performing a fresh git clone. This is done in order to offload most of the git traffic to a CDN and reduce the load on git servers themselves.</p>
<p>This command will generate clone.bundle files in a hierarchy expected by repo. You can then sync the output directory to a CDN service.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing (default: False)</dd> 
<dt><b>-c</b><i> CONFIG,<b></b></i><b><b> --config</b></b><i><b> CONFIG</b></i></dt> 
<dd>Location of the configuration file</dd> 
<dt><b>-o</b><i> OUTDIR,<b></b></i><b><b> --outdir</b></b><i><b> OUTDIR</b></i></dt> 
<dd>Location where to store bundle files</dd> 
<dt><b>-g</b><i> GITARGS,<b></b></i><b><b> --gitargs</b></b><i><b> GITARGS</b></i></dt> 
<dd>extra args to pass to git (default: -c core.compression=9)</dd> 
<dt><b>-r</b><i> REVLISTARGS,<b></b></i><b><b> --revlistargs</b></b><i><b> REVLISTARGS</b></i></dt> 
<dd>Rev-list args to use (default: --branches HEAD)</dd> 
<dt><b>-s</b><i> MAXSIZE,<b></b></i><b><b> --maxsize</b></b><i><b> MAXSIZE</b></i></dt> 
<dd>Maximum size of git repositories to bundle (in GiB) (default: 2)</dd> 
<dt><b>-i<b>,</b><b></b></b><i><b>--include</b></i><b><b> INCLUDE</b></b></dt> 
<dd>List repositories to bundle (accepts shell globbing) (default: *)</dd>
</dl>
<h2>EXAMPLES</h2> <p>grok-bundle -c grokmirror.conf -o /var/www/bundles -i /pub/scm/linux/kernel/git/torvalds/linux.git /pub/scm/linux/kernel/git/stable/linux.git /pub/scm/linux/kernel/git/next/linux-next.git</p><h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-pull/">grok-pull</a>(1)</li> <li><a href="/docs/linux/man/1-grok-manifest/">grok-manifest</a>(1)</li> <li><a href="/docs/linux/man/1-grok-fsck/">grok-fsck</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
