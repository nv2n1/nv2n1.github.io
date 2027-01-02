---
title: "schroot-faq(7)"
name: "schroot-faq"
section: "7"
letter: "s"
url: "/docs/linux/man/7-schroot-faq/"
description: "schroot – frequently asked questions"
---

<p>schroot – frequently asked questions</p> <h2>DESCRIPTION</h2>
<p>This manual page covers various frequently asked questions about configuration and usage of schroot.</p> <h2>CONFIGURATION</h2> <h3>Why is schroot overwriting configuration files in the chroot?</h3>
<p>By default, schroot copies over the system NSS databases (‘passwd’, ‘shadow’, ‘group’, ‘gshadow’, ‘services’, ‘protocols’, ‘networks’, and ‘hosts’, etc.) into the chroot. The reason for this is that the chroot environment is not a completely separate system, and it copying them over keeps them synchronised. However, this is not always desirable, particularly if installing a package in the chroot creates system users and groups which are not present on the host, since these will disappear next time the databases are copied over.</p>
<p>The suggested workaround here is to disable the copying. This may be achieved by setting the <i>setup.nssdatabases</i> key to be empty in <i>schroot.conf</i>. In prior schroot releases, this was done by commenting out the NSSDATABASES file for the chroot (<i>/etc/schroot/default/config</i> by default). The database list may also be customised by editing the file containing the database list (<i>/etc/schroot/default/nssdatabases</i> by default).</p>
<p>In the future, we will be working on a better scheme for keeping the host and chroot databases in sync which can merge entries rather than overwriting the entire database, which would preserve chroot-specific changes.</p> <h3>Should I use the plain or directory chroot type?</h3>
<p>These two chroot types are basically equivalent, since they are both just directories in the filesystem. plain is very simple and does not perform any setup tasks; the only reason you would want to use it is if you're upgrading from a program such as <b><a href="/docs/linux/man/1-dchroot/">dchroot</a>(1)</b> or <b><a href="/docs/linux/man/8-chroot/">chroot</a>(8)</b> which don't do anything other than running a command or shell in a directory. On the other hand, directory chroots do run setup scripts, which can mount additional filesystems and do other setup tasks.</p> <h2>ADVANCED CONFIGURATION</h2> <h3>What are snapshots and unions?</h3>
<p>Some chroot types support <i>cloning</i>. This means when you start a session, you get a <i>copy</i> of the chroot which lasts just for the lifetime of the session. This is useful when you want a temporary clean copy of a system for a single task, which is then automatically deleted when you're done with it. For example, the Debian package build dæmons run <b>sbuild</b>(1) to build Debian packages, and this program uses schroot to create a clean build environment for each package. Without snapshotting, the chroot would need to be reset to its initial state at the end of each build to make it ready for the next one, and any debris left over from package removals or earlier builds could interfere with the next build.</p>
<p>The most commonly-used snapshotting method is to use LVM snapshots (chroot type ‘lvm-snapshot’). In this case the chroot must exist on an LVM logical volume (LV); snapshots of an LV may then be made with <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8) during chroot session setup. However, these use up a lot of disk space. A newer method is to use Btrfs snapshots which use up much less disk space (chroot type ‘btrfs-snapshot’), and may be more reliable than LVM snapshots. Btrfs is however still experimental, but it is hoped that it will become the recommended method as it matures.</p>
<p>Unions are an alternative to snapshots. In this situation, instead of creating a copy of the chroot filesystem, we overlay a read-write temporary filesystem on top of the chroot filesystem so that any modifications are stored in the overlay, leaving the original chroot filesystem untouched. The Linux kernel has yet to integrate support for union filesystems such as aufs and unionfs, so LVM snapshots are still the recommended method at present.</p> <h2>USAGE</h2> <h3>Can I run a dæmons in a chroot?</h3>
<p>A common problem is trying to run a dæmon in a chroot, and finding that this doesn't work. Typically, the dæmon is killed shortly after it starts up.</p>
<p>When schroot runs, it begins a session, runs the specified command or shell, waits for the command or shell to exit, and then it ends the session. For a normal command or shell, this works just fine. However, dæmons normally start up by running in the background and detaching from the controlling terminal. They do this by forking twice and letting the parent processes exit. Unfortunately, this means schroot detects that the program exited (the dæmon is a orphaned grandchild of this process) and it then ends the session. Part of ending the session is killing all processes running inside the chroot, which means the dæmon is killed as the session ends.</p>
<p>In consequence, it's not possible to run a dæmon <i>directly</i> with schroot. You can however do it if you create a session with <i>--begin-session</i> and then run the dæmon with <i>--run-session</i>. It's your responsibility to end the session with <i>--end-session</i> when the dæmon has terminated or you no longer need it.</p> <h3>How do I manually cleaning up a broken session?</h3>
<p>Occasionally, it may be necessary to manually clean up sessions. If something changes on your system which causes the setup scripts to fail when ending a session, for example removal of a needed file or directory, it may not be possible for schroot to clean everything up automatically. For each of the session directories listed in the “<i>Session directories</i>” section in <b>schroot</b>(1), any files with the name of the session ID need deleting, and any directories with the name of the session ID need umounting (if there are any filesystems mounted under it), and then also removing.</p>
<p>For example, to remove a session named <i>my-session</i> by hand:</p>
<dl> 
<dt>•</dt> 
<dd>Remove the session configuration file <pre>% <b>rm /var/lib/schroot/session/my-session</b>↵
    </pre> </dd> 
<dt>•</dt> 
<dd>Check for mounted filesystems <pre>% <b>/usr/lib/aarch64-linux-gnu/schroot/schroot-listmounts -m \</b>
<b>  /var/run/schroot/mount/my-session</b>↵
    </pre> </dd> 
<dt>•</dt> 
<dd>Unmount any mounted filesystems</dd> 
<dt>•</dt> 
<dd>Remove <i>/var/run/schroot/mount/my-session</i></dd> 
<dt>•</dt> 
<dd>Repeat for the other directories such as <i>/var/lib/schroot/union/underlay</i>, <i>/var/lib/schroot/union/overlay</i> and <i>/var/lib/schroot/unpack</i></dd>
</dl>
<p><b>NOTE:</b> Do not remove any directories without checking if there are any filesystems mounted below them, since filesystems such as <i>/home</i> could still be bind mounted. Doing so could cause irretrievable data loss!</p> <h2>ADVANCED USAGE</h2> <h3>How do I use sessions?</h3>
<p>In normal use, running a command might look like this:</p>
<pre>% <b>schroot -c squeeze -- command</b>↵
</pre>
<p>which would run the command <i>command</i> in the <i>squeeze</i> chroot. While it's not apparent that a session is being used here, schroot is actually doing the following steps:</p>
<dl> 
<dt>•</dt> 
<dd>Creating a session using the <i>squeeze</i> chroot. This will be automatically given a unique name, such as <i>squeeze-57a69547-e014-4f5d-a98b-f4f35a005307</i>, though you don't usually need to know about this</dd> 
<dt>•</dt> 
<dd>Setup scripts are run to create the session chroot and configure it for you</dd> 
<dt>•</dt> 
<dd>The command <i>command</i> is run inside the session chroot</dd> 
<dt>•</dt> 
<dd>Setup scripts are run to clean up the session chroot</dd> 
<dt>•</dt> 
<dd>The session is deleted</dd>
</dl>
<p>Now, if you wanted to run more than one command, you could run a shell and run them interactively, or you could put them into shell script and run that instead. But you might want to do something in between, such as running arbitrary commands from a program or script where you don't know which commands to run in advance. You might also want to preseve the chroot state in between commands, where the normal automatic session creation would reset the state in between each command. This is what sessions are for: once created, the session is persistent and won't be automatically removed. With a session, you can run as many commands as you like, but you need to create and delete the session by hand since schroot can't know by itself when you're done with it unlike in the single command case above. This is quite easy:</p>
<pre>% <b>schroot --begin-session -c squeeze</b>↵
squeeze-57a69547-e014-4f5d-a98b-f4f35a005307
</pre>
<p>This created a new session based upon the <i>squeeze</i> chroot. The unique name for the session, the session ID, was printed to standard output, so we could also save it as a shell variable at the same time like so:</p>
<pre>% <b>SESSION=$(schroot --begin-session -c squeeze)</b>↵
% <b>echo $SESSION</b>↵
squeeze-57a69547-e014-4f5d-a98b-f4f35a005307
</pre>
<p>Now we have created the session and got the session ID, we can run commands in it using the session ID:</p>
<pre>% <b>schroot --run-session -c squeeze-57a69547-e014-4f5d-a98b-f4f35a005307 \</b>
<b>  -- command1</b>↵
</pre>
<p>or</p>
<pre>% <b>schroot --run-session -c &quot;$SESSION&quot; -- command1</b>↵
</pre>
<p>and then as many more commands as we like</p>
<pre>% <b>schroot --run-session -c &quot;$SESSION&quot; -- command2</b>↵
% <b>schroot --run-session -c &quot;$SESSION&quot; -- command3</b>↵
% <b>schroot --run-session -c &quot;$SESSION&quot; -- command4</b>↵
</pre>
<p>etc.</p>
<p>When we are done with the session, we can remove it with <i>--end-session</i>:</p>
<pre>% <b>schroot --end-session -c squeeze-57a69547-e014-4f5d-a98b-f4f35a005307</b>↵
</pre>
<p>or</p>
<pre>% <b>schroot --end-session -c &quot;$SESSION&quot;</b>↵
</pre>
<p>Since the automatically generated session names can be long and unwieldy, the <i>--session-name</i> option allows you to provide you own name:</p>

<pre>% <b>schroot --begin-session -c squeeze --session-name my-name</b>↵
my-name
</pre> <h2>CONTRIBUTING</h2> <h3>Getting help and getting involved</h3>
<p>The mailing list &lt;buildd-tools-devel@lists.alioth.debian.org&gt; is used for both user support and development discussion. The list may be subscribed to from the project website at https://alioth.debian.org/projects/buildd-tools/ or the Mailman list interface at http://lists.alioth.debian.org/mailman/listinfo/buildd-tools-devel.</p> <h3>Reporting bugs</h3>
<p>On Debian systems, bugs may be reported using the <b>reportbug</b>(1) tool, or alternatively by mailing &lt;submit@bugs.debian.org&gt; (see http://bugs.debian.org for details on how to do that).</p> <h3>Getting the latest sources</h3>
<p>schroot is maintained in the git version control system. You can get the latest sources from git://git.debian.org/git/buildd-tools/schroot.</p>
<pre>% <b>git clone git://git.debian.org/git/buildd-tools/schroot</b>↵
</pre>
<p>The master branch contains the current development release. Stable releases are found on branches, for example the 1.4 series of releases are on the schroot-1.4 branch.</p> <h2>AUTHORS</h2>
<p>Roger Leigh.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2012 Roger Leigh &lt;rleigh@codelibre.net&gt;</p>
<p><b>schroot</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dchroot/">dchroot</a></b>(1), <b>sbuild</b>(1), <b>schroot</b>(1), <b>schroot.conf</b>(5). <b>schroot-setup</b>(5),</p>
