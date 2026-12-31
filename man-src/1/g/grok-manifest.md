---

title: "grok-manifest(1)"
name: "grok-manifest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-manifest/"
description: "GROK-MANIFEST – Create manifest for use with grokmirror"
---

<p>GROK-MANIFEST - Create manifest for use with grokmirror</p> <h2>SYNOPSIS</h2>
<pre><code>grok-manifest [opts] -m manifest.js[.gz] -t /path [/path/to/bare.git]</code></pre><h2>DESCRIPTION</h2>
<p>Call grok-manifest from a git post-update or post-receive hook to create the latest repository manifest. This manifest file is downloaded by mirroring systems (if manifest is newer than what they already have) and used to only clone/pull the repositories that have changed since the grok-pull's last run.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--cfgfile<b>=</b></b><i><b>CFGFILE</b></i></dt> 
<dd>Path to grokmirror.conf containing a [manifest] section</dd> 
<dt><b>-m</b><i> MANIFILE,<b></b></i><b><b> --manifest</b><b>=</b></b><i><b>MANIFILE</b></i></dt> 
<dd>Location of manifest.js or manifest.js.gz</dd> 
<dt><b>-t</b><i> TOPLEVEL,<b></b></i><b><b> --toplevel</b><b>=</b></b><i><b>TOPLEVEL</b></i></dt> 
<dd>Top dir where all repositories reside</dd> 
<dt><b>-l</b><i> LOGFILE,<b></b></i><b><b> --logfile</b><b>=</b></b><i><b>LOGFILE</b></i></dt> 
<dd>When specified, will put debug logs in this location</dd> 
<dt><b>-c<b>,</b><b> --check-export-ok</b></b></dt> 
<dd>Honor the git-daemon-export-ok magic file and do not export repositories not marked as such</dd> 
<dt><b>-n<b>,</b><b> --use-now</b></b></dt> 
<dd>Use current timestamp instead of parsing commits</dd> 
<dt><b>-p<b>,</b><b> --purge</b></b></dt> 
<dd>Purge deleted git repositories from manifest</dd> 
<dt><b>-x<b>,</b><b> --remove</b></b></dt> 
<dd>Remove repositories passed as arguments from the manifest file</dd> 
<dt><b>-y<b>,</b><b> --pretty</b></b></dt> 
<dd>Pretty-print the generated manifest (sort repos and add indentation). This is much slower, so should be used with caution on large collections.</dd> 
<dt><b>-w<b>,</b><b> --wait-for-manifest</b></b></dt> 
<dd>When running with arguments, wait if manifest is not there (can be useful when multiple writers are writing to the manifest file via NFS)</dd> 
<dt><b>-i</b><i> IGNORE,<b></b></i><b><b> --ignore-paths</b><b>=</b></b><i><b>IGNORE</b></i></dt> 
<dd>When finding git dirs, ignore these paths (can be used multiple times, accepts shell-style globbing)</dd> 
<dt><b>-o<b>,</b><b> --fetch-objstore</b></b></dt> 
<dd>Fetch updates into objstore repo (if used)</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing</dd>
</dl>
<p>You can set some of these options in a config file that you can pass via <b>--cfgfile</b> option. See example grokmirror.conf file for documentation. Values passed via cmdline flags will override the corresponding config file values.</p> <h2>EXAMPLES</h2>
<p>The examples assume that the repositories are located in <b>/var/lib/gitolite3/repositories</b>.</p>
<p>Initial manifest generation:</p> 
<pre>/usr/bin/grok-manifest -m /var/www/html/manifest.js.gz \
    -t /var/lib/gitolite3/repositories
</pre>
<p>Inside the git hook:</p> 
<pre>/usr/bin/grok-manifest -m /var/www/html/manifest.js.gz \
    -t /var/lib/gitolite3/repositories -n `pwd`
</pre>
<p>To purge deleted repositories from the manifest, use the <b>-p</b> flag when running from cron:</p> 
<pre>/usr/bin/grok-manifest -m /var/www/html/manifest.js.gz \
    -t /var/lib/gitolite3/repositories -p
</pre>
<p>You can also add it to the gitolite's <b>D</b> command using the <b>-x</b> flag:</p> 
<pre>/usr/bin/grok-manifest -m /var/www/html/manifest.js.gz \
    -t /var/lib/gitolite3/repositories \
    -x $repo.git
</pre>
<p>To troubleshoot potential problems, you can pass <b>-l</b> parameter to grok-manifest, just make sure the user executing the hook command (user git or gitolite, for example) is able to write to that location:</p> 
<pre>/usr/bin/grok-manifest -m /var/www/html/manifest.js.gz \
    -t /var/lib/gitolite3/repositories \
    -l /var/log/grokmirror/grok-manifest.log -n `pwd`
</pre>
<h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-pull/">grok-pull</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
