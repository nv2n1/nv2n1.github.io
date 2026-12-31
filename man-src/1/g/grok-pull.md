---

title: "grok-pull(1)"
name: "grok-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-pull/"
description: "GROK-PULL – Clone or update local git repositories"
---

<p>GROK-PULL - Clone or update local git repositories</p> <h2>SYNOPSIS</h2>
<pre><code>grok-pull -c /path/to/grokmirror.conf</code></pre><h2>DESCRIPTION</h2>
<p>Grok-pull is the main tool for replicating repository updates from the grokmirror primary server to the mirrors.</p>
<p>Grok-pull has two modes of operation -- onetime and continuous (daemonized). In one-time operation mode, it downloads the latest manifest and applies any outstanding updates. If there are new repositories or changes in the existing repositories, grok-pull will perform the necessary git commands to clone or fetch the required data from the master. Once all updates are applied, it will write its own manifest and exit. In this mode, grok-pull can be run manually or from cron.</p>
<p>In continuous operation mode (when run with -o), grok-pull will continue running after all updates have been applied and will periodically re-download the manifest from the server to check for new updates. For this to work, you must set pull.refresh in grokmirror.conf to the amount of seconds you would like it to wait between refreshes.</p>
<p>If pull.socket is specified, grok-pull will also listen on a socket for any push updates (relative repository path as present in the manifest file, terminated with newlines). This can be used for pubsub subscriptions (see contrib).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing</dd> 
<dt><b>-n<b>,</b><b> --no-mtime-check</b></b></dt> 
<dd>Run without checking manifest mtime.</dd> 
<dt><b>-o<b>,</b><b> --continuous</b></b></dt> 
<dd>Run continuously (no effect if refresh is not set)</dd> 
<dt><b>-c</b><i> CONFIG,<b></b></i><b><b> --config</b><b>=</b></b><i><b>CONFIG</b></i></dt> 
<dd>Location of the configuration file</dd> 
<dt><b>-p<b>,</b><b> --purge</b></b></dt> 
<dd>Remove any git trees that are no longer in manifest.</dd> 
<dt><b>--force-purge</b></dt> 
<dd>Force purge operation despite significant repo deletions</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Use grokmirror.conf and modify it to reflect your needs. The example configuration file is heavily commented. To invoke, run:</p> 
<pre>grok-pull -v -c /path/to/grokmirror.conf
</pre>
<h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-manifest/">grok-manifest</a>(1)</li> <li><a href="/docs/linux/man/1-grok-fsck/">grok-fsck</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Please email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
