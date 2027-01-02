---
title: "kas-dump(1)"
name: "kas-dump"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-dump/"
description: "kas-dump – kas dump plugin"
---

<p>kas-dump – kas dump plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas dump [-h] [--skip STEP] [--force-checkout] [--update] [--indent INDENT]
         [--sort] [--format {yaml,json}] [--resolve-refs] [--resolve-local]
         [--resolve-env | --lock]
         [config]</code></pre><h2>DESCRIPTION</h2>
<p>Expand and dump the final config to stdout. when resolving branches, this is done before patches are applied.</p>
<p>This plugin implements the <b>kas dump</b> command.</p>
<p>When this command is executed in default mode, kas will parse all referenced config files, expand includes and print a flattened yaml version of the configuration to stdout. This config is semantically identical to the input, but does not include any references to other configuration files. The output of this command can be used to further analyze the build configuration.</p>
<p>When running with <b>--lock</b>, a locking spec is created which only contains the exact commit of each repository. This can be used to pin the commit of floating branches and tags, while still keeping an easy update path. For details on the locking support, see <b>kas.plugins.lock</b>.</p>
<p><b>Note:</b></p> <p>The options to create and update lock files have been moved to the lock plugin.</p><p>When running with <b>--resolve-local</b>, VCS tracking information of the root repo (the one with the kas-project.yml) is added to the output. The generated file can be used as single input to kas to reproduce the build environment. If the root repo is not under version control or contains uncommitted changes, a warning is emitted.</p>
<p>Please note:</p> <ul> <li>the dumped config is semantically identical but not bit-by-bit identical</li> <li>all referenced repositories are checked out to resolve cross-repo configs</li> <li>all branches are resolved before patches are applied</li> <li>the ordering of the keys is kept unless <b>--sort</b> is used. If you intend to store the flattened configs for comparison, it is recommended to sort the keys.</li>
</ul><p>For example, to get a single config representing the final build config of <b>kas-project.yml:target-override.yml</b> you could run:</p> 
<pre>kas dump kas-project.yml:target-override.yml &gt; kas-project-expanded.yml
</pre>
<p>The generated config can be used as input for kas:</p> 
<pre>kas build kas-project-expanded.yml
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
<dt><b>--indent=2</b></dt> 
<dd>Line indent (# of spaces, default: 2)</dd> 
<dt><b>--sort=False</b></dt> 
<dd>Alphanumerically sort keys in output</dd> 
<dt><b>--format='yaml'</b></dt> 
<dd>Output format (default: yaml) <p>Possible choices: yaml, json</p> </dd> 
<dt><b>--resolve-refs=False</b></dt> 
<dd>Replace floating refs with exact SHAs. Overrides are removed</dd> 
<dt><b>--resolve-local=False</b></dt> 
<dd>Add tracking information of root repo</dd> 
<dt><b>--resolve-env=False</b></dt> 
<dd>Set env defaults to captured env value</dd> 
<dt><b>--lock=False</b></dt> 
<dd>Create lockfile with exact SHAs</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-project-config(1)</b>, <b>kas-checkout(1)</b>, <b>kas-lock(1)</b>, <b>kas-build(1)</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
