---
title: "dnf5-installroot(7)"
name: "dnf5-installroot"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-installroot/"
description: "dnf5-installroot – Installroot Parameter"
---

<p>dnf5-installroot – Installroot Parameter</p> <h2>DESCRIPTION</h2>
<p>The <b>--installroot</b> parameter is used to specify an alternative installroot, relative to where all packages will be installed. Think of it like doing <b>chroot &lt;root&gt; dnf</b>, except using <b>--installroot</b> allows <b>DNF5</b> to work before the chroot is created.</p>
<p><i>cachedir</i>, <i>system_cachedir</i>, <i>log</i> files, <i>releasever</i>, and <i>gpgkey</i> are taken from or stored in the installroot. OpenPGP keys are imported into the installroot from a path relative to the host which can be specified in the repository section of configuration files.</p>
<p><i>configuration</i> file, <i>reposdir</i>, and <i>vars</i> are taken from inside the installroot, unless the command-line argument <b>--use-host-config</b> is passed, in which case the configuration and environment from the host system will be used.</p>
<p>Note: When a path is specified within a command line argument (<b>--config=CONFIG_FILE_PATH</b> in case of <i>configuration</i> file, <b>--setopt=reposdir=/path/to/repodir</b> for <i>reposdir</i>, <b>--setopt=cachedir=/path/to/cachedir</b> for <i>cachedir</i>, <b>--setopt=system_cachedir=/path/to/system_cachedir</b> for <i>system_cachedir</i>, <b>--setopt=logdir=/path/to/logdir</b> for <i>logdir</i>, or <b>--setopt=varsdir=/paths/to/varsdir</b> for <i>vars</i>), then this path is always relative to the host with no exceptions. <i>pluginpath</i> and <i>pluginconfpath</i> are relative to the host.</p>
<p>Note: You may also want to use the command-line option <b>--releasever=RELEASEVER</b> when creating the installroot, otherwise the $releasever value is taken from the rpmdb within the installroot (and thus it is empty at the time of creation and the transaction will fail). If <b>--use-host-config</b> is used, the releasever will be detected from the host (/) system. The new installroot path at the time of creation does not contain the repository, releasever and dnf.conf files.</p>
<p>On a modular system you may also want to use the <b>--setopt=module_platform_id=&lt;module_platform_name:stream&gt;</b> command-line option when creating the installroot, otherwise the <b>module_platform_id</b> value will be taken from the <b>/etc/os-release</b> file within the installroot (and thus it will be empty at the time of creation, the modular dependency could be unsatisfied and modules content could be excluded).</p> <h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 --installroot=INSTALLROOT --releasever=RELEASEVER install system-release</b></b></dt> 
<dd>Permanently sets the <b>releasever</b> of the system in the <b>INSTALLROOT</b> directory to <b>RELEASEVER</b>.</dd> 
<dt><b><b>dnf5 --installroot=INSTALLROOT --setopt=reposdir=PATH --config /path/dnf.conf upgrade</b></b></dt> 
<dd>Upgrades packages inside the installroot from a repository described by <b>--setopt</b> using configuration from <b>/path/dnf.conf</b>.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
