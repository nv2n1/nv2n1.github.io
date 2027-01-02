---
title: "gbp-create-remote-repo(1)"
name: "gbp-create-remote-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-create-remote-repo/"
description: "gbp-create-remote-repo – Create a remote Git repository"
---

<p>gbp-create-remote-repo – Create a remote Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp create-remote-repo
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--remote-url-pattern= url-pattern] [--remote-name= name] [--template-dir= directory] [--remote-config= config] [--[no-]pristine-tar] [--debian-branch= branch_name] [--upstream-branch= branch_name] [--[no-]track] [--[no-]bare] [create | list]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp create-remote-repo</b> creates a repository at a remote location via ssh and pushes the local repository into it. It then sets up remote branch tracking so you can use <b>gbp pull</b> to update your repository from there.</p>
<p>Before performing any action on the remote location, it will print the remote URL and ask for confirmation.</p>
<p>Note: By default, the remote repositories are created in the collab-maint repository on git.debian.org.</p>
<p>When invoked with <b>list</b> it lists the available remote config templates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--remote-url-pattern</b>=<i>pattern</i></dt> 
<dd>Where to create the remote repository. The part <i>%(pkg)s</i> will be replaced by the package name.</dd> 
<dt><b>--remote-name</b>=<i>name</i></dt> 
<dd>What name git will use when referring to that repository, e.g. 'origin'.</dd> 
<dt><b>--template-dir</b>=<i>directory</i></dt> 
<dd>Template directory to pass to <b>git init</b> on the remote side. This can be used to customize the remote repository, e.g. to set up hooks.</dd> 
<dt><b>--remote-config</b>=<i>config</i></dt> 
<dd>Name of a config file section in <i>gbp.conf</i> that specifies the above parameters. See <b>gbp.conf</b>(5) manpage for details.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Whether to push the pristine tar branch.</dd> 
<dt><b>--[no-]track</b></dt> 
<dd>Whether to set up branch tracking for the debian, upstream and pristine-tar branches.</dd> 
<dt><b>--[no-]bare</b></dt> 
<dd>Whether the remote repository should be a bare repository (this is the default).</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-pull</b>(1), <b>gbp.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
