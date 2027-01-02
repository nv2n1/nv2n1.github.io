---
title: "rlock(1)"
name: "rlock"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlock/"
description: "rlock – run program with a lockfile"
---

<p>rlock – run program with a lockfile</p> <h2>SYNOPSIS</h2>
<p>rlock [options] lockfile program [args]</p><p>rlock [options] lockfile -- program options [args]</p><h2>DESCRIPTION</h2>
<p>rlock creates NFS safe lockfiles. it can optionally run a program while holding the lock, ensuring lockfile removal on program exit. if a program is specified to be run rlock will spawn a background thread to kept the lockfile 'fresh' by touching it at a regular interval. in this way a lease is maintained on the lockfile and other processes attempting to obtain the lock can determine that it is in use. see the '--refresh' option for how to control the touch interval. any other process trying to obtain a lock will automatically remove a stale lockfile; a stale lockfile is one that is older than a certain age. this age be controlled via the '--max_age' option.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LOCKFILE_DEBUG=1</b></dt> 
<dd>causes internal actions of the library to be shown on STDERR.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>rlock attempts to exit with the status of 'program' except where it cannot due to exceptional conditions. in addition the message</p>
<dl> 
<dt><i>'RLOCK SUBCOMMAND FAILURE'</i></dt> 

</dl>
<p>will be printed on STDERR if 'program' exits with non-zero status.</p> <h2>AUTHOR</h2>
<p>lockfile was written by Ara T. Howard &lt;ara.t.howard@noaa.gov&gt;.</p>
<p>This manual page was converted by Decklin Foster &lt;decklin@red-bean.com&gt; for the Debian project (but may be used by others).</p>
