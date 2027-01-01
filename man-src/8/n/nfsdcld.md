---
title: "nfsdcld(8)"
name: "nfsdcld"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsdcld/"
description: "nfsdcld – NFSv4 Client Tracking Daemon"
---

<p>nfsdcld – NFSv4 Client Tracking Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>nfsdcld [-d] [-F] [-p path] [-s stable storage dir]</code></pre><h2>DESCRIPTION</h2>
<p>nfsdcld is the NFSv4 client tracking daemon. It is not necessary to run this daemon on machines that are not acting as NFSv4 servers.</p>
<p>When a network partition is combined with a server reboot, there are edge conditions that can cause the server to grant lock reclaims when other clients have taken conflicting locks in the interim. A more detailed explanation of this issue is described in RFC 3530, section 8.6.3.</p>
<p>In order to prevent these problems, the server must track a small amount of per-client information on stable storage. This daemon provides the userspace piece of that functionality.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debug level logging.</dd> 
<dt><b>-F</b>, <b>--foreground</b></dt> 
<dd>Runs the daemon in the foreground and prints all output to stderr</dd> 
<dt><b>-p</b> <i>path</i>, <b>--pipefsdir</b>=<i>path</i></dt> 
<dd>Location of the rpc_pipefs filesystem. The default value is <i>/var/lib/nfs/rpc_pipefs</i>.</dd> 
<dt><b>-s</b> <i>storage_dir</i>, <b>--storagedir</b>=<i>storage_dir</i></dt> 
<dd>Directory where stable storage information should be kept. The default value is <i>/var/lib/nfs/nfsdcld</i>.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The following values are recognized in the <b>[nfsdcld]</b> section of the <i>/etc/nfs.conf</i> configuration file:</p>
<dl> 
<dt><b>storagedir</b></dt> 
<dd>Equivalent to <b>-s</b>/<b>--storagedir</b>.</dd> 
<dt><b>debug</b></dt> 
<dd>Setting &quot;debug = 1&quot; is equivalent to <b>-d</b>/<b>--debug</b>.</dd>
</dl>
<p>In addition, the following value is recognized from the <b>[general]</b> section:</p>
<dl> 
<dt><b>pipefs-directory</b></dt> 
<dd>Equivalent to <b>-p</b>/<b>--pipefsdir</b>.</dd>
</dl> <h2>NOTES</h2>
<p>The Linux kernel NFSv4 server has historically tracked this information on stable storage by manipulating information on the filesystem directly, in the directory to which <i>/proc/fs/nfsd/nfsv4recoverydir</i> points.</p>
<p>This changed with the original introduction of <b>nfsdcld</b> upcall in kernel version 3.4, which was later deprecated in favor of the <b><a href="/docs/linux/man/8-nfsdcltrack/">nfsdcltrack</a></b>(8) usermodehelper program, support for which was added in kernel version 3.8. However, since the usermodehelper upcall does not work in containers, support for a new version of the <b>nfsdcld</b> upcall was added in kernel version 5.2.</p>
<p>This daemon requires a kernel that supports the <b>nfsdcld</b> upcall. On older kernels, if the legacy client name tracking code was in use, then the kernel would not create the pipe that <b>nfsdcld</b> uses to talk to the kernel. On newer kernels, nfsd attempts to initialize client tracking in the following order: First, the <b>nfsdcld</b> upcall. Second, the <b>nfsdcltrack</b> usermodehelper upcall. Finally, the legacy client tracking.</p>
<p>This daemon should be run as root, as the pipe that it uses to communicate with the kernel is only accessible by root. The daemon however does drop all superuser capabilities after starting. Because of this, the <i>storagedir</i> should be owned by root, and be readable and writable by owner.</p>
<p>The daemon now supports different upcall versions to allow the kernel to pass additional data to be stored in the on-disk database. The kernel will query the supported upcall version from <b>nfsdcld</b> during client tracking initialization. A restart of <b>nfsd</b> is not necessary after upgrading <b>nfsdcld</b>, however <b>nfsd</b> will not use a later upcall version until restart. A restart of <b>nfsd is necessary</b> after downgrading <b>nfsdcld</b>, to ensure that <b>nfsd</b> does not use an upcall version that <b>nfsdcld</b> does not support. Additionally, a downgrade of <b>nfsdcld</b> requires the schema of the on-disk database to be downgraded as well. That can be accomplished using the <b>nfsdclddb</b>(8) utility.</p> <h2>FILES</h2>
<dl> 
<dt><b>/var/lib/nfs/nfsdcld/main.sqlite</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nfsdcltrack/">nfsdcltrack</a></b>(8), <b>nfsdclddb</b>(8)</p> <h2>AUTHORS</h2>
<p>The nfsdcld daemon was developed by Jeff Layton &lt;jlayton@redhat.com&gt; with modifications from Scott Mayhew &lt;smayhew@redhat.com&gt;.</p>
