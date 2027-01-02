---
title: "ui-auto-release-multi(1)"
name: "ui-auto-release-multi"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-release-multi/"
description: "ui-auto-release-multi – a tool from the ui-auto tool box."
---

<p>ui-auto-release-multi – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-release-multi -H&quot;. This is just a copy for convenience: Wrapper around ui-auto-release to run for multiple projects.</p>
<p> <br/> Setup cook book: <br/> (1) On initial setup, run once to get the config dir: <br/> ui-auto-release-multi -n -s dontcare. <br/> (2) Add a suite: mkdir CONFFDIR/mysuite.d <br/> (3) Add a project: touch CONFFDIR/mysuite.d/10_myproject.conf <br/> (4) Run once again using -n: ui-auto-release-multi -n -s mysuite</p>
<p> <br/> The last step will show you what we are actually doing, and what <br/> config files are sourced. In each sourced file, you may set the <br/> special variables UAR_ARGS_ALL and UAR_ARGS -- both will be used <br/> as arguments for the ui-auto-release call. Use UAR_ARGS_ALL in <br/> global or per-suite config file, and set UAR_ARGS to special <br/> project valuse in project config files. Continue configuring <br/> your suite and check by running with -n until satisfied.</p>
<p>Usage: ui-auto-release-multi [-h|-H] -c arg -s arg -n</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -c arg: Config directory. ['&lt;user-home&gt;/.ui-auto-release-multi'] <br/> -s arg: Select series to run. <br/> -n : Don't actually run ui-auto-release, just show what we would do.</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>
