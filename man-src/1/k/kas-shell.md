---
title: "kas-shell(1)"
name: "kas-shell"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-shell/"
description: "kas-shell – kas shell plugin"
---

<p>kas-shell – kas shell plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas shell [-h] [--skip STEP] [--force-checkout] [--update] [-E] [-k]
          [-c COMMAND]
          [config]</code></pre><h2>DESCRIPTION</h2>
<p>Run a shell in the build environment.</p>
<p>This plugin implements the <b>kas shell</b> command.</p>
<p>When this command is executed, kas will checkout repositories, setup the build environment and then start a shell in the build environment. This can be used to manually run <b>bitbake</b> with custom command line options or to execute other commands such as <b>runqemu</b>. The <b>SHELL</b> environment variable is inherited from the calling environment and controls which shell is started.</p>
<p>For example, to start a shell in the build environment for the file <b>kas-project.yml</b> you could run:</p> 
<pre>kas shell kas-project.yml
</pre>
<p>Or to invoke qemu to test an image which has been built:</p> 
<pre>kas shell kas-project.yml -c 'runqemu'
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
<dt><b>-E=False<b>,</b><b> --preserve-env=False</b></b></dt> 
<dd>Keep current user environment block</dd> 
<dt><b>-k<b>,</b><b> --keep-config-unchanged</b></b></dt> 
<dd>Skip steps that change the configuration</dd> 
<dt><b>-c=''<b>,</b><b> --command=''</b></b></dt> 
<dd>Run command</dd>
</dl><h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
