---
title: "parrot_run(1)"
name: "parrot_run"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_run/"
description: "parrot_run – run a program in the Parrot virtual file system"
---

<p><b>parrot_run</b> - run a program in the Parrot virtual file system</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_run [parrot_options] program [program_options]</code></pre><h2>DESCRIPTION</h2>
<p>parrot_run runs an application or a shell inside the Parrot virtual filesystem. Parrot redirects the application's system calls to remote storage systems. Parrot currently supports the following remote storage systems: HTTP, GROW, FTP, GridFTP, iRODS, HDFS, XRootd, Chirp. This list may vary depending on how Parrot was built. Run parrot -h to see exactly what support is available on your system.</p>
<p>Parrot works by trapping the application's system calls through the ptrace debugging interface. It does not require any special privileges to install or run, so it is useful to ordinary users that wish to access data across wide area networks. The ptrace debugging interface does have some cost, so applications may run slower, depending on how many I/O operations they perform.</p>
<p>For complete details with examples, see the Parrot User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/parrot.html</b>)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --check-driver=<i>&lt;driver&gt;</i></b></dt> 
<dd>Check for the presence of a given driver (e.g. http, ftp, etc) and return success if it is currently enabled.</dd> 
<dt><b> -a,--chirp-auth=<i>&lt;unix|hostname|ticket|globus|kerberos&gt;</i></b></dt> 
<dd>Use this Chirp authentication method. May be invoked multiple times to indicate a preferred list, in order.</dd> 
<dt><b> -b,--block-size=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Set the I/O block size hint.</dd> 
<dt><b> -c,--status-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Print exit status information to file.</dd> 
<dt><b> -C,--channel-auth</b></dt> 
<dd>Enable data channel authentication in GridFTP.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this sub-system.</dd> 
<dt><b> -D,--no-optimize</b></dt> 
<dd>Disable small file optimizations.</dd> 
<dt><b> --dynamic-mounts</b></dt> 
<dd>Enable the use of parot_mount in this session.</dd> 
<dt><b> -F,--with-snapshots</b></dt> 
<dd>Enable file snapshot caching for all protocols.</dd> 
<dt><b> -f,--no-follow-symlinks</b></dt> 
<dd>Disable following symlinks.</dd> 
<dt><b> -G,--gid=<i>&lt;num&gt;</i></b></dt> 
<dd>Fake this gid; Real gid stays the same.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this screen.</dd> 
<dt><b> ----helper</b></dt> 
<dd>Enable use of helper library.</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -I,--debug-level-irods=<i>&lt;num&gt;</i></b></dt> 
<dd>Set the iRODS driver internal debug level.</dd> 
<dt><b> -K,--with-checksums</b></dt> 
<dd>Checksum files where available.</dd> 
<dt><b> -k,--no-checksums</b></dt> 
<dd>Do not checksum files.</dd> 
<dt><b> -l,--ld-path=<i>&lt;path&gt;</i></b></dt> 
<dd>Path to ld.so to use.</dd> 
<dt><b> -m,--ftab-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Use this file as a mountlist.</dd> 
<dt><b> -M,--mount=<i>&lt;/foo=/bar&gt;</i></b></dt> 
<dd>Mount (redirect) /foo to /bar.</dd> 
<dt><b> -e,--env-list=<i>&lt;path&gt;</i></b></dt> 
<dd>Record the environment variables.</dd> 
<dt><b> -n,--name-list=<i>&lt;path&gt;</i></b></dt> 
<dd>Record all the file names.</dd> 
<dt><b> --no-set-foreground</b></dt> 
<dd>Disable changing the foreground process group of the session.</dd> 
<dt><b> -N,--hostname=<i>&lt;name&gt;</i></b></dt> 
<dd>Pretend that this is my hostname.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -O,--debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate debug files of this size.</dd> 
<dt><b> -p,--proxy=<i>&lt;host:port&gt;</i></b></dt> 
<dd>Use this proxy server for HTTP requests.</dd> 
<dt><b> -Q,--no-chirp-catalog</b></dt> 
<dd>Inhibit catalog queries to list /chirp.</dd> 
<dt><b> -r,--cvmfs-repos=<i>&lt;repos&gt;</i></b></dt> 
<dd>CVMFS repositories to enable (PARROT_CVMFS_REPO).</dd> 
<dt><b> --cvmfs-repo-switching</b></dt> 
<dd>Allow repository switching with CVMFS.</dd> 
<dt><b> -R,--root-checksum=<i>&lt;cksum&gt;</i></b></dt> 
<dd>Enforce this root filesystem checksum, where available.</dd> 
<dt><b> -s,--stream-no-cache</b></dt> 
<dd>Use streaming protocols without caching.</dd> 
<dt><b> -S,--session-caching</b></dt> 
<dd>Enable whole session caching for all protocols.</dd> 
<dt><b> --syscall-disable-debug</b></dt> 
<dd>Disable tracee access to the Parrot debug syscall.</dd> 
<dt><b> -t,--tempdir=<i>&lt;dir&gt;</i></b></dt> 
<dd>Where to store temporary files.</dd> 
<dt><b> -T,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Maximum amount of time to retry failures. time)Maximum amount of time to retry failures.</dd> 
<dt><b> --time-stop</b></dt> 
<dd>Stop virtual time at midnight, Jan 1st, 2001 UTC.</dd> 
<dt><b> --time-warp</b></dt> 
<dd>Warp virtual time starting from midnight, Jan 1st, 2001 UTC.</dd> 
<dt><b> -U,--uid=<i>&lt;num&gt;</i></b></dt> 
<dd>Fake this unix uid; Real uid stays the same.</dd> 
<dt><b> -u,--username=<i>&lt;name&gt;</i></b></dt> 
<dd>Use this extended username.</dd> 
<dt><b> --fake-setuid</b></dt> 
<dd>Track changes from setuid and setgid.</dd> 
<dt><b> --valgrind</b></dt> 
<dd>Enable valgrind support for Parrot.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Display version number.</dd> 
<dt><b> --is-running</b></dt> 
<dd>Test is Parrot is already running.</dd> 
<dt><b> -w,--work-dir=<i>&lt;dir&gt;</i></b></dt> 
<dd>Initial working directory.</dd> 
<dt><b> -W,--syscall-table</b></dt> 
<dd>Display table of system calls trapped.</dd> 
<dt><b> -Y,--sync-write</b></dt> 
<dd>Force synchronous disk writes.</dd> 
<dt><b> -Z,--auto-decompress</b></dt> 
<dd>Enable automatic decompression on .gz files.</dd> 
<dt><b> --disable-service=<i>&lt;service&gt;</i></b></dt> 
<dd>Disable a compiled-in service (e.g. http, cvmfs, etc.)   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>parrot_run sets the environment variable PARROT_ENABLED to the value 1 for its child processes. This makes it possible to set a visible flag in your shell prompt when parrot_run is enabled.</p>
 <h2>EXIT STATUS</h2>
<p>parrot_run returns the exit status of the process that it runs. If parrot_run is unable to start the process, it will return non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To access a single remote file using vi:</p>
<dl> 
 
<dd> <pre>% parrot_run vi /anonftp/ftp.gnu.org/pub/README</pre> </dd>
</dl>
<p>You can also run an entire shell inside of Parrot, like this:</p>
<dl> 
 
<dd> <pre>% parrot_run bash
% cd /anonftp/ftp.gnu.org/pub
% ls -la
% cat README
% exit</pre> </dd>
</dl>
<p>To see the list of available Chirp servers around the world:</p>
<dl> 
 
<dd> <pre>% parrot_run ls -la /chirp</pre> </dd>
</dl>
<p>Parrot can record the names of all the accessed files and the environment variables during the execution process of one program, like this:</p>
<dl> 
 
<dd> <pre>% parrot_run --name-list list.txt --env-list envlist ls ~</pre> </dd>
</dl>
<p>The environment variables at the starting moment of your program will be recorded into <b>envlist</b>. The absolute paths of all the accessed files, together with the system call types, will be recorded into <b>list.txt</b>. For example, the file <b>/usr/bin/ls</b> is accessed using the <b>stat</b> system call, like this:</p>
<dl> 
 
<dd> <pre>% /usr/bin/ls|stat</pre> </dd>
</dl> <h2>NOTES ON DOCKER</h2>
<p>Docker by default blocks ptrace, the system call on which parrot relies. To run parrot inside docker, the container needs to be started using the --security-opt seccomp=unconfined command line argument. For example:</p>

<dl> 
 
<dd> <pre>    docker run --security-opt seccomp=unconfined MY-DOCKER-IMAGE</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
