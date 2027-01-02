---
title: "kas-lock(1)"
name: "kas-lock"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-lock/"
description: "kas-lock – kas lock plugin"
---

<p>kas-lock – kas lock plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas lock [-h] [--skip STEP] [--force-checkout] [--update] [--indent INDENT]
         [--sort]
         [config]</code></pre><h2>DESCRIPTION</h2>
<p>Create and update kas project lockfiles.</p>
<p>This plugin implements the <b>kas lock</b> command.</p>
<p>When this command is executed a locking spec is created which only contains the exact commit of each repository. This is used to pin the commit of floating branches and tags, while still keeping an easy update path. The lockfile is created next to the first file on the kas cmdline. For details on the locking support, see <b>kas.includehandler.IncludeHandler</b>.</p>
<p><b>Note:</b></p> <ul> <li>all referenced repositories are checked out to resolve cross-repo configs</li> <li>all branches are resolved before patches are applied</li>
</ul>
<p><b>Updating lockfiles</b></p>
<p>When updating lockfiles, kas attempts to update the repository revisions in the lockfile that defines the revision. If a repository is exclusively locked in an external lockfile, this lock is not updated (we cannot modify an external repository). However, if the revision is also defined in a local lockfile, it is updated in the local lockfile.</p>
<p>The algorithm for determining where to pin the revision of a repository is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>Find all repositories that have a floating ref (i.e. no commit). Assign to <i>to-lock</i> list</dd> 
<dt>2.</dt> 
<dd>Iterate over all lockfiles (in include order)</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>for each repository, check if it is locked in the current file</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>if lock is up to date, remove from <i>to-lock</i> list</dd> 
<dt>2.</dt> 
<dd>else if lockfile is internal, update lockfile, remove from <i>to-lock</i> list</dd> 
<dt>3.</dt> 
<dd>else (repo is locked in external lockfile): mark repo external</dd>
</dl>
<dl> 
<dt>3.</dt> 
<dd>Remove all repos with <i>external</i> marks from <i>to-lock</i> list</dd> 
<dt>4.</dt> 
<dd>Add all remaining repos in <i>to-lock</i> list to topmost lockfile, create if needed</dd>
</dl><p><b>Examples</b></p>
<p>The lockfile is created as <b>kas-project.lock.yml</b>. Call again to regenerate lockfile:</p> 
<pre>kas lock --update kas-project.yml
</pre>
<p>The generated lockfile will automatically be used to pin the revisions:</p> 
<pre>kas build kas-project.yml
</pre>
<p>Note, that the lockfiles should be checked-in into the VCS.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>config</b></dt> 
<dd>Config file(s), separated by colon. Using .config.yaml in KAS_WORK_DIR if none is specified.</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>--skip=[]</b></dt> 
<dd>Skip build steps. To skip more than one step, use this argument multiple times. <p>Possible choices: setup_dir, setup_home, make_non_interactive, init_setup_repos, repo_setup_loop, finish_setup_repos, repos_checkout, repos_apply_patches, setup_environ, write_bbconfig</p> </dd> 
<dt><b>--force-checkout=False</b></dt> 
<dd>Always checkout the desired commit/branch/tag of each repository, discarding any local changes</dd> 
<dt><b>--update=False</b></dt> 
<dd>Pull new upstream changes to the desired branch even if it is already checked out locally</dd> 
<dt><b>--indent=2</b></dt> 
<dd>Line indent (# of spaces, default: 2)</dd> 
<dt><b>--sort=False</b></dt> 
<dd>Alphanumerically sort keys in output</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-project-config(1)</b>, <b>kas-dump(1)</b>, <b>kas-build(1)</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
