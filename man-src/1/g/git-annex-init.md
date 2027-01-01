---
title: "git-annex-init(1)"
name: "git-annex-init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-init/"
description: "git-annex-init – initialize git-annex"
---

<p>git-annex-init – initialize git-annex</p> <h2>SYNOPSIS</h2>
<pre><code>git annex init [description]</code></pre><h2>DESCRIPTION</h2>
<p>Until a repository (or one of its remotes) has been initialized, git-annex will refuse to operate on it, to avoid accidentally using it in a repository that was not intended to have an annex.</p>
<p>It's useful, but not mandatory, to initialize each new clone of a repository with its own description. If you don't provide one, one will be generated using the username, hostname and the path.</p>
<p>If any special remotes were configured with autoenable=true, this will also attempt to enable them. See git-annex-initremote(1). To prevent that, re-enable a remote with &quot;autoenable=false&quot;, or mark it as dead (see git-annex-dead(1)).</p>
<p>This command is entirely safe, although usually pointless, to run inside an already initialized git-annex repository.</p>
<p>A top-level <b>.noannex</b> file will prevent git-annex init from being used in a repository. This is useful for repositories that have a policy reason not to use git-annex. The content of the file will be displayed to the user who tries to run git-annex init.</p>
<p>The annex.pre-init-command git configuration or pre-init-annex hook is run before initialization and can exit nonzero as well to prevent initialization, as well as doing other setup.</p> <h2>EXAMPLES</h2><p> # git annex add foo <br/> git-annex: First run: git-annex init <br/> # git annex init <br/> init ok <br/> # git annex add foo <br/> add foo ok</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version=N</b></dt> 
 
 
<dd>Force the repository to be initialized using a different annex.version than the current default.</dd> 
 
<dd>When the version given is not supported, but can be automatically upgraded to a newer version, it will use the newer version instead.</dd> 
<dt><b>--autoenable</b></dt> 
<dd>Only enable any special remotes that were configured with autoenable=true, do not otherwise initialize anything.</dd> 
<dt><b>--no-autoenable</b></dt> 
<dd>Do not enable special remotes that were configured with autoenable=true.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-describe(1)</p>
<p>git-annex-reinit(1)</p>
<p><a href="/docs/linux/man/1-git-init/">git-init</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
