---
title: "cpsv(8)"
name: "cpsv"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cpsv/"
description: "cpsv – utility to install and manage runit services"
---

<p>cpsv – utility to install and manage runit services</p> <h2>SYNOPSIS</h2>
<pre><code>cpsv [-f] a &lt;service-directory&gt; [ &lt;service-directory2&gt; ...]
cpsv p &lt;service-directory&gt; [ &lt;service-name&gt; ]
cpsv d &lt;service-directory&gt; [ &lt;service-name&gt; ]
cpsv [-f] s
cpsv l
cpsv i</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>cpsv a</b> or <b>cpsv s</b> to install runscripts from CPSV_SOURCE to CPSV_DEST. <br/> Use <b>cpsv d</b> to inspect runscripts that are already installed in CPSV_DEST. <br/> Use <b>cpsv p</b> to create a named instance from a template, to rename a service or to maintain a partially modified version of a service; templates are installed in CPSV_SOURCE and instances are created in CPSV_DEST. <br/> In a Debian system, by default, CPSV_SOURCE is <i>/usr/share/runit/sv.current</i> and CPSV_DEST is <i>/etc/sv</i>. Debian packages install runscripts in <i>/usr/share/runit/sv</i> and a runitme copy of each relevant service is maintained at <i>/usr/share/runit/sv.current</i>. <br/> When a package installs a runscript in <i>/usr/share/runit/sv/</i>, <i>/etc/sv/</i> is used to store instances or locally modified copy of that service.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>a</b></dt> 
<dd>Copy <i>&lt;service&gt;</i> from CPSV_SOURCE into CPSV_DEST, then create symlinks as when the <i>p</i> command is used; more than one <i>&lt;service&gt;</i> name can be given with this command and each <i>&lt;service&gt;</i> directory must exists in CPSV_SOURCE. <br/> If <i>&lt;service&gt;</i> already exists in CPSV_DEST, cpsv prints a warning, the cp invocation is skipped and the return code is increased by one. The <i>-f</i> option can be used to change this behaviour.  </dd> 
<dt><b>p</b></dt> 
<dd>Create <i>&lt;CPSV_DEST/service-name&gt;</i> if it does not exists, then populate it with directories and symlinks to <i>&lt;CPSV_SOURCE/service-directory&gt;</i>; <i>&lt;service-directory&gt;</i> must already exist in CPSV_SOURCE; if <i>&lt;service-name&gt;</i> is omitted, <i>&lt;service-directory&gt;</i> is used instead. When <i>&lt;cpsv p&gt;</i> is invoked without root privileges, the <i>&lt;@user&gt;</i> suffix in <i>&lt;service-name&gt;</i>, if any, is stripped. <br/> <i>&lt;run</i>,<i>check</i>,<i>finish</i>,<i>xchopts</i>,<i>control</i>,<i>.meta</i>,<i>env&gt;</i> and <i>&lt;log/run&gt;</i> are created in <i>&lt;CPSV_DEST/service-name&gt;</i> as symlinks to their conterpart in <i>&lt;CPSV_SOURCE/service-directory&gt;</i>. If a <i>&lt;CPSV_DEST/service-name/.meta/finish&gt;</i> file exists, and a <i>&lt;CPSV_DEST/service-name/finish&gt;</i> file or symlink is not found, cpsv creates a symlink to <i>/lib/runit/finish-exec.</i> If a <i>&lt;CPSV_DEST/service-name/supervise&gt;</i> symlink or directory is not found, cpsv creates one. <br/> If <i>&lt;CPSV_SOURCE/service-directory/log&gt;</i> is found, <i>&lt;CPSV_DEST/service-name/log&gt;</i> directory is created; <br/> When a <i>&lt;CPSV_DEST/service-name&gt;/log</i> directory exists: if <i>&lt;service-name&gt;/log/supervise</i> link or directory is not found, cpsv creates one; if <i>&lt;CPSV_SOURCE/service-directory/log/run</i> is found, cpsv creates a <i>&lt;CPSV_DEST/service-name&gt;/log/run</i> symlink to it; otherwise the symlink points to <i>/etc/sv/svlogd/run.</i> <br/> Files or directories already found in <i>&lt;CPSV_DEST/service-name&gt;</i> are skipped; targets of existing symlinks are not updated.  </dd> 
<dt><b>d</b></dt> 
<dd>Print the diff between the <i>&lt;service-directory&gt;</i> in CPSV_SOURCE and the <i>&lt;service-name&gt;</i> in CPSV_DEST, then return diff's exit status. <i>&lt;service-directory&gt;</i> must exists in CPSV_SOURCE. If <i>&lt;service-name&gt;</i> is omitted, <i>&lt;service-directory&gt;</i> is used instead. <i>Supervise</i> , <i>conf</i> and <i>wtime</i> are excluded from the diff.  </dd> 
<dt><b>s</b></dt> 
<dd>Sync CPSV_DEST with CPSV_SOURCE; for each <i>&lt;service&gt;</i> directory in CPSV_SOURCE <b>cpsv</b> will search the system for a systemd or sysv service file with the same name: when it finds one it copies the <i>&lt;service&gt;</i> directory as when the <i>a</i> command is given and goes to the next directory; else <b>cpsv</b> looks for the path written in a <i>&lt;service&gt;/.meta/bin</i> file, and if such path exists in the system then it copies the <i>&lt;service&gt;</i> directory as when the <i>a</i> command is given; otherwise it goes to the next directory.  </dd> 
<dt><b>l</b></dt> 
<dd>List installed services in CPSV_DEST; the name of each <i>&lt;service&gt;</i> that would be copied with the <i>s</i> command is printed, preceded with character surronded by square brakets; <br/> [a]: <i>&lt;service&gt;;</i> <br/> exists in CPSV_SOURCE but not in CPSV_DEST <br/> [i]: <i>&lt;service&gt;;</i> <br/> exists both in CPSV_SOURCE and CPSV_DEST, the copy in CPSV_DEST is identical <br/> to the one created with the <i>a</i> command <br/> [l]: <i>&lt;service&gt;;</i> <br/> exists both in CPSV_SOURCE and CPSV_DEST, the copy in CPSV_DEST is different <br/> from the one created with the <i>a</i> command  </dd> 
<dt><b>i</b></dt> 
<dd>Install directories and symlinks needed by runit: targets of existing symlinks are never updated this way. <br/> When run without root privileges, the following directories amd symlinks are installed inside <i>&lt;/home/$user/</i>:&gt; <br/> <i>.runit/sv</i> <br/> <i>.runit/log</i> <br/> <i>.runit/supervise</i> <br/> <i>.runit/runsvdir/default</i> <br/> <i>.runit/runsvdir/headless</i> <br/> <i>.service</i>-&gt;<i>.runit/runsvdir/current</i> <br/> <i>.runit/runsvdir/current</i>-&gt;<i>.runit/runsvdir/default</i> <br/> If <i>&lt;/home/$user/&gt;</i> directory is not found in the system, cpsv returns 0 immediately. <br/> When run with root privileges, the following directories amd symlinks are installed: <br/> <i>/etc/sv</i> <br/> <i>/etc/runit/runsvdir/default</i> <br/> <i>/usr/share/runit/sv</i> <br/> <i>/usr/share/runit/sv.now</i> <br/> <i>/etc/runit/runsvdir/current</i>-&gt;<i>/etc/runit/runsvdir/default</i> <br/> <i>/etc/service</i>-&gt;<i>/etc/runit/runsvdir/current</i> <br/> <i>/usr/share/runit/sv.current</i>-&gt;<i>/usr/share/runit/sv.now</i> <br/> <i>/usr/share/runit/sv.src</i>-&gt;<i>/usr/share/runit/sv</i>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Overwrite <i>&lt;service&gt;</i> files in CPSV_DEST with <i>&lt;service&gt;</i> files in CPSV_SOURCE, no backup is provided. When a <i>&lt;service&gt;/log</i> directory exists, the <i>&lt;service&gt;/log/run</i> file or symlink is replaced with the default one that is created with the <i>p</i> command; <i>supervise</i> directories or symlinks are never overwritten or replaced this way.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CPSV_DEST</b></dt> 
<dd>The environment variable $CPSV_DEST overrides the default directory where services are copied. If omitted or empty, the default is set to <i>/etc/sv</i> when <i>cpsv</i> is run with root privileges, and <i>~/.runit/sv</i> when <i>cpsv</i> is run without root privileges.</dd> 
<dt><b>CPSV_SOURCE</b></dt> 
<dd>The environment variable $CPSV_SOURCE overrides the default directory from where services are copied. If omitted or empty, the default is set to <i>/usr/share/runit/sv.current</i>. By changing the target of the <i>/usr/share/runit/sv.current</i> symlink it is possible to permanently override CPSV_SOURCE to use a local colletion of runscripts.  </dd>
</dl> <h2>FILES</h2><p> /etc/sv <br/> /usr/share/runit/sv.current <br/> ~/.runit/sv</p>
 <h2>AUTHOR</h2>
<p>Lorenzo Puliti &lt;plorenzo@disroot.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>update-service</b>(8)</p>
