---

title: "grok-dumb-pull(1)"
name: "grok-dumb-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-dumb-pull/"
description: "GROK-DUMB-PULL – Update git repositories not managed by grokmirror"
---

<p>GROK-DUMB-PULL - Update git repositories not managed by grokmirror</p> <h2>SYNOPSIS</h2>
<pre><code>grok-dumb-pull [options] /path/to/repos</code></pre><h2>DESCRIPTION</h2>
<p>This is a satellite utility that updates repositories not exported via grokmirror manifest. You will need to manually clone these repositories using &quot;git clone --mirror&quot; and then define a cronjob to update them as frequently as you require. Grok-dumb-pull will bluntly execute &quot;git remote update&quot; in each of them.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing</dd> 
<dt><b>-s<b>,</b><b> --svn</b></b></dt> 
<dd>The remotes for these repositories are Subversion</dd> 
<dt><b>-r</b><i> REMOTES,<b></b></i><b><b> --remote-names</b><b>=</b></b><i><b>REMOTES</b></i></dt> 
<dd>Only fetch remotes matching this name (accepts globbing, can be passed multiple times)</dd> 
<dt><b>-u</b><i> POSTHOOK,<b></b></i><b><b> --post-update-hook</b><b>=</b></b><i><b>POSTHOOK</b></i></dt> 
<dd>Run this hook after each repository is updated. Passes full path to the repository as the sole argument.</dd> 
<dt><b>-l</b><i> LOGFILE,<b></b></i><b><b> --logfile</b><b>=</b></b><i><b>LOGFILE</b></i></dt> 
<dd>Put debug logs into this file</dd>
</dl>
<h2>EXAMPLES</h2>
<p>The following will update all bare git repositories found in /path/to/repos hourly, and /path/to/special/repo.git daily, fetching only the &quot;github&quot; remote:</p> 
<pre>MAILTO=root
# Update all repositories found in /path/to/repos hourly
0 * * * * mirror /usr/bin/grok-dumb-pull /path/to/repos
# Update /path/to/special/repo.git daily, fetching &quot;github&quot; remote
0 0 * * * mirror /usr/bin/grok-dumb-pull -r github /path/to/special/repo.git
</pre>
<p>Make sure the user &quot;mirror&quot; (or whichever user you specified) is able to write to the repos specified.</p> <h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-pull/">grok-pull</a>(1)</li> <li><a href="/docs/linux/man/1-grok-manifest/">grok-manifest</a>(1)</li> <li><a href="/docs/linux/man/1-grok-fsck/">grok-fsck</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
