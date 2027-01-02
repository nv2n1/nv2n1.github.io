---
title: "plpfuse(8)"
name: "plpfuse"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plpfuse/"
description: "plpfuse – Daemon to mount an EPOC device as a file system"
---

<p>plpfuse – Daemon to mount an EPOC device as a file system</p> <h2>SYNOPSIS</h2>
<pre><code>plpfuse [-V] [-d] [-h] [-p [HOST:]PORT] [LONG-OPTIONS] MOUNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>plpfuse is a file system which provides file system access to your EPOC device. It mounts the EPOC device's file systems in your computer's file system. Like the other front-ends, this program auto-reconnects after a link failure, so you can keep the EPOC device mounted all the time, even when it is not connected. Due to Rudolf Koenig's clever error handling, you don't need to worry about blocked I/O processes if the psion isn't available. You will simply get a &quot;device not configured&quot; error, when accessing a file on a previously connected psion which has been disconnected. After that, the mount point will appear with the drives missing. As soon as the psion is connected again, the subdirectories will reappear (possibly with a few seconds' delay).</p>
<p>EPOC file attributes are mapped as follows: readable on the EPOC device is mapped to user-readable on UNIX; read-only is inverted and mapped to user-writable; system, hidden and archived are mapped to the extended user attribute <b>user.psion</b> as the single characters `s', `h' and `a'. The extended attribute can therefore be up to three characters long. An attempt to read or write any other extended attribute will give an error.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Produce debugging logs. Can be specified more than once to increase the debug level (up to 3 times).</dd> 
<dt><b>-p, --port=[</b><i>host</i><b>:]</b><i>port</i></dt> 
<dd>Specify the host and port to connect to (e.g. the port where ncpd is listening on) - by default the host is 127.0.0.1 and the port is looked up in /etc/services. If it is not found there, a fall-back builtin of <i>7501.</i>  </dd>
</dl> <h2>BUGS</h2>
<p>Because UNIX file names are simply byte strings, if your EPOC device uses a different character set from the computer to which it is connected, which is highly likely, then characters which are differently encoded between the two characters sets will not translate between the two systems. it is usually safe to use 7-bit ASCII characters, avoiding colon (invalid on EPOC) and slash (invalid on UNIX). This problem may be fixed in future.</p>
 <h2>SEE ALSO</h2>
<p>ncpd(8), plpprintd(8), plpftp(1), sisinstall(1), <a href="/docs/linux/man/1-fusermount/">fusermount</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Reuben Thomas, based on plpnfsd by Fritz Elfert, and FUSE example code by Miklos Szeredi (miklos@szeredi.hu). <br/> plpnfsd itself was heavily based on p3nfsd by Rudolf Koenig (rfkoenig@immd4.informatik.uni-erlangen.de) and plp_1_7 by Philip Proudman (phil@proudman51.freeserve.co.uk), with patches from Matt Gumbley (matt@gumbley.demon.co.uk). <br/> Man page by Reuben Thomas &lt;rrt@sc3d.org&gt;, based on the man page for plpnfsd by John Lines (john+plpman@paladin.demon.co.uk).</p>
