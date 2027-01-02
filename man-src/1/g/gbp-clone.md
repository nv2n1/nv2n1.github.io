---
title: "gbp-clone(1)"
name: "gbp-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-clone/"
description: "gbp-clone – Clone a Git repository from a remote and set up the necessary branch tracking"
---

<p>gbp-clone – Clone a Git repository from a remote and set up the necessary branch tracking</p> <h2>SYNOPSIS</h2>
<pre><code>gbp clone
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--all] [--[no-]pristine-tar] [--debian-branch= branch_name] [--upstream-branch= branch_name] [--depth= depth] [--reference= repository] [--postclone= COMMAND] [--[no-]hooks] [--defuse-gitattributes= [auto|on|off]] [--repo-user= [GIT|DEBIAN]] [--repo-email= [GIT|DEBIAN]] [--[no-]aliases] [--[no-]add-upstream-vcs] repository [directory]</code></pre><h2>DESCRIPTION</h2>
<p>Unlike a regular <b>git clone</b>, the <b>gbp clone</b> will parse the <i>debian/gbp.conf</i> options and clone the remote repository with correct branches tracked.</p>
<p>Likewise, it is recommended to use <b>gbp pull</b> and <b>gbp push</b> to later update the repository as it will spare from having to run <b>git pull</b> and <b>git push</b> multiple times or with lengthy arguments to sync each tracked branch.</p> <h2>OPTIONS</h2>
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
<dt><b>--all</b></dt> 
<dd>Track all branches, not only <i>debian</i> and <i>upstream</i>.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--depth</b>=<i>depth</i></dt> 
<dd>Git history depth, for creating shallow git clones.</dd> 
<dt><b>--reference</b>=<i>repository</i></dt> 
<dd>Local repository to use as alternate instead of re-copying data from remote repository.</dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Track pristine tar branch.</dd> 
<dt><b>--[no-]hooks</b></dt> 
<dd>Enable running hooks.</dd> 
<dt><b>--postclone=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after cloning the source from the remote. <p>Exported environment variables are: <b>GBP_GIT_DIR</b> (the repository the package is being built from).</p> <p>Note that if you clone a repository that contains a hook configuration in <i>debian/gbp.conf</i> this hook will not be run automatically to prevent execution of untrusted code.</p> </dd> 
<dt><b>--defuse-gitattributes=</b><b>[auto|on|off]</b></dt> 
<dd>Disable Git attributes that may interfere with building packages. Works by updating <i>.git/info/attributes</i> to override attributes in the upstream sources which may cause files to be transformed on checkout. More specifically, a new macro attribute is defined, [attr]dgit-defuse-attrs, which is then applied to <i>*</i> together with export-subst and export-ignore. This is done to be compatible with <b>dgit</b> and <b>git-deborig</b> which disable Git attributes this way. <p>If set to <i>auto</i>, first check whether there are any <i>.gitattributes</i> files in the upstream source, and act only if there are some. If set to <i>on</i>, unconditionally there are some. If set to <i>off</i>, does nothing.</p> </dd> 
<dt><b>--repo-email=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBEMAIL</b> environment variable to set the user.email Git configuration otherwise use Git's defaults.</dd> 
<dt><b>--repo-user=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBFULLNAME</b> environment variable to set the user.name Git configuration otherwise use Git's defaults.</dd> 
<dt><b>--[no-]aliases</b></dt> 
<dd>Whether to expand gbp specific aliases for remote repos like salsa:.</dd> 
<dt><b>--[no-]add-upstream-vcs</b></dt> 
<dd>Whether to add the upstream git repository as additional remote. The repository url is read from the &quot;Repository&quot; field in <i>debian/upstream/metadata</i>.</dd> 
<dt><i>repository</i></dt> 
<dd>The (possibly remote) repository to clone from. This is usually a Git URL but some shortcuts are supported (see below).</dd> 
<dt><i>directory</i></dt> 
<dd>The directory to clone to.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Clone the Debian packaging repository and the upstream repository in one go:</p>

<pre><b>gbp clone</b> -add-upstream-vcs vcs-git:entr</pre>
<p>The branches, tags and pristine-tar will be automatically setup correctly following the contents of debian/gbp.conf in the package, and there will be an additional git remote with the name <i>upstreamvcs</i> that points to the upstream Entr repository on GitHub.</p>
<p>A parameter on the command line would override anything in the debian/gbp.conf file. For example, clone a repository and setup a tracking branch for pristine-tar as well:</p>

<pre><b>gbp clone</b> --pristine-tar git://honk.sigxcpu.org/git/git-buildpackage.git</pre>
<p>Clone from the <i>Git-Vcs</i> URL of a package:</p>

<pre><b>gbp clone</b> vcs-git:libvirt</pre>
<p>Clone a repository from Salsa (Debian's code hosting):</p>

<pre><b>gbp clone</b> salsa:agx/git-buildpackage</pre>
<p>Clone from a GitHub repository:</p>

<pre><b>gbp clone</b> github:agx/git-buildpackage</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-pull</b>(1), <b>gbp-setup-gitattributes</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
