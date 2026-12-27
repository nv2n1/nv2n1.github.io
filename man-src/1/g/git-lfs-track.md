---
title: "git-lfs-track(1)"
name: "git-lfs-track"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-track/"
description: "git-lfs-track – View or add Git LFS paths to Git attributes"
---

<p>git-lfs-track – View or add Git LFS paths to Git attributes</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs track [options] [&lt;pattern&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Start tracking the given patterns(s) through Git LFS. The argument is written to .gitattributes. If no paths are provided, simply list the currently-tracked paths.</p>
<p>The <i>gitattributes documentation</i> &lt;https://git-scm.com/docs/gitattributes&gt; states that patterns use the <i>gitignore pattern rules</i> &lt;https://git-scm.com/docs/gitignore&gt; to match paths. This means that patterns which contain asterisk (*), question mark (?), and the bracket characters ([ and ]) are treated specially; to disable this behavior and treat them literally instead, use --filename or escape the character with a backslash.</p> <h2>OPTIONS</h2>
<p>-v, --verbose</p>
<p>If enabled, have git lfs track log files which it will touch. Disabled by default.</p>
<p>-d, --dry-run</p>
<p>If enabled, have git lfs track log all actions it would normally take (adding entries to .gitattributes, touching files on disk, etc) without performing any mutative operations to the disk.</p><p>git lfs track --dry-run [files] also implicitly mocks the behavior of passing the --verbose, and will log in greater detail what it is doing.</p>
<p>Disabled by default.</p> <p>-j, --json</p>
<p>Writes the currently tracked patterns as JSON to STDOUT, if the command exits successfully. Intended for interoperation with external tools. Can not be combined with any &lt;pattern&gt; arguments. If --no-excluded is also provided, that option will have no effect.</p>
<p>--filename</p>
<p>Treat the arguments as literal filenames, not as patterns. Any special glob characters in the filename will be escaped when writing the .gitattributes file.</p>
<p>-l, --lockable</p>
<p>Make the paths 'lockable', meaning they should be locked to edit them, and will be made read-only in the working copy when not locked.</p>
<p>--not-lockable</p>
<p>Remove the lockable flag from the paths so they are no longer read-only unless locked.</p>
<p>--no-excluded</p>
<p>Do not list patterns that are excluded in the output; only list patterns that are tracked.</p>
<p>--no-modify-attrs</p>
<p>Makes matched entries stat-dirty so that Git can re-index files you wish to convert to LFS. Does not modify any .gitattributes file(s).</p> <h2>EXAMPLES</h2>
<p>•List the patterns that Git LFS is currently tracking:</p><p>git lfs track</p> 
<p>•Configure Git LFS to track GIF files:</p><p>git lfs track &quot;*.gif&quot;</p> 
<p>•Configure Git LFS to track PSD files and make them read-only unless locked:</p><p>git lfs track --lockable &quot;*.psd&quot;</p> 
<p>•Configure Git LFS to track the file named project [1].psd:</p><p>git lfs track --filename &quot;project [1].psd&quot;</p> <h2>SEE ALSO</h2>
<p>git-lfs-untrack(1), git-lfs-install(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
