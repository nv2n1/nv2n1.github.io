---
title: "runmirrors.conf(5)"
name: "runmirrors-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-runmirrors-conf/"
description: "runmirrors.conf – Configuration for runmirrors"
---

<p>runmirrors.conf – Configuration for runmirrors</p> <h2>DESCRIPTION</h2>
<p><b>ftpsync</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>MAILTO</b></dt> 
<dd>The script can send logs (or error messages) to a mail address. If this is unset it will default to the current user.</dd>
</dl> <p>Default: <b>$LOGNAME</b></p> <dl> 
<dt><b>KEYFILE</b></dt> 
<dd>Which ssh key to use?</dd>
</dl> <p>Default: <b>~/.ssh/pushmirror</b></p> <h3>Log options</h3>
<dl> 
<dt><b>LOGDIR</b></dt> 
<dd>In which directory should logfiles end up.</dd>
</dl> <p>Default: <b>~/.local/log/ftpsync</b> in the package, <b>${BASEDIR}/log</b> otherwise</p> <dl> 
<dt><b>LOG</b></dt> 
<dd>Name of our own logfile.</dd>
</dl> <p>Note that ${NAME} is set by the ftpsync script depending on the way it is called. See README for a description of the multi-archive capability and better always include ${NAME} in this path.</p>
<p>Default: <b></b><b><i>L</i></b><b></b><b><i>O</i></b><b></b><b><i>G</i></b><b></b><b><i>D</i></b><b></b><b><i>I</i></b><b></b><b><i>R</i></b><b>/{NAME}.log</b></p> <dl> 
<dt><b>LOGROTATE</b></dt> 
<dd>We do create a logfile for every run. To save space we rotate them, this defines how many we keep</dd>
</dl> <p>Default: <b>14</b></p> <h3>Other options</h3>
<dl> 
<dt><b>LOCKDIR</b></dt> 
<dd>Our lockfile directory.</dd>
</dl> <p>Default: <b>~/.local/lock/ftpsync</b> in the package, <b>${BASEDIR}/locks</b> otherwise</p> <dl> 
<dt><b>MIRRORS</b></dt> 
<dd>Our mirrorfile</dd>
</dl> <p>Default: <b></b><b><i>C</i></b><b></b><b><i>O</i></b><b></b><b><i>N</i></b><b></b><b><i>F</i></b><b></b><b><i>D</i></b><b></b><b><i>I</i></b><b></b><b><i>R</i></b><b>/{NAME}.mirror</b></p> <dl> 
<dt><b>SSH_OPTS</b></dt> 
<dd>Extra ssh options we might want. <i>hostwide</i>. By default, ignore ssh key change of leafs</dd>
</dl> <p>Default <b>“-o StrictHostKeyChecking=no”</b></p> <dl> 
<dt><b>PUSHARCHIVE</b></dt> 
<dd>Whats our archive name? We will also tell our leafs about it This is usually empty, but if we are called as “runmirrors bpo” it will default to bpo. This way one runmirrors script can serve multiple archives, similar to what ftpsync does.</dd> 
<dt><b>PUSHDELAY</b></dt> 
<dd>How long to wait for mirrors to do stage1 if we have multi-stage syncing</dd>
</dl> <p>Default: <b>600</b></p> <h3>Hooks</h3>
<p>Hook scripts can be run at various places.</p>
<dl> 
<dt><b>HOOK1</b></dt> 
<dd>After reading config, before doing the first real action.</dd> 
<dt><b>HOOK2</b></dt> 
<dd>Between two hosts to push.</dd> 
<dt><b>HOOK3</b></dt> 
<dd>When everything is done.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>runmirrors</b>(1)</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>
