---
title: "kas-for-all-repos(1)"
name: "kas-for-all-repos"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-for-all-repos/"
description: "kas-for-all-repos – kas for-all-repos plugin"
---

<p>kas-for-all-repos – kas for-all-repos plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas for-all-repos [-h] [--skip STEP] [--force-checkout] [--update] [-E] [-k]
                  [config] command</code></pre><h2>DESCRIPTION</h2>
<p>Runs a specified command in all checked out repositories.</p>
<p>This plugin implements the <b>kas for-all-repos</b> command.</p>
<p>When this command is executed, kas will checkout the repositories listed in the chosen config file and then execute a specified command in each repository. It can be used to query the repository status, automate actions such as archiving the layers used in a build or to execute any other required commands.</p>
<p>For example, to print the commit hashes used by each repository used in the file <b>kas-project.yml</b> (assuming they are all git repositories) you could run:</p> 
<pre>kas for-all-repos kas-project.yml 'git rev-parse HEAD'
</pre>
<p>The environment for executing the command in each repository is extended to include the following variables:</p> <ul> <li><b>KAS_REPO_NAME</b>: The name of the current repository determined by either the name property or by the key used for this repo in the config file.</li> <li><b>KAS_REPO_PATH</b>: The path of the local directory where this repository is checked out, relative to the directory where <b>kas</b> is executed.</li> <li><b>KAS_REPO_URL</b>: The URL from which this repository was cloned, or an empty string if no remote URL was given in the config file.</li> <li><b>KAS_REPO_COMMIT</b>: The commit ID which was checked out for this repository, or an empty string if no commit was given in the config file.</li> <li><b>KAS_REPO_BRANCH</b>: The branch which was checked out for this repository, or an empty string if no branch was given in the config file.</li> <li><b>KAS_REPO_TAG</b>: The tag which was checked out for this repository, or an empty string if no tag was given in the config file.</li> <li><b>KAS_REPO_REFSPEC</b>: The refspec which was checked out for this repository, or an empty string if no refspec was given in the config file. This variable is obsolete and will be removed when support for refspec keys is removed as well. Migrate your repos to commit/branch and use the related variables instead.</li>
</ul>
<h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>config</b></dt> 
<dd>Config file(s), separated by colon. Using .config.yaml in KAS_WORK_DIR if none is specified.</dd> 
<dt><b>command</b></dt> 
<dd>Command to be executed as a string.</dd>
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
</dl><h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
