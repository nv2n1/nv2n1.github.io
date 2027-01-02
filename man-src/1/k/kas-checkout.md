---
title: "kas-checkout(1)"
name: "kas-checkout"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-checkout/"
description: "kas-checkout – kas checkout plugin"
---

<p>kas-checkout – kas checkout plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas checkout [-h] [--skip STEP] [--force-checkout] [--update] [config]</code></pre><h2>DESCRIPTION</h2>
<p>Checks out all necessary repositories and sets up the build directory as specified in the configuration file.</p>
<p>This plugin implements the <b>kas checkout</b> command.</p>
<p>When this command is executed, kas will checkout repositories and set up the build directory as specified in the chosen config file. This command is useful if you need to inspect the configuration or modify any of the checked out layers before starting a build.</p>
<p>For example, to setup the configuration described in the file <b>kas-project.yml</b> you could run:</p> 
<pre>kas checkout kas-project.yml
</pre>
<h2>OPTIONS</h2>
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
</dl><h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
