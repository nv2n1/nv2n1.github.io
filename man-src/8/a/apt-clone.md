---
title: "apt-clone(8)"
name: "apt-clone"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-clone/"
description: "apt-clone – manual page for apt-clone 0.2"
---

<p>apt-clone – manual page for apt-clone 0.2</p> <h2>DESCRIPTION</h2>
<p>usage: apt-clone [-h] [--debug] {info,clone,restore,restore-new-distro} ...</p>
<p>Clone/restore package info of a debian based system or chroot environment.</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message for apt-clone. Alternatively --help will output command specific help for any of the {info,clone,restore,restore-new-distro} commands.</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug output</dd>
</dl> <h3>Commands:</h3>
<dl> 
 
<dd>{info,clone,restore,restore-new-distro}</dd>
</dl>
<dl> 
<dt>info</dt> 
<dd>Show info about a apt-clone archive.</dd> 
<dt>clone</dt> 
<dd>Create a clone-file into &lt;destination&gt;. A alternative source dir can be specified with <b>--source</b>.</dd> 
<dt>restore</dt> 
<dd>Restore a clone file from &lt;source&gt;. A alternative destination can be given with <b>--destination</b>.</dd> 
<dt>restore-new-distro</dt> 
<dd>Restore a clone file from &lt;source&gt; to &lt;destination&gt; and try upgrading along the way. this can be used so that the current release is cloned, a new install is done and then the old clone is installed.</dd>
</dl>
