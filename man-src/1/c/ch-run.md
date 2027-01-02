---
title: "ch-run(1)"
name: "ch-run"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch-run/"
description: "ch-run – Run a command in a Charliecloud container"
---

<p>ch-run – Run a command in a Charliecloud container</p> <h2>SYNOPSIS</h2>
<pre><code>$ ch-run [OPTION...] IMAGE -- COMMAND [ARG1 [ARG2 [...]]]</code></pre><h2>DESCRIPTION</h2>
<p>Run command <b>COMMAND</b> in a fully unprivileged Charliecloud container using the image specified by <b>IMAGE</b>, which can be: (1) a path to a directory, (2) the name of an image in <b>ch-image</b> storage (e.g. <b>example.com:5050/foo</b>) or, if the proper support is enabled, (3) a SquashFS archive. <b>ch-run</b> does not use any setuid or setcap helpers, even when mounting SquashFS images with FUSE.</p>
<p>Run a command in a fully unprivileged Charliecloud container. This program does not use any setuid or setcap helpers, even when using FUSE.</p>
<p><b>IMAGE</b> can be (1) a path to a directory, (2) the name of an image in <b>ch-image</b> storage (e.g. <b>example.com:5050/foo</b>) or, if the proper support is enabled, (3) a SquashFS archive.</p>
<p><b>COMMAND</b> is the name of the program to run inside the container, which is given zero or more arguments <b>ARGn</b>. If <b>COMMAND</b> is “<b>-</b>” (i.e., a single hyphen), the command and initial arguments are computed as specified by <b>ENTRYPOINT</b>, <b>CMD</b>, and <b>SHELL</b> instructions in the Dockerfile that built the image (just like Docker). See below, as this procedure can be confusing.</p>
<p>Options:</p> <dl> 
<dt><b><b>-b</b>, <b>--bind=SRC[:DST]</b></b></dt> 
<dd>Bind-mount <b>SRC</b> at guest <b>DST</b>. The default destination if not specified is to use the same path as the host; i.e., the default is <b>--bind=SRC:SRC</b>. Can be repeated. <p>With a read-only image (the default), <b>DST</b> must exist. However, if <b>--write</b> or <b>--write-fake</b> are given, <b>DST</b> will be created as an empty directory (possibly with the tmpfs overmount trick described in --bind creates mount points within un-writeable directories!). In this case, <b>DST</b> must be entirely within the image itself, i.e., <b>DST</b> cannot enter a previous bind mount. For example, <b>--bind /foo:/tmp/foo</b> will fail because <b>/tmp</b> is shared with the host via bind-mount (unless <b>$TMPDIR</b> is set to something else or <b>--private-tmp</b> is given).</p> <p>Most images have ten directories <b>/mnt/[0-9]</b> already available as mount points.</p> <p>Symlinks in <b>DST</b> are followed, and absolute links can have surprising behavior. Bind-mounting happens after namespace setup but before pivoting into the container image, so absolute links use the host root. For example, suppose the image has a symlink <b>/foo -&gt; /mnt</b>. Then, <b>--bind=/bar:/foo</b> will bind-mount on the <i>host’s</i> <b>/mnt</b>, which is inaccessible on the host because namespaces are already set up and <i>also</i> inaccessible in the container because of the subsequent pivot into the image. Currently, this problem is only detected when <b>DST</b> needs to be created: <b>ch-run</b> will refuse to follow absolute symlinks in this case, to avoid directory creation surprises.</p> </dd> 
<dt><b><b>-c</b>, <b>--cd=DIR</b></b></dt> 
<dd>Initial working directory in container.</dd> 
<dt><b><b>-d</b>, <b>--cdi[=KIND]</b></b></dt> 
<dd>Inject CDI resources. If <b>KIND</b> ends with <b>.json</b>, it is interpreted as a path to a JSON resource file, and all resources in that file are injected. Any other non-empty <b>KIND</b> is a CDI resource kind, e.g. <b>--cdi=nvidia.com/gpu</b>; resource files in the CDI search path (see <b>--cdi-dirs</b> below) are searched. (The device name no-op wildcard <b>all</b> can be included, e.g. <b>--cdi=nvidia.com/gpu=all</b>, for compatibility.) If <b>KIND</b> is omitted, inject all known CDI resources. Implies <b>--write-fake</b> so the container image can be written.</dd> 
<dt><b><b>--cdi-dirs=PATHS</b></b></dt> 
<dd>Colon-separated list of directories to search for CDI JSON resource specification files. Default: <b>CH_RUN_CDI_DIRS</b> if set, otherwise <b>/etc/cdi:/var/run/cdi</b>.</dd> 
<dt><b><b>--color[=WHEN]</b></b></dt> 
<dd>Color logging output by log level when <b>WHEN</b>:</dd>
</dl> <ul> <li>By default, or if <b>WHEN</b> is <b>auto</b>, <b>tty</b>, <b>if-tty</b>: use color if standard error is a TTY; otherwise, don’t use color.</li> <li>If <b>WHEN</b> is <b>yes</b>, <b>always</b>, or <b>force</b>; or if <b>--color</b> is specified without an argument: always use color.</li> <li>If <b>WHEN</b> is <b>no</b>, <b>never</b>, or <b>none</b>: never use color.</li>
</ul>
<p>This uses ANSI color codes without checking any terminal databases, which should work on all modern terminals.</p>
<dl> 
<dt><b><b>--env-no-expand</b></b></dt> 
<dd>Don’t expand variables when using <b>--set-env</b>.</dd> 
<dt><b><b>--feature=FEAT</b></b></dt> 
<dd>If feature <b>FEAT</b> is enabled, exit successfully (zero); otherwise, exit unsuccessfully (non-zero). Note this just communicates the tests done by <b>configure</b>, rather than re-testing anything. Valid values of <b>FEAT</b> are:</dd>
</dl> <ul> <li><b>extglob</b>: extended globs in <b>--unset-env</b></li> <li><b>gc</b>: conservative garbage collection using <b>libgc</b></li> <li><b>json</b>: features that use JSON; currently only CDI (<b>--cdi</b> and friends)</li> <li><b>seccomp</b>: root emulation with seccomp (<b>--seccomp</b>)</li> <li><b>squash</b>: internal SquashFUSE image mounts using <b>libsquashfuse</b></li> <li><b>overlayfs</b>: unprivileged overlayfs support (<b>--write-fake</b>)</li> <li><b>tmpfs-xattrs</b>: <b>user</b> xattrs on tmpfs</li>
</ul>
<dl> 
<dt><b><b>--fuse-single</b></b></dt> 
<dd>Use single-threaded FUSE, rather than the default multi-threaded. If the image is not a filesystem archive (e.g., SquashFS), this option is accepted but has no effect.</dd> 
<dt><b><b>-g</b>, <b>--gid=GID</b></b></dt> 
<dd>Run as group <b>GID</b> within container.</dd> 
<dt><b><b>--home</b></b></dt> 
<dd>Bind-mount your host home directory (i.e., <b>$HOME</b>) at guest <b>/home/$USER</b>, hiding any existing image content at that path. Implies <b>--write-fake</b> so the mount point can be created if needed.</dd> 
<dt><b><b>-j</b>, <b>--join</b></b></dt> 
<dd>Use the same container (namespaces) as peer <b>ch-run</b> invocations.</dd> 
<dt><b><b>--join-pid=PID</b></b></dt> 
<dd>Join the namespaces of an existing process.</dd> 
<dt><b><b>--join-ct=N</b></b></dt> 
<dd>Number of <b>ch-run</b> peers (implies <b>--join</b>; default: see below).</dd> 
<dt><b><b>--join-tag=TAG</b></b></dt> 
<dd>Label for <b>ch-run</b> peer group (implies <b>--join</b>; default: see below).</dd> 
<dt><b><b>-m</b>, <b>--mount=DIR</b></b></dt> 
<dd>Use <b>DIR</b> for the SquashFS mount point, which must already exist. If not specified, the default is <b>/var/tmp/$USER.ch/mnt</b>, which will be created if needed.</dd> 
<dt><b><b>--no-passwd</b></b></dt> 
<dd>Use the image’s <b>/etc/passwd</b> and <b>/etc/group</b> files. (By default, temporary files are created according to the UID and GID maps for the container and bind-mounted over the image’s files.)</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Be quieter; can be repeated. Incompatible with <b>-v</b>. See the How can I control Charliecloud’s quietness or verbosity? for details.</dd> 
<dt><b><b>-s</b>, <b>--storage DIR</b></b></dt> 
<dd>Set the storage directory. Equivalent to the same option for <b>ch-image(1)</b>.</dd> 
<dt><b><b>--seccomp</b></b></dt> 
<dd>Using seccomp, intercept some system calls that would fail due to lack of privilege, do nothing, and return fake success to the calling program. This is intended for use by <b>ch-image(1)</b> when building images; see that man page for a detailed discussion.</dd> 
<dt><b><b>--set-env</b>, <b>--set-env=FILE</b>, <b>--set-env=VAR=VALUE</b></b></dt> 
<dd>Set environment variables with newline-separated file (<b>/ch/environment</b> within the image if not specified) or on the command line. See below for details.</dd> 
<dt><b><b>--set-env0</b>, <b>--set-env0=FILE</b>, <b>--set-env0=VAR=VALUE</b></b></dt> 
<dd>Like <b>--set-env</b>, but file is null-byte separated.</dd> 
<dt><b><b>-t</b>, <b>--private-tmp</b></b></dt> 
<dd>Mount a new <b>tmpfs</b> is mounted at the container’s <b>/tmp</b>. (By default, the host’s <b>/tmp</b>, or <b>$TMPDIR</b> if set, is bind-mounted there.)</dd> 
<dt><b><b>-u</b>, <b>--uid=UID</b></b></dt> 
<dd>Run as user <b>UID</b> within the container.</dd> 
<dt><b><b>--unsafe</b></b></dt> 
<dd>Enable various unsafe behavior. For internal use only. Seriously, stay away from this option.</dd> 
<dt><b><b>--unset-env=GLOB</b></b></dt> 
<dd>Unset environment variables whose names match <b>GLOB</b>.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Print extra chatter; can be repeated. See the FAQ entry on verbosity for details.</dd> 
<dt><b><b>-w</b>, <b>--write</b></b></dt> 
<dd>Mount image read-write. By default, the image is mounted read-only. <i>This</i> <i>option should be avoided for most use cases,</i> because changing images live, as opposed to prescriptively with a Dockerfile, destroys their provenance. Also, SquashFS images, which is the best-practice format on parallel filesystems, are read-only and this option is unavailable. Instead, use <b>--write-fake</b> for disposable small data or bind-mount host directories with <b>--bind</b>.</dd> 
<dt><b><b>-W</b>, <b>--write-fake[=SIZE]</b></b></dt> 
<dd>Overlay a writeable tmpfs on top of the image. This makes the image <i>appear</i> read-write, but it actually remains read-only and unchanged. All data “written” to the image are discarded when the container exits. <p>The size of the writeable filesystem <b>SIZE</b> is any size specification acceptable to <b>tmpfs</b>, e.g. <b>4m</b> for 4MiB or <b>50%</b> for half of physical memory. If this option is specified without <b>SIZE</b>, the default is <b>12%</b>. Note (1) this limit is a maximum rather than pre-allocated and (2) <b>SIZE</b> larger than memory can be requested without error (the failure happens later if the actual contents become too large).</p> <p>This requires kernel support and there are some caveats. See section “Writeable overlay with --write-fake” below for details.</p> </dd> 
<dt><b><b>-?</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version and exit.</dd>
</dl>
<p><b>Note:</b></p> <p>Because <b>ch-run</b> is fully unprivileged, it is not possible to change UIDs and GIDs within the container (the relevant system calls fail). As a corollary, setuid, setgid, and setcap executables do not change their IDs or capabilities.</p><h2>DETERMINING THE CONTAINERIZED COMMAND</h2> <h3>Background</h3>
<p>UNIX processes execute a sub-program by specifying a list of strings: the program to execute followed by its arguments, if any. (The notion of a singular “command line” is a shell thing, not a UNIX thing.)</p>
<p>For example, if you run the the shell command <b>cc -o foo foo.c</b>, the shell splits that string into <i>words</i> using complicated rules (e.g., for Bash &lt;https://www.gnu.org/software/bash/manual/html_node/Shell-Operation.html&gt;) into the list of four strings <b>cc</b>, <b>-o</b>, <b>foo</b>, <b>foo.c</b>, which UNIX can then execute.</p>
<p><b>Note:</b></p> <p>If you want to learn more, the relevant libc functions are the <b><a href="/docs/linux/man/3-exec/">exec</a>(3)</b> family &lt;https://man7.org/linux/man-pages/man3/exec.3.html&gt;; see e.g. musl’s straightforward implementation &lt;https://github.com/kraj/musl/blob/1880359/src/process/execvp.c&gt;. The system call &lt;https://man7.org/linux/man-pages/man2/execve.2.html&gt; is <b><a href="/docs/linux/man/2-execve/">execve</a>(2)</b>.</p><p><b>ch-run(1)</b> works the same way, except it sets up or joins a container before executing the sub-program. This brings us to the question: <i>What is the</i> <i>list of strings that Charliecloud executes?</i></p>
<p>As described above, this list is given on the command line. <b>ch-run(1)</b> expects — after its own options and the container image (<b>IMAGE</b> above) — at least one argument specifying <b>COMMAND</b> and its arguments.</p> <h3>Default</h3>
<p>If <b>COMMAND</b> anything other than a single hyphen, the command list is simply everything after Charliecloud’s arguments, split by the shell into words. For example, the command:</p> 
<pre>$ ch-run alpine:3.17 -- echo -e 'hello world'
</pre>
<p>will execute the containerized command [<b>echo</b>, <b>-e</b>, <b>hello</b> <b>world</b>], i.e., a list of 3 strings. (The <b>--</b> tells <b>ch-run</b> that its own arguments are finished. It is not always required, but it’s a best practice and in this case prevents <b>ch-run</b> from trying and failing to interpret <b>echo</b>’s <b>-e</b> argument.)</p>
<p>In this case, whether and how the image specifies <b>ENTRYPOINT</b> and <b>CMD</b> has no effect. This is the historical Charliecloud behavior.</p> <h3>Using <b>ENTRYPOINT</b> and/or <b>CMD</b></h3>
<p>If <b>COMMAND</b> is a single hyphen, i.e. <b>-</b>, then the container’s default command is used. These are specified at build time with Dockerfile instructions. <b>ENTRYPOINT</b> is the default command and its required arguments (possibly mediated by <b>SHELL</b> as described in the next section), while <b>CMD</b> is the default command’s default optional arguments, used if no optional arguments are given on the command line. At least one of <b>ENTRYPOINT</b> and <b>CMD</b> must be specified in the image.</p>
<p>Because the default command must be specifically requested, <b>ch-run</b> has no <b>--entrypoint</b> option, unlike Docker and Podman. Otherwise, <b>ch-run</b> should be bug-compatible with Docker with respect to these three instructions. Note that the actual behavior, described here to the best of our ability, differs somewhat from the Docker documentation &lt;https://docs.docker.com/reference/dockerfile/&gt;.</p>
<p>Both <b>ENTRYPOINT</b> and <b>CMD</b> specify a list of strings (regardless of whether the “exec” or “shell” form, which we’ll get to shortly). If the instruction is absent, the corresponding list is empty. The containerized command is then the concatenation of the <b>ENTRYPOINT</b> list with <b>ARGn</b> from the command line, if any, otherwise the <b>CMD</b> list.</p>
<p>For example, suppose we have an image <b>hello</b> built with this Dockerfile:</p> 
<pre>FROM alpine:3.17
ENTRYPOINT [ &quot;echo&quot;, &quot;hello&quot; ]
CMD [ &quot;world&quot; ]
</pre>
<p>By default, both <b>ENTRYPOINT</b> and <b>CMD</b> are ignored:</p> 
<pre>$ ch-run hello -- printf &quot;trosseau whirled&quot;
trosseau whirled
</pre>
<p>Here, the containerized command list is entirely from the command line: [<b>printf</b>, <b>hello whirled</b>] (2 items).</p>
<p>We can request use of both defaults with a <b>COMMAND</b> of hyphen and no <b>ARGn</b>:</p> 
<pre>$ ch-run hello -- -
hello world
</pre>
<p>This executes [<b>echo</b>, <b>hello</b>, <b>world</b>], i.e. <b>ENTRYPOINT</b>’s list [<b>echo</b>, <b>hello</b>] followed by <b>CMD</b>’s [<b>world</b>].</p>
<p>Finally, we can use the default command and required args from the image but optional arguments from the command line with a <b>COMMAND</b> of hyphen and at least one code:<i>ARGn</i>:</p> 
<pre>$ ch-run hello -- - unfurled
</pre>
<p>This executes [<b>echo</b>, <b>hello</b>, <b>unfurled</b>], i.e. <b>ENTRYPOINT</b>’s two-item list followed by [<b>unfurled</b>] from the command line.</p>
<p><b>Warning:</b></p> <p>There is no way to override an image’s non-empty <b>CMD</b> with an empty optional argument list.</p><h3>Shell form of <b>ENTRYPOINT</b> and/or <b>CMD</b></h3>
<p>The <b>ENTRYPOINT</b> and <b>CMD</b> instructions can be given in “shell form”, in which case the single instruction argument is combined with any prior <b>SHELL</b>, or [<b>/bin/sh</b>, <b>-c</b>] by default, to create a three-item list that is then processed as described above.</p>
<p>For example, the following two Dockerfiles are equivalent:</p> 
<pre>FROM alpine:3.17
ENTRYPOINT echo hello
CMD [&quot;world&quot;]
</pre>

<pre>FROM alpine:3.17
ENTRYPOINT [&quot;/bin/sh&quot;, &quot;-c&quot;, &quot;echo hello&quot;]
CMD [&quot;world&quot;]
</pre>
<p>Use of shell-form <b>ENTRYPOINT</b> or <b>CMD</b> is discouraged because it can lead to counterintuitive behavior. For example, the following two Dockerfiles are also equivalent:</p> 
<pre>FROM alpine:3.17
ENTRYPOINT echo a 0='$0' 1='$1' 2='$2'
SHELL [&quot;/bin/moustache&quot;, &quot;-c&quot;]
CMD echo b
</pre>

<pre>FROM alpine:3.17
ENTRYPOINT [&quot;/bin/sh&quot;, &quot;-c&quot;, &quot;echo 0='$0' 1='$1' 2='$2'&quot;]
CMD [&quot;/bin/moustache&quot;, &quot;-c&quot;, &quot;echo b&quot;]
</pre>
<p>Executing these defaults yields:</p> 
<pre>$ ch-run hello -- -
a 0='/bin/moustache' '1=-c' 2='echo b'
</pre>
<p>Puzzled? Us too. The executed command list is [<b>/bin/sh</b>, <b>-c</b>, <b>echo 0='$0' 1='$1' 2='$2'</b>, <b>/bin/moustache</b>, <b>-c</b>, <b>echo b</b>] (6 items), computed by concatenating the <b>ENTRYPOINT</b> and <b>CMD</b> lists, just as above. <b>CMD</b>’s list is then (per POSIX &lt;https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sh.html&gt;) <i>arguments to the script</i> given for <b>-c</b>. This behavior is not well-known because that script usually doesn’t take any arguments.</p>
<p>If <b>ARGn</b> is given on the command line, those will also become arguments to the code:<i>-c</i> script:</p> 
<pre>$ ch-run hello -- - echo c d
a 0='echo' 1='c' 2='d'
</pre>
<p>Docker does this too, despite documenting that &lt;https://docs.docker.com/reference/dockerfile/#shell-form-entrypoint-example&gt; shell-form <b>ENTRYPOINT</b> “will ignore any <b>CMD</b> or <b>docker</b> <b>run</b> command line arguments”:</p> 
<pre>$ cat Dockerfile
FROM alpine:3.17
ENTRYPOINT echo a 0=$0 1=$1 2=$2
SHELL [&quot;/bin/moustache&quot;, &quot;-c&quot;]
CMD echo b
$ docker build -t hello .
[...]
Successfully tagged hello:latest
$ docker run hello
a 0=/bin/moustache 1=-c 2=echo b
</pre>
<h3>ENTRYPOINT and CMD Comprehensive Examples</h3> <h3>1. No ENTRYPOINT:</h3>
<p><b>1.1 No CMD:</b></p> 
<pre>FROM alpine:3.17
# No ENTRYPOINT or CMD
</pre>
<p>Output:</p> 
<pre>$ ch-run hello -- -
Error: No CMD, ENTRYPOINT, or command specified
</pre>
<p><b>1.2 CMD in shell form:</b></p> 
<pre>FROM alpine:3.17
CMD echo b
</pre>
<p>Output:</p> 
<pre>$ ch-run hello -- -
b
</pre>
<p><b>1.3 CMD in exec form:</b></p> 
<pre>FROM alpine:3.17
CMD [&quot;echo&quot;, &quot;b&quot;]
</pre>
<p>Output:</p> 
<pre>$ ch-run hello -- -
b
</pre>
<h3>2. ENTRYPOINT in Exec Form:</h3>
<p><b>2.1 No CMD:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT [&quot;echo&quot;, &quot;a&quot;]
</pre>
<p>Output:</p> 
<pre>$ ch-run hello -- -
a
</pre>
<p><b>2.2 CMD in exec form:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT [&quot;echo&quot;, &quot;a&quot;]
CMD [&quot;b&quot;]
</pre>
<p>When both the <b>ENTRYPOINT</b> and <b>CMD</b> are in exec form, the <b>CMD</b> is appended to the <b>ENTRYPOINT</b> command to create the command <i>echo a b</i>, which produces the output:</p> 
<pre>$ ch-run hello -- -
a b
</pre>
<p><b>2.3 CMD in shell form:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT [&quot;echo&quot;, &quot;a&quot;]
CMD echo b
</pre>
<p>When <b>ENTRYPOINT</b> is in exec form and <b>CMD</b> is in shell form, they concatenate to form a command such as, <i>echo a /bin/sh -c “echo b”</i>, which produces the output:</p> 
<pre>$ ch-run hello -- -
a /bin/sh -c echo b
</pre>
<h3>3. ENTRYPOINT in Shell Form:</h3>
<p><b>3.1 No CMD:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT echo a
</pre>
<p>Output:</p> 
<pre>$ ch-run hello -- -
a
</pre>
<p><b>3.2 CMD in exec form:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT echo a
CMD [&quot;echo&quot;, &quot;b&quot;]
</pre>
<p>Similar to the previous example, when <b>ENTRYPOINT</b> is in shell form and <b>CMD</b> is in exec form, they concatenate to form a command such as, <i>/bin/sh -c “echo a” “echo b”</i>. The second argument is unused by the shell command, and executes <i>echo a</i> then exits, which produces the output:</p> 
<pre>$ ch-run hello -- -
a
</pre>
<p><b>3.3 CMD in shell form:</b></p> 
<pre>FROM alpine:3.17
ENTRYPOINT echo a
CMD echo b
</pre>
<p>When <b>ENTRYPOINT</b> and <b>CMD</b> are in shell form, <b>ENTRYPOINT</b>, they concatenate to form a command such as, <i>/bin/sh -c “echo a” /bin/sh -c “echo b”</i>. The <b>CMD</b> part becomes an unused argument to the first shell command, which executes <i>echo a</i> then exits, which produces the output:</p> 
<pre>$ ch-run hello -- -
a
</pre>
<h2>IMAGE FORMAT</h2>
<p><b>ch-run</b> supports two different image formats.</p>
<p>The first is a simple directory that contains a Linux filesystem tree. This can be accomplished by:</p> <ul> <li><b>ch-convert</b> directly from <b>ch-image</b> or another builder to a directory.</li> <li>Charliecloud’s tarball workflow: build or pull the image, <b>ch-convert</b> it to a tarball, transfer the tarball to the target system, then <b>ch-convert</b> the tarball to a directory.</li> <li>Manually mount a SquashFS image, e.g. with <b>squashfuse(1)</b> and then un-mount it after run with <b>fusermount -u</b>.</li> <li>Any other workflow that produces an appropriate directory tree.</li>
</ul><p>The second is a SquashFS image archive mounted internally by <b>ch-run</b>, available if it’s linked with the optional <b>libsquashfuse_ll</b> shared library. <b>ch-run</b> mounts the image filesystem, services all FUSE requests, and unmounts it, all within <b>ch-run</b>. By default, we use a multi-threaded FUSE; for single-threaded say <b>--fuse-single</b>. See <b>--mount</b> above to set the mount point location.</p>
<p>Like other FUSE implementations, Charliecloud calls the <b><a href="/docs/linux/man/1-fusermount3/">fusermount3</a>(1)</b> utility to mount the SquashFS filesystem. However, <b>this executable does not</b> <b>need to be installed setuid root</b>, and in fact <b>ch-run</b> actively suppresses its setuid bit if set (using <b><a href="/docs/linux/man/2-prctl/">prctl</a>(2)</b>).</p>
<p>Prior versions of Charliecloud provided wrappers for the <b>squashfuse</b> and <b>squashfuse_ll</b> SquashFS mount commands and <b>fusermount -u</b> unmount command. We removed these because we concluded they had minimal value-add over the standard, unwrapped commands.</p>
<p><b>Warning:</b></p> <p>Currently, Charliecloud unmounts the SquashFS filesystem when user command <b>COMMAND</b>’s process exits. It does not monitor any of its child processes. Therefore, if the user command spawns child processes and then exits before them (e.g., some daemons), those children will have the image unmounted from underneath them. In this case, the workaround is to mount/unmount using external tools. We expect to remove this limitation in a future version.</p><h2>HOST FILES AND DIRECTORIES AVAILABLE IN CONTAINER VIA BIND MOUNTS</h2>
<p>In addition to any directories specified by the user with <b>--bind</b>, <b>ch-run</b> has standard host files and directories that are bind-mounted in as well.</p>
<p>The following host files and directories are bind-mounted at the same location in the container. These give access to the host’s devices and various kernel facilities. (Recall that Charliecloud provides minimal isolation and containerized processes are mostly normal unprivileged processes.) They cannot be disabled and are required; i.e., they must exist both on host and within the image.</p> <ul> <li><b>/dev</b></li> <li><b>/proc</b></li> <li><b>/sys</b></li>
</ul>
<p>Optional; bind-mounted only if path exists on both host and within the image, without error or warning if not.</p> <ul> <li><b>/etc/hosts</b> and <b>/etc/resolv.conf</b>. Because Charliecloud containers share the host network namespace, they need the same hostname resolution configuration.</li> <li><b>/etc/machine-id</b>. Provides a unique ID for the OS installation; matching the host works for most situations. Needed to support D-Bus, some software licensing situations, and likely other use cases. See also issue #1050 &lt;https://github.com/hpc/charliecloud/issues/1050&gt;.</li> <li><b>/var/lib/hugetlbfs</b> at guest <b>/var/opt/cray/hugetlbfs</b>, and <b>/var/opt/cray/alps/spool</b>. These support Cray MPI.</li>
</ul>
<p>Additional bind mounts done by default but can be disabled; see the options above.</p> <ul> <li><b>$HOME</b> at <b>/home/$USER</b> (and image <b>/home</b> is hidden). Makes user data and init files available.</li> <li><b>/tmp</b> (or <b>$TMPDIR</b> if set) at guest <b>/tmp</b>. Provides a temporary directory that persists between container runs and is shared with non-containerized application components.</li> <li>temporary files at <b>/etc/passwd</b> and <b>/etc/group</b>. Usernames and group names need to be customized for each container run.</li>
</ul>
<h2>MULTIPLE PROCESSES IN THE SAME CONTAINER WITH --JOIN</h2>
<p>By default, different <b>ch-run</b> invocations use different user and mount namespaces (i.e., different containers). While this has no impact on sharing most resources between invocations, there are a few important exceptions. These include:</p> <dl> 
<dt>1.</dt> 
<dd><b><a href="/docs/linux/man/2-ptrace/">ptrace</a>(2)</b>, used by debuggers and related tools. One can attach a debugger to processes in descendant namespaces, but not sibling namespaces. The practical effect of this is that (without <b>--join</b>), you can’t run a command with <b>ch-run</b> and then attach to it with a debugger also run with <b>ch-run</b>.</dd> 
<dt>2.</dt> 
<dd><i>Cross-memory attach</i> (CMA) is used by cooperating processes to communicate by simply reading and writing one another’s memory. This is also not permitted between sibling namespaces. This affects various MPI implementations that use CMA to pass messages between ranks on the same node, because it’s faster than traditional shared memory.</dd>
</dl><p><b>--join</b> is designed to address this by placing related <b>ch-run</b> commands (the “peer group”) in the same container. This is done by one of the peers creating the namespaces with <b><a href="/docs/linux/man/2-unshare/">unshare</a>(2)</b> and the others joining with <b><a href="/docs/linux/man/2-setns/">setns</a>(2)</b>.</p>
<p>To do so, we need to know the number of peers and a name for the group. These are specified by additional arguments that can (hopefully) be left at default values in most cases:</p> <ul> <li><b>--join-ct</b> sets the number of peers. The default is the value of the first of the following environment variables that is defined: <b>OMPI_COMM_WORLD_LOCAL_SIZE</b>, <b>SLURM_STEP_TASKS_PER_NODE</b>, <b>SLURM_CPUS_ON_NODE</b>.</li> <li><b>--join-tag</b> sets the tag that names the peer group. The default is environment variable <b>SLURM_STEP_ID</b>, if defined; otherwise, the PID of <b>ch-run</b>’s parent. Tags can be re-used for peer groups that start at different times, i.e., once all peer <b>ch-run</b> have replaced themselves with the user command, the tag can be re-used.</li>
</ul><p>Caveats:</p> <ul> <li>One cannot currently add peers after the fact, for example, if one decides to start a debugger after the fact. (This is only required for code with bugs and is thus an unusual use case.)</li> <li><b>ch-run</b> instances race. The winner of this race sets up the namespaces, and the other peers use the winner to find the namespaces to join. Therefore, if the user command of the winner exits, any remaining peers will not be able to join the namespaces, even if they are still active. There is currently no general way to specify which <b>ch-run</b> should be the winner.</li> <li>If <b>--join-ct</b> is too high, the winning <b>ch-run</b>’s user command exits before all peers join, or <b>ch-run</b> itself crashes, IPC resources such as semaphores and shared memory segments will be leaked. These appear as files in <b>/dev/shm/</b> and can be removed with <b><a href="/docs/linux/man/1-rm/">rm</a>(1)</b>.</li> <li>Many of the arguments given to the race losers, such as the image path and <b>--bind</b>, will be ignored in favor of what was given to the winner.</li>
</ul><h2>WRITEABLE OVERLAY WITH --WRITE-FAKE</h2>
<p>If you need the image to stay read-only but appear writeable, you may be able to use <b>--write-fake</b> to overlay a writeable tmpfs atop the image. This requires kernel support. Specifically:</p> <dl> 
<dt>1.</dt> 
<dd>To use the feature at all, you need unprivileged overlayfs support. This is available in upstream 5.11 &lt;https://kernelnewbies.org/Linux_5.11#Unprivileged_Overlayfs_mounts&gt; (February 2021), but distributions vary considerably. If you don’t have this, the container will fail to start with error “operation not permitted”.</dd> 
<dt>2.</dt> 
<dd>For a fully functional overlay, you need a tmpfs that supports xattrs in the <b>user</b> namespace. This is available in upstream 6.6 &lt;https://kernelnewbies.org/Linux_6.6#TMPFS&gt; (October 2023). If you don’t have this, most things will work fine, but some operations will fail with “I/O error”, for example creating a directory with the same path as a previously deleted directory. There will also be syslog noise about xattr problems. <p>(overlayfs can also use xattrs in the <b>trusted</b> namespace, but this requires <b>CAP_SYS_ADMIN</b> on the host &lt;https://elixir.bootlin.com/linux/v5.11/source/kernel/capability.c#L447&gt; and thus is not helpful for unprivileged containers.)</p> </dd>
</dl><h2>USING HOST RESOURCES WITH CONTAINER DEVICE INTERFACE (CDI)</h2>
<p><b>ch-run</b> can inject host resources into a container at runtime without altering the underlying image. We follow Container Device Interface (CDI) &lt;https://github.com/cncf-tags/container-device-interface/blob/main/SPEC.md&gt;, an emerging standard for such injection.</p>
<p>Common use cases are shared libraries for proprietary hardware (e.g., nVidia GPUs or Cray networking) or site-specific configuration files. The resources must be compatible with the Linux distribution within the image, with libc being the most common concern.</p> <dl> 
<dt>TL;DR</dt> 
<dd> <p>In many cases, you just want all available resources. If your sysadmins have configured your host correctly, you can just say <b>ch-run -d</b> for that and stop reading this section.</p> </dd>
</dl>
<h3>CDI overview and vocabulary</h3>
<p>A CDI <i>resource specification file</i> is a JSON file that prescribes image modifications made during container setup, before invoking the user command. While the intent of the standard is to make devices (i.e., hardware gadgets) available inside containers, it is quite flexible: this spec file can list device files, filesystem or bind mounts, environment variables, and arbitrary hook programs. Christopher Desiniotis gave a good talk at Container Plumbing Days 2024 introducing CDI (slides &lt;https://static.sched.com/hosted_files/containerplumbingdays2024/e0/CDI_%20The%20Future%20of%20Specialized%20Hardware%20in%20Containers.pdf&gt;, video &lt;https://www.youtube.com/watch?v=MbWjw6AMMVs&gt;).</p>
<p><i>OCI hooks</i>, which are arbitrary programs run during container setup, serve a similar purpose. In our view, CDI’s declarative approach is better, because a resource spec file gives a clear description of what is to be done rather than relying on a program that may be opaque and may make inappropriate assumptions (especially for <b>ch-run</b>, which is not an OCI runtime).</p>
<p>CDI does overload terminology in ways that we believe is confusing. Most importantly, <b>what we refer to here as a “resource”, meaning a collection of</b> <b>modifications (e.g., libraries to bind-mount, environment variables to set,</b> <b>hooks to run, etc.), is called a “device” by CDI.</b> We use “resource” to avoid confusion with device files (e.g. in <b>/dev</b>) or physical hardware (see CDI issue #246 &lt;https://github.com/cncf-tags/container-device-interface/issues/246&gt;). Also, CDI refers to both the CDI standard itself as well as the JSON/YAML files describing resources as “specifications” (see CDI issue #245 &lt;https://github.com/cncf-tags/container-device-interface/issues/245&gt;); we reserve “specification” or “spec” for the files and use “standard” for CDI.</p>
<p>Here is an example resource spec file:</p> 
<pre>{
  &quot;cdiVersion&quot;: &quot;0.5.0&quot;,
  &quot;kind&quot;: &quot;nvidia.com/gpu&quot;,
  &quot;devices&quot;: [ {
      &quot;name&quot;: &quot;foo&quot;,
      &quot;containerEdits&quot;: {
        &quot;deviceNodes&quot;: [ { &quot;path&quot;: &quot;/dev/nvidia0&quot; },
                         { &quot;path&quot;: &quot;/dev/dri/card0&quot; } ],
        &quot;hooks&quot;: [ { &quot;hookName&quot;: &quot;createContainer&quot;,
                     &quot;path&quot;: &quot;/usr/bin/nvidia-ctk&quot;,
                     &quot;args&quot;: [ &quot;nvidia-ctk&quot;,
                               &quot;hook&quot;, &quot;create-symlinks&quot;,
                               &quot;--link&quot;, &quot;../card0::/dev/dri/by-path/pci-0000:07:00.0-card&quot;,
                             ] } ] } } ] }
  &quot;containerEdits&quot;: {
    &quot;env&quot;: [ &quot;NVIDIA_VISIBLE_DEVICES=void&quot; ],
    &quot;deviceNodes&quot;: [ { &quot;path&quot;: &quot;/dev/nvidia-modeset&quot; },
                     { &quot;path&quot;: &quot;/dev/nvidiactl&quot; } ],
    &quot;mounts&quot;: [
      { &quot;hostPath&quot;: &quot;/run/nvidia-fabricmanager/socket&quot;,
        &quot;containerPath&quot;: &quot;/run/nvidia-fabricmanager/socket&quot;,
        &quot;options&quot;: [ &quot;ro&quot;, &quot;nosuid&quot;, &quot;nodev&quot;, &quot;bind&quot;, &quot;noexec&quot; ] },
      { &quot;hostPath&quot;: &quot;/usr/bin/nvidia-smi&quot;,
        &quot;containerPath&quot;: &quot;/usr/bin/nvidia-smi&quot;,
        &quot;options&quot;: [ &quot;ro&quot;, &quot;nosuid&quot;, &quot;nodev&quot;, &quot;bind&quot; ] },
      { &quot;hostPath&quot;: &quot;/usr/lib/x86_64-linux-gnu/libcuda.so.535.161.08&quot;,
        &quot;containerPath&quot;: &quot;/usr/lib/x86_64-linux-gnu/libcuda.so.535.161.08&quot;,
        &quot;options&quot;: [ &quot;ro&quot;, &quot;nosuid&quot;, &quot;nodev&quot;, &quot;bind&quot; ] } ]
    &quot;hooks&quot;: [
      { &quot;hookName&quot;: &quot;createContainer&quot;,
        &quot;path&quot;: &quot;/usr/bin/nvidia-ctk&quot;,
        &quot;args&quot;: [
          &quot;nvidia-ctk&quot;,
          &quot;hook&quot;, &quot;update-ldcache&quot;,
          &quot;--folder&quot;, &quot;/usr/lib/x86_64-linux-gnu&quot; ] } ] }
}
</pre>
<p>This specifies:</p> <dl> 
<dt>1.</dt> 
<dd>A single resource (CDI “device”) named <b>foo</b>, of kind <b>nvidia.com/gpu</b>, comprising:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Two device files to be made available in the container, <b>/dev/nvidia0</b> and <b>/dev/dri/card0</b>.</dd> 
<dt>2.</dt> 
<dd>One symlink to create inside the container, <b>/dev/by-path/pci-0000:07:00.0-card</b> → <b>../card0</b>.</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>A set of container changes to be made once regardless of which resources are selected (this example has just one resource, but real spec files typically have several), comprising:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>One environment variable to set, <b>NVIDIA_VISIBLE_DEVICES</b>.</dd> 
<dt>2.</dt> 
<dd>Two device files to be made available in the container, <b>/dev/nvidia-modeset</b> and <b>/dev/nvidiactl</b>.</dd> 
<dt>3.</dt> 
<dd>Three bind-mounts from the host into the container: a socket (<b>/run/nvidia-fabricmanager/socket</b>), executable (<b>nvidia-smi</b>), and shared library (<b>libcuda.so.535.161.08</b>).</dd> 
<dt>4.</dt> 
<dd>One hook that updates the container’s linker cache, scanning only guest directory <b>/usr/lib/x86_64-linux-gnu</b>.</dd>
</dl>
<h3>Charliecloud’s implementation</h3>
<p>Our CDI implementation differs from others in some important ways, though we believe Charliecloud is still compliant. These stem from fundamental properties of Charliecloud that clash with CDI assumptions as well as design choices. This section lists the differences that should have meaningful implications for users.</p> <dl> 
<dt>1.</dt> 
<dd>Host <b>/dev</b> is bind-mounted into the guest (at the same path); therefore, all of the host’s device files and ancillary files (e.g., symlinks under <b>/dev</b>) are available in a Charliecloud container regardless of CDI. For this reason:</dd>
</dl> <ul> <li>We ignore the <b>devices</b> field and everything within it, as well as <b>containerEdits/deviceNodes</b>.</li> <li>Resources are only selectable by kind, not individually. See below for details.</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>Charliecloud is fully unprivileged; therefore, only a subset of mount options are available. For this reason:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Elements of <b>mounts</b> that do not include <b>bind</b>, or <b>rbind</b>, in <b>options</b> are skipped.</dd>
</dl>
<p>(<b>rbind</b> is treated as a synonym for <b>bind</b>; we use <b>MS_BIND | MS_REC</b> for both) (we haven’t yet seen any mounts in a resource file without <b>bind</b> or <b>rbind</b>)</p>
<dl> 
<dt>3.</dt> 
<dd>The container’s ld cache is automatically updated for mounts targeting files that appear to be shared object libraries; thus, hooks to run <b>ldconfig</b> are unnecessary and ignored.</dd> 
<dt>4.</dt> 
<dd>We chose to interpret CDI resource files as <i>fully</i> prescriptive, rather than mostly prescriptive plus hook programs. For this reason:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Hooks (<b>containerEdits/hooks</b>) are interpreted as statements implemented by Charliecloud, like the rest of the resource file, rather than running the actual hook program. See below for details on actual hooks.</dd>
</dl>
<p>We recognize the brittleness and are monitoring the situation. However, we have not yet encountered any hooks that are both useful under Charliecloud and (in our view) merit an external program.</p>
<dl> 
<dt>5.</dt> 
<dd>We try hard to minimize dependencies, and any YAML resource file could be easily converted to JSON (e.g., with yq &lt;https://mikefarah.gitbook.io/yq/usage/convert&gt;). Therefore, <b>ch-run</b> has no YAML parser. For this reason:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Only JSON resource files are supported.</dd>
</dl>
<dl> 
<dt>6.</dt> 
<dd>Large numbers of bind-mounts with possibly-long names clutter listings (e.g., <b>/proc/mounts</b> or <b>findmnt(1)</b>) and in the extreme may cause functionality or performance problems. Resource specification files tend to declare lots of bind-mounts; e.g. the spec for one of our not-that-large systems declares 47 mounts, one per host file. For this reason:</dd>
</dl> <ul> <li>Any given mount target may be a symlink into some collective mount point, rather than an actual mount point, to reduce the number of mounts.</li> <li>Additional files and directories may appear in the container via these collective mounts. However, they are in locations that should not affect containerized applications, and as always filesystem permissions will be enforced.</li>
</ul>
<dl> 
<dt>7.</dt> 
<dd>CDI resources can set environment variables, but this only one way that <b>ch-run</b> can (un)set variables. For this reason:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Environment variables are set in the order that CDI options appear on the command line relative to other user-specified environment options, e.g. <b>--set-env</b> and <b>--unset-env</b>. See Environment variables below for details.</dd>
</dl>
<h3>Hooks</h3> <h3>Behavior summary</h3>
<p>Presently, CDI hooks fall into three categories for Charliecloud:</p> <dl> 
<dt>1.</dt> 
<dd><b>Known hooks that we need</b>, with behavior emulated internally (i.e, <b>ch-run</b> does what the hook needs, adapted for Charliecloud, rather than running the hook).</dd> 
<dt>2.</dt> 
<dd><b>Known hooks that we don’t need</b>; we ignore these quietly (i.e., logged but a level hidden by default).</dd> 
<dt>3.</dt> 
<dd><b>Unknown hooks.</b> We warn about these, because they need to be either moved into one of the first to categories or actually run. (That is, we’re still figuring out what’s needed for Charliecloud here.)</dd>
</dl><p>The next two sections document known hooks.</p>
<p><b>Note:</b></p> <p>nVidia Container Toolkit &lt;https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html&gt; CDI hooks can be spelled either &lt;https://github.com/NVIDIA/nvidia-container-toolkit/issues/435&gt; <b>nvidia-ctk hook</b> (two words) or <b>nvidia-cdi-hook</b> (one word, different acronym). We treat the two spellings the same.</p><h3>Emulated hooks</h3> <dl> 
<dt>1.</dt> 
<dd><b>nvidia-cdi-hook update-ldcache</b>. This hook updates the container’s linker cache (i.e., <b>/etc/ld.so.cache</b>), notably using &lt;https://github.com/cncf-tags/container-device-interface/issues/203#issuecomment-2117628618&gt; the <i>host’s</i> <b>ldconfig</b>. For now at least, we instead use the <i>container’s</i> <b>ldconfig</b>, the reasoning being that (1) the container’s linker updating its own cache is lower-risk compatibility wise and (2) it seems unlikely that an image would be compatible with nVidia libraries and have a linker cache but no <b>ldconfig</b> executable. <p>If the image has no <b>ldconfig</b>, <b>ch-run</b> exits with an error and the container does not run. This indicates the assumption above is false, so please report this error as a bug.</p> </dd>
</dl><h3>Ignored hooks</h3> <dl> 
<dt>1.</dt> 
<dd><b>nvidia-cdi-hook create-symlinks</b>. This creates one or more symlinks. In our experience, the links created already exist in the host’s <b>/dev</b> or are created by <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a>(8)</b>.</dd> 
<dt>2.</dt> 
<dd><b>nvidia-cdi-hook chmod</b>. This changes file permissions, but in unprivileged Charliecloud containers, the invoking user will already have access to all appropriate files.</dd> 
<dt>3.</dt> 
<dd><b>nvidia-cdi-hook enable-cuda-compat</b>. This is for CUDA Forward Compatibility &lt;https://docs.nvidia.com/deploy/cuda-compatibility/#forward-compatibility-support-across-major-toolkit-versions&gt;, which lets you use a <b>libcuda.so</b> and CUDA build-time libraries that are newer than the kernel module (<b>nvidia.ko</b>). For example: (1) host has older CUDA kernel module 10.1, (2) container built with newer 11.0, (3) host has a newer <b>libcuda.so</b> 11.0 from somewhere. This would let us run new containers on old hosts, which seemed like a deferrable use case.</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2>
<p>Unlike most other implementations, <b>ch-run</b>’s baseline for the container environment is to pass through the host environment unaltered. From this starting point, the environment is altered in this order:</p> <dl> 
<dt>1.</dt> 
<dd><b>$HOME</b>, <b>$PATH</b>, and <b>$TMPDIR</b> are adjusted to avoid common breakage (see below).</dd> 
<dt>2.</dt> 
<dd>User-specified changes are executed in the order they appear on the command line (i.e., <b>-d</b>/<b>--devices</b>, <b>--device</b>, <b>--set-env</b>, and <b>--unset-env</b>, some of which can appear multiple times).</dd> 
<dt>3.</dt> 
<dd><b>$CH_RUNNING</b> is set.</dd>
</dl><h3>Built-in environment changes</h3>
<p>Prior to user changes, i.e. can be altered by the user:</p> <dl> 
<dt><b><b>$HOME</b></b></dt> 
<dd>If <b>--home</b> is specified, then your home directory is bind-mounted into the guest at <b>/home/$USER</b>. If you also have a different home directory path on the host, an inherited <b>$HOME</b> will be incorrect inside the guest, which confuses lots of software, notably Spack. Thus, with <b>--home</b>, <b>$HOME</b> is set to <b>/home/$USER</b> (by default, it is unchanged.)</dd> 
<dt><b><b>$PATH</b></b></dt> 
<dd>We append <b>/bin</b> to <b>$PATH</b> if it’s not already present. This is because newer Linux distributions replace some root-level directories, such as <b>/bin</b>, with symlinks to their counterparts in <b>/usr</b>. Some of these distributions (e.g., Fedora 24) have also dropped <b>/bin</b> from the default <b>$PATH</b>. This is a problem when the guest OS does <i>not</i> have a merged <b>/usr</b> (e.g., Debian 8 “Jessie”). <p>Further reading:</p> </dd>
</dl> <ul> <li>The case for the /usr Merge &lt;https://www.freedesktop.org/wiki/Software/systemd/TheCaseForTheUsrMerge/&gt;</li> <li>Fedora &lt;https://fedoraproject.org/wiki/Features/UsrMove&gt;</li> <li>Debian &lt;https://wiki.debian.org/UsrMerge&gt;</li>
</ul>
<dl> 
<dt><b><b>$TMPDIR</b></b></dt> 
<dd>Unset, because this is almost certainly a host path, and that host path is made available in the guest at <b>/tmp</b> unless <b>--private-tmp</b> is given.</dd>
</dl><p>After user changes, i.e. cannot be altered by the user with <b>ch-run</b>:</p> <dl> 
<dt><b><b>$CH_RUNNING</b></b></dt> 
<dd>Set to <b>Weird Al Yankovic</b>. While a process can figure out that it’s in an unprivileged container and what namespaces are active without this hint, that can be messy, and there is no way to tell that it’s a <i>Charliecloud</i> container specifically. This variable makes such a test simple and well-defined.</dd>
</dl><h3>Setting variables with <b>--set-env</b> or <b>--set-env0</b></h3>
<p>The purpose of these two options is to set environment variables within the container. Values given replace any already in the environment (i.e., inherited from the host shell) or set by earlier uses of the options. These flags take an optional argument with two possible forms:</p> <dl> 
<dt>1.</dt> 
<dd><b>If the argument contains an equals sign</b> (<b>=</b>, ASCII 61), that sets an environment variable directly. For example, to set <b>FOO</b> to the string value <b>bar</b>:</dd>
</dl> 
<pre>$ ch-run --set-env=FOO=bar ...
</pre>
<p>Single straight quotes around the value (<b>'</b>, ASCII 39) are stripped, though be aware that both single and double quotes are also interpreted by the shell. For example, this example is similar to the prior one; the double quotes are removed by the shell and the single quotes are removed by <b>ch-run</b>:</p> 
<pre>$ ch-run --set-env=&quot;'BAZ=qux'&quot; ...
</pre>
<dl> 
<dt>2.</dt> 
<dd><b>If the argument does not contain an equals sign</b>, it is a host path to a file containing zero or more variables using the same syntax as above (except with no prior shell processing). <p>With <b>--set-env</b>, this file contains a sequence of assignments separated by newline (<b>n</b> or ASCII 10); with <b>--set-env0</b>, the assignments are separated by the null byte (i.e., <b>0</b> or ASCII 0). Empty assignments are ignored, and no comments are interpreted. (This syntax is designed to accept the output of <b>printenv</b> and be easily produced by other simple mechanisms.) The file need not be seekable.</p> <p>For example:</p> </dd>
</dl> 
<pre>$ cat /tmp/env.txt
FOO=bar
BAZ='qux'
$ ch-run --set-env=/tmp/env.txt ...
</pre>
<p>For directory images only (because the file is read before containerizing), guest paths can be given by prepending the image path.</p>
<dl> 
<dt>3.</dt> 
<dd><b>If there is no argument</b>, the file <b>/ch/environment</b> within the image is used. This file is commonly populated by <b>ENV</b> instructions in the Dockerfile. For example, equivalently to form 2:</dd>
</dl> 
<pre>$ cat Dockerfile
[...]
ENV FOO=bar
ENV BAZ=qux
[...]
$ ch-image build -t foo .
$ ch-convert foo /var/tmp/foo.sqfs
$ ch-run --set-env /var/tmp/foo.sqfs -- ...
</pre>
<p>(Note the image path is interpreted correctly, not as the <b>--set-env</b> argument.)</p>
<p>At present, there is no way to use files other than <b>/ch/environment</b> within SquashFS images.</p><p>Environment variables are expanded for values that look like search paths, unless <b>--env-no-expand</b> is given prior to <b>--set-env</b>. In this case, the value is a sequence of zero or more possibly-empty items separated by colon (<b>:</b>, ASCII 58). If an item begins with dollar sign (<b>$</b>, ASCII 36), then the rest of the item is the name of an environment variable. If this variable is set to a non-empty value, that value is substituted for the item; otherwise (i.e., the variable is unset or the empty string), the item is deleted, including a delimiter colon. The purpose of omitting empty expansions is to avoid surprising behavior such as an empty element in <b>$PATH</b> meaning the current directory &lt;https://devdocs.io/bash/bourne-shell-variables#PATH&gt;.</p>
<p>For example, to set <b>HOSTPATH</b> to the search path in the current shell (this is expanded by <b>ch-run</b>, though letting the shell do it happens to be equivalent):</p> 
<pre>$ ch-run --set-env='HOSTPATH=$PATH' ...
</pre>
<p>To prepend <b>/opt/bin</b> to this current search path:</p> 
<pre>$ ch-run --set-env='PATH=/opt/bin:$PATH' ...
</pre>
<p>To prepend <b>/opt/bin</b> to the search path set by the Dockerfile, as retrieved from guest file <b>/ch/environment</b> (here we really cannot let the shell expand <b>$PATH</b>):</p> 
<pre>$ ch-run --set-env --set-env='PATH=/opt/bin:$PATH' ...
</pre>
<p>Examples of valid assignment, assuming that environment variable <b>BAR</b> is set to <b>bar</b> and <b>UNSET</b> is unset or set to the empty string:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Assignment</td> <td style="border-right-style: solid;">Name</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=bar</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>bar</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=bar=baz</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>bar=baz</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FLAGS=-march=foo -mtune=bar</b></td> <td style="border-right-style: solid;"><b>FLAGS</b></td> <td><b>-march=foo -mtune=bar</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FLAGS='-march=foo -mtune=bar'</b></td> <td style="border-right-style: solid;"><b>FLAGS</b></td> <td><b>-march=foo -mtune=bar</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=$BAR</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>bar</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=$BAR:baz</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>bar:baz</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td>empty string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=$UNSET</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td>empty string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=baz:$UNSET:qux</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>baz:qux</b> (not <b>baz::qux</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=:bar:baz::</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>:bar:baz::</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=''</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td>empty string</td> </tr> <tr> <td style="border-right-style: solid;"><b>FOO=''''</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td><b>''</b> (two single quotes)</td> </tr>
</table>
<p>Example invalid assignments:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Assignment</td> <td>Problem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO bar</b></td> <td>no equals separator</td> </tr> <tr> <td style="border-right-style: solid;"><b>=bar</b></td> <td>name cannot be empty</td> </tr>
</table>
<p>Example valid assignments that are probably not what you want:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Assignment</td> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Value</td> <td>Problem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=&quot;bar&quot;</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td style="border-right-style: solid;"><b>&quot;bar&quot;</b></td> <td>double quotes aren’t stripped</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=bar # baz</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td style="border-right-style: solid;"><b>bar # baz</b></td> <td>comments not supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO=bartbaz</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td style="border-right-style: solid;"><b>bartbaz</b></td> <td>backslashes are not special</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>​ FOO=bar</b></td> <td style="border-right-style: solid;"><b>​ FOO</b></td> <td style="border-right-style: solid;"><b>bar</b></td> <td>leading space in key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FOO= bar</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td style="border-right-style: solid;"><b>​ bar</b></td> <td>leading space in value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$FOO=bar</b></td> <td style="border-right-style: solid;"><b>$FOO</b></td> <td style="border-right-style: solid;"><b>bar</b></td> <td>variables not expanded in key</td> </tr> <tr> <td style="border-right-style: solid;"><b>FOO=$BAR baz:qux</b></td> <td style="border-right-style: solid;"><b>FOO</b></td> <td style="border-right-style: solid;"><b>qux</b></td> <td>variable <b>BAR baz</b> not set</td> </tr>
</table> <h3>Removing variables with <b>--unset-env</b></h3>
<p>The purpose of <b>--unset-env=GLOB</b> is to remove unwanted environment variables. The argument <b>GLOB</b> is a glob pattern (dialect &lt;http://man7.org/linux/man-pages/man3/fnmatch.3.html&gt; <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3)</b> with the <b>FNM_EXTMATCH</b> flag where supported); all variables with matching names are removed from the environment.</p>
<p><b>Warning:</b></p> <p>Because the shell also interprets glob patterns, if any wildcard characters are in <b>GLOB</b>, it is important to put it in single quotes to avoid surprises.</p><p><b>GLOB</b> must be a non-empty string.</p>
<p>Example 1: Remove the single environment variable <b>FOO</b>:</p> 
<pre>$ export FOO=bar
$ env | fgrep FOO
FOO=bar
$ ch-run --unset-env=FOO $CH_TEST_IMGDIR/chtest -- env | fgrep FOO
$
</pre>
<p>Example 2: Hide from a container the fact that it’s running in a Slurm allocation, by removing all variables beginning with <b>SLURM</b>. You might want to do this to test an MPI program with one rank and no launcher:</p> 
<pre>$ salloc -N1
$ env | egrep '^SLURM' | wc
   44      44    1092
$ ch-run $CH_TEST_IMGDIR/mpihello-openmpi -- /hello/hello
[... long error message ...]
$ ch-run --unset-env='SLURM*' $CH_TEST_IMGDIR/mpihello-openmpi -- /hello/hello
0: MPI version:
Open MPI v3.1.3, package: Open MPI root@c897a83f6f92 Distribution, ident: 3.1.3, repo rev: v3.1.3, Oct 29, 2018
0: init ok cn001.localdomain, 1 ranks, userns 4026532530
0: send/receive ok
0: finalize ok
</pre>
<p>Example 3: Clear the environment completely (remove all variables):</p> 
<pre>$ ch-run --unset-env='*' $CH_TEST_IMGDIR/chtest -- env
$
</pre>
<p>Example 4: Remove all environment variables <i>except</i> for those prefixed with either <b>WANTED_</b> or <b>ALSO_WANTED_</b>:</p> 
<pre>$ export WANTED_1=yes
$ export ALSO_WANTED_2=yes
$ export NOT_WANTED_1=no
$ ch-run --unset-env='!(WANTED_*|ALSO_WANTED_*)' $CH_TEST_IMGDIR/chtest -- env
WANTED_1=yes
ALSO_WANTED_2=yes
$
</pre>
<p>Note that some programs, such as shells, set some environment variables even if started with no init files:</p> 
<pre>$ ch-run --unset-env='*' $CH_TEST_IMGDIR/debian_9ch -- bash --noprofile --norc -c env
SHLVL=1
PWD=/
_=/usr/bin/env
$
</pre>
<h2>EXAMPLES</h2>
<p>Run the command <b>echo hello</b> inside a Charliecloud container using the unpacked image at <b>/data/foo</b>:</p> 
<pre>$ ch-run /data/foo -- echo hello
hello
</pre>
<p>Run an MPI job that can use CMA to communicate:</p> 
<pre>$ srun ch-run --join /data/foo -- bar
</pre>
<h2>SYSLOG</h2>
<p>By default, <b>ch-run</b> logs its command line to syslog &lt;https://en.wikipedia.org/wiki/Syslog&gt;. (This can be disabled by configuring with <b>--disable-syslog</b>.) This includes: (1) the invoking real UID, (2) the number of command line arguments, and (3) the arguments, separated by spaces. For example:</p> 
<pre>Dec 10 18:19:08 mybox ch-run: uid=1000 args=7: ch-run -v /var/tmp/00_tiny -- echo hello &quot;wor l}\$d&quot;
</pre>
<p>Logging is one of the first things done during program initialization, even before command line parsing. That is, almost all command lines are logged, even if erroneous, and there is no logging of program success or failure.</p>
<p>Arguments are serialized with the following procedure. The purpose is to provide a human-readable reconstruction of the command line while also allowing each argument to be recovered byte-for-byte.</p> <ul> <li>If an argument contains only printable ASCII bytes that are not whitespace, shell metacharacters, double quote (<b>&quot;</b>, ASCII 34 decimal), or backslash (<b>​</b>, ASCII 92), then log it unchanged.</li> <li>Otherwise, (a) enclose the argument in double quotes and (b) backslash-escape double quotes, backslashes, and characters interpreted by Bash (including POSIX shells) within double quotes.</li>
</ul>
<p>The verbatim command line typed in the shell cannot be recovered, because not enough information is provided to UNIX programs. For example, <b>echo  'foo'</b> is given to programs as a sequence of two arguments, <b>echo</b> and <b>foo</b>; the two spaces and single quotes are removed by the shell. The zero byte, ASCII NUL, cannot appear in arguments because it would terminate the string.</p> <h2>EXIT STATUS</h2>
<p>If the user command is started successfully and exits normally, <b>ch-run</b>’s exit status is that of the user command. Otherwise, the exit status is one of:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">31</td> <td>Miscellaneous <b>ch-run</b> failure other than the below</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">49</td> <td>Unable to start user command (i.e., <b>execvp(2)</b> failed)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">84</td> <td>SquashFUSE loop exited on signal before user command was complete</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">87</td> <td>Feature queried by <b>--feature</b> is not available</td> </tr> <tr> <td style="border-right-style: solid;">128 + <i>N</i></td> <td>User command killed by signal <i>N</i></td> </tr>
</table> <h2>REPORTING BUGS</h2>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>charliecloud(7)</p>
<p>Full documentation at: &lt;&lt;https://hpc.github.io/charliecloud&gt;&gt;</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
