---
title: "kas-build(1)"
name: "kas-build"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-build/"
description: "kas-build – kas build plugin"
---

<p>kas-build – kas build plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas build [-h] [--skip STEP] [--force-checkout] [--update] [-k]
          [--target TARGET] [-c TASK] [--provenance {true,mode=min,mode=max}]
          [config] [extra_bitbake_args ...]</code></pre><h2>DESCRIPTION</h2>
<p>Checks out all necessary repositories and builds using bitbake as specified in the configuration file.</p>
<p>This plugin implements the <b>kas build</b> command.</p>
<p>When this command is executed, kas will checkout repositories, setup the build environment and then invoke bitbake to build the targets selected in the chosen config file.</p>
<p>When running with <b>--provenance &lt;true|mode=...&gt;</b> kas will generate an provenance attestation for the build. The attestation will be stored in <b>attestation/kas-build.provenance.json</b> in the build directory. For details about provenance, see the build attestation chapter.</p>
<p><b>Note:</b></p> <p>In provenance mode, the command returns with a non-zero exit code in case no artifact is found for at least one entry.</p><h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>config</b></dt> 
<dd>Config file(s), separated by colon. Using .config.yaml in KAS_WORK_DIR if none is specified.</dd> 
<dt><b>extra_bitbake_args</b></dt> 
<dd>Extra arguments to pass to bitbake (typically requires separation via '--')</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>--skip=[]</b></dt> 
<dd>Skip build steps. To skip more than one step, use this argument multiple times. <p>Possible choices: setup_dir, setup_home, make_non_interactive, init_setup_repos, repo_setup_loop, finish_setup_repos, repos_checkout, repos_apply_patches, setup_environ, write_bbconfig</p> </dd> 
<dt><b>--force-checkout=False</b></dt> 
<dd>Always checkout the desired commit/branch/tag of each repository, discarding any local changes</dd> 
<dt><b>--update=False</b></dt> 
<dd>Pull new upstream changes to the desired branch even if it is already checked out locally</dd> 
<dt><b>-k<b>,</b><b> --keep-config-unchanged</b></b></dt> 
<dd>Skip steps that change the configuration</dd> 
<dt><b>--target</b></dt> 
<dd>Select target to build</dd> 
<dt><b>-c<b>,</b><b> --cmd</b><b>,</b><b> --task</b></b></dt> 
<dd>Select which task should be executed</dd> 
<dt><b>--provenance</b></dt> 
<dd>Enable provenance attestation generation <p>Possible choices: true, mode=min, mode=max</p> </dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-build-attestation(1)</b>,</p> <h3>KAS</h3>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
