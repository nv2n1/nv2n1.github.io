---
title: "git-pw(1)"
name: "git-pw"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw/"
description: "git-pw – git-pw is a tool for integrating Git with..."
---

<p>git-pw – git-pw is a tool for integrating Git with...</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>git-pw is a tool for integrating Git with Patchwork.</p>
<p> <br/> git-pw can interact with individual patches, complete patch series, and <br/> customized bundles. The three major subcommands are *patch*, *bundle*, <br/> and *series*.</p>
<p> <br/> The git-pw utility is a wrapper which makes REST calls to the Patchwork <br/> service. To use git-pw, you must set up your environment by configuring <br/> your Patchwork server URL and either an API token or a username and <br/> password. To configure the server URL, run::</p>
<p> <br/> git config pw.server http://pw.server.com/path/to/patchwork</p>
<p> <br/> To configure the token, run::</p>
<p> <br/> git config pw.token token</p>
<p> <br/> Alternatively, you can pass these options via command line parameters or <br/> environment variables.</p>
<p> <br/> For more information on any of the commands, simply pass ``--help`` to the <br/> appropriate command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Output more information about what's going on.</dd> 
<dt><b>--token</b> TOKEN</dt> 
<dd>Authentication token. Defaults to the value of 'git config pw.token'.</dd> 
<dt><b>--username</b> USERNAME</dt> 
<dd>Authentication username. Defaults to the value of 'git config pw.username'.</dd> 
<dt><b>--password</b> PASSWORD</dt> 
<dd>Authentication password. Defaults to the value of 'git config pw.password'.</dd> 
<dt><b>--server</b> SERVER</dt> 
<dd>Patchwork server address/hostname. Defaults to the value of 'git config pw.server'.</dd> 
<dt><b>--project</b> PROJECT</dt> 
<dd>Patchwork project. Defaults to the value of 'git config pw.project'.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>COMMANDS</h2>
<p><b>patch</b> <br/> Interact with patches. <br/> See <b>git-pw-patch(1)</b> for full documentation on the <b>patch</b> command.</p>
<p><b>series</b> <br/> Interact with series. <br/> See <b>git-pw-series(1)</b> for full documentation on the <b>series</b> command.</p>
<p><b>bundle</b> <br/> Interact with bundles. <br/> See <b>git-pw-bundle(1)</b> for full documentation on the <b>bundle</b> command.</p>
