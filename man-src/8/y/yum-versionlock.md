---
title: "yum-versionlock(8)"
name: "yum-versionlock"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yum-versionlock/"
description: "yum-versionlock – redirecting to DNF versionlock Plugin"
---

<p>yum-versionlock – redirecting to DNF versionlock Plugin</p> <h2>DESCRIPTION</h2>
<p><i>versionlock</i> is a plugin that takes a set of names and versions for packages and excludes all other versions of those packages. This allows you to protect packages from being updated by newer versions. Alternately, it accepts a specific package version to exclude from updates, e.g. for when it's necessary to skip a specific release of a package that has known issues.</p>
<p>The plugin provides a command <i>versionlock</i> which allows you to view and edit the list of locked packages easily.</p>
<p>The plugin will walk each line of the versionlock file, and parse out the name and version of the package. It will then exclude any package by that name that doesn't match one of the versions listed within the file. This is basically the same as using <i>dnf --exclude</i> for the package name itself (as you cannot exclude installed packages), but dnf will still see the versions you have installed/versionlocked as available so that <i>dnf reinstall</i> will still work, etc.</p>
<p>It can also work in the opposite way, like a fast exclude, by prefixing a '!' character to the version recorded in the lock list file. This specifically excludes a package that matches the version exactly.</p>
<p>Note the versionlock plugin does not apply any excludes in non-transactional operations like <i>repoquery</i>, <i>list</i>, <i>info</i>, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf versionlock [options] [add|exclude|list|delete|clear] [&lt;package-name-spec&gt;]</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;package-name-spec&gt;</b></b></dt> 
<dd>Package spec to lock or exclude.</dd>
</dl><h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>dnf versionlock add &lt;package-name-spec&gt;</b></b></dt> 
<dd>Add a versionlock for all available packages matching the spec. It means that only versions of packages represented by <b>&lt;package-name-spec&gt;</b> will be available for transaction operations. Each <b>&lt;package-name-spec&gt;</b> is converted to concrete NEVRAs which are used for locking. The NEVRAs to lock to are first searched among installed packages and then (if none is found) in all currently available packages. <p>Examples:</p> </dd>
</dl> 
<pre>Locking a package to the version installed:
    $ dnf repoquery --installed bash
    bash-0:5.0.7-1.fc30.x86_64
    $ dnf repoquery bash
    bash-0:5.0.2-1.fc30.i686
    bash-0:5.0.2-1.fc30.x86_64
    bash-0:5.0.7-1.fc30.i686
    bash-0:5.0.7-1.fc30.x86_64
    $ dnf versionlock add bash
    Adding versionlock on: bash-0:5.0.7-1.fc30.*
Locking not installed package to any of available versions:
    $ dnf repoquery --installed mutt
    $ dnf repoquery mutt
    mutt-5:1.11.4-1.fc30.x86_64
    mutt-5:1.12.1-3.fc30.x86_64
    $ dnf versionlock add mutt
    Adding versionlock on: mutt-5:1.11.4-1.fc30.*
    Adding versionlock on: mutt-5:1.12.1-3.fc30.*
</pre>
<p><b>Note:</b></p> <p>Be careful when adding specific versions</p><p>If you add a package specifying a version with <b>dnf versionlock mutt-5:1.11.4-1.fc30.x86_64</b> then, if you run <b>dnf versionlock add mutt</b> versionlock will not add <b>mutt-5:1.12.1-3.fc30.x86_64</b>.</p>
<dl> 
<dt><b><b>dnf versionlock exclude &lt;package-name-spec&gt;</b></b></dt> 
<dd>Add an exclude (within versionlock) for the available packages matching the spec. It means that packages represented by <b>&lt;package-name-spec&gt;</b> will be excluded from transaction operations.</dd> 
<dt><b><b>dnf versionlock list</b> or <b>dnf versionlock</b></b></dt> 
<dd>List the current versionlock entries.</dd> 
<dt><b><b>dnf versionlock delete &lt;package-name-spec&gt;</b></b></dt> 
<dd>Remove any matching versionlock entries.</dd> 
<dt><b><b>dnf versionlock clear</b></b></dt> 
<dd>Remove all versionlock entries.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--raw</b></b></dt> 
<dd>Do not resolve <b>&lt;package-name-spec&gt;</b> to NEVRAs to find specific version to lock to. Instead <b>&lt;package-name-spec&gt;</b> are used as they are. This enables locking to not yet available versions of the package. For example you may want to keep the <i>bash</i> package on major version 5 and consume any future updates as far as they keep the major version:</dd>
</dl> 
<pre>$ dnf versionlock add --raw 'bash-5.*'
Adding versionlock on: bash-5.*
</pre>
<h2>CONFIGURATION</h2>
<p><b>/etc/dnf/plugins/versionlock.conf</b></p>
<p>The minimal content of conf file should contain <b>main</b> sections with <b>enabled</b> and <b>locklist</b> parameters.</p> <dl> 
<dt><b><b>locklist</b></b></dt> 
<dd>This option is a string that points to the file which has the versionlock information in it. Note that the file has to exist (or the versionlock plugin will make dnf exit). However, it can be empty. <p>The file takes entries in the format of <b>&lt;package-name-spec&gt;</b> (optionally prefixed with '!' for excludes). See <i>Specifying packages</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> </dd>
</dl><h2>NOTES</h2>
<p>A specified package does not have to exist within the available cache of repository data to be considered valid for locking or exclusion. This is by design, to accommodate use cases such as a presently disabled repository. However, a package must exist in the repository cache when the <b>add</b> or <b>exclude</b> subcommands are invoked for it.</p> <h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
