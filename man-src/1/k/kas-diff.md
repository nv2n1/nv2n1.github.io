---
title: "kas-diff(1)"
name: "kas-diff"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-diff/"
description: "kas-diff – kas diff plugin"
---

<p>kas-diff – kas diff plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas diff [-h] [--skip STEP] [--force-checkout] [--update]
         [--format {json,text}] [--oneline] [--no-color] [--commit-only]
         [--content-only]
         config1 config2</code></pre><h2>DESCRIPTION</h2>
<p>Compare two kas configurations.</p>
<p>This plugin implements the <b>kas diff</b> command.</p>
<p>This plugin compares two kas configurations and outputs the differences. The diff includes both content differences in the configuration files and repository differences if commit IDs or tags have changed.</p>
<p>Additionally, you can use the <b>--format json</b> option to output the diff in JSON format.</p>
<p><b>Note:</b></p> <p>The text output of the plugin should not considered to be stable. If stable output is needed, use a machine readable format like json.</p><h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>config1</b></dt> 
<dd>The first config file to be compared.</dd> 
<dt><b>config2</b></dt> 
<dd>The second config file to be compared.</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>--skip=[]</b></dt> 
<dd>Skip build steps. To skip more than one step, use this argument multiple times. <p>Possible choices: setup_dir, setup_home, make_non_interactive, init_setup_repos, repo_setup_loop, finish_setup_repos, repos_checkout, repos_apply_patches, setup_environ, write_bbconfig</p> </dd> 
<dt><b>--force-checkout=False</b></dt> 
<dd>Always checkout the desired commit/branch/tag of each repository, discarding any local changes</dd> 
<dt><b>--update=False</b></dt> 
<dd>Pull new upstream changes to the desired branch even if it is already checked out locally</dd> 
<dt><b>--format='text'</b></dt> 
<dd>Diff output format (default: text) <p>Possible choices: json, text</p> </dd> 
<dt><b>--oneline=False</b></dt> 
<dd>Use git oneline output for differing commits.</dd> 
<dt><b>--no-color=False</b></dt> 
<dd>Disable colored highlighting of diffs.</dd> 
<dt><b>--commit-only=False</b></dt> 
<dd>This will not display the differences in the kas configurations; it will only list commits resulting from different repository revisions.</dd> 
<dt><b>--content-only=False</b></dt> 
<dd>This will only display the differences in the kas configurations and will not include repository differences.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas-project-config(1)</b>, <b>kas-checkout(1)</b>, <b>kas-lock(1)</b>, <b>kas-build(1)</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
