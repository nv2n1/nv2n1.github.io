---
title: "ch-image(1)"
name: "ch-image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch-image/"
description: "ch-image – Build and manage images; completely unprivileged"
---

<p>ch-image – Build and manage images; completely unprivileged</p> <h2>SYNOPSIS</h2>
<pre><code>$ ch-image [...] build [-t TAG] [-f DOCKERFILE] [...] CONTEXT
$ ch-image [...] build-cache [...]
$ ch-image [...] delete IMAGE_GLOB [IMAGE_GLOB ...]
$ ch-image [...] gestalt [SELECTOR]
$ ch-image [...] import PATH IMAGE_REF
$ ch-image [...] list [-l] [IMAGE_REF]
$ ch-image [...] pull [...] IMAGE_REF [DEST_REF]
$ ch-image [...] push [--image DIR] IMAGE_REF [DEST_REF]
$ ch-image [...] reset
$ ch-image [...] undelete IMAGE_REF
$ ch-image { --help | --version }</code></pre><h2>DESCRIPTION</h2>
<p><b>ch-image</b> is a tool for building and manipulating container images, but not running them (for that you want <b>ch-run</b>). It is completely unprivileged, with no setuid/setgid/setcap helpers. Many operations can use caching for speed. The action to take is specified by a sub-command.</p>
<p>Options that print brief information and then exit:</p> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit successfully. If specified before the sub-command, print general help and list of sub-commands; if after the sub-command, print help specific to that sub-command.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version number and exit successfully.</dd>
</dl>
<p>Common options placed before or after the sub-command:</p> <dl> 
<dt><b><b>-a</b>, <b>--arch ARCH</b></b></dt> 
<dd>Use <b>ARCH</b> for architecture-aware registry operations. (See section “Architecture” below for details.)</dd> 
<dt><b><b>--always-download</b></b></dt> 
<dd>Download all files when pulling, even if they are already in builder storage. Note that <b>ch-image pull</b> will always retrieve the most up-to-date image; this option is mostly for debugging.</dd> 
<dt><b><b>--auth</b></b></dt> 
<dd>Authenticate with the remote repository, then (if successful) make all subsequent requests in authenticated mode. For most subcommands, the default is to never authenticate, i.e., make all requests anonymously. The exception is <b>push</b>, which implies <b>--auth</b>.</dd> 
<dt><b><b>--break MODULE:LINE</b></b></dt> 
<dd>Set a PDB &lt;https://docs.python.org/3/library/pdb.html&gt; breakpoint at line number <b>LINE</b> of module named <b>MODULE</b> (typically the filename with <b>.py</b> removed, or <b>__main__</b> for <b>ch-image</b> itself). That is, a PDB debugger shell will open before executing the specified line. <p>This is accomplished by re-parsing the module, injecting <b>import</b> <b>pdb; pdb.set_trace()</b> into the parse tree, re-compiling the tree, and replacing the module’s code with the result. This has various gotchas, including (1) module-level code in the target module is executed twice, (2) the option is parsed with bespoke early code so command line argument parsing itself can be debugged, (3) breakpoints on function definition will trigger while the module is being re-executed, not when the function is called (break on the first line of the function body instead), and (4) other weirdness we haven’t yet characterized.</p> </dd> 
<dt><b><b>--cache</b></b></dt> 
<dd>Enable build cache. Default if a sufficiently new Git is available. See section Build cache for details.</dd> 
<dt><b><b>--cache-large SIZE</b></b></dt> 
<dd>Set the cache’s large file threshold to <b>SIZE</b> MiB, or <b>0</b> for no large files, which is the default. Values greater than zero can speed up many builds but can also cause performance degradation. <b>Experimental.</b> See section Large file threshold for details.</dd> 
<dt><b><b>--debug</b></b></dt> 
<dd>Add a stack trace to fatal error hints. This can also be done by setting the environment variable <b>CH_IMAGE_DEBUG</b>.</dd> 
<dt><b><b>--no-cache</b></b></dt> 
<dd>Disable build cache. Default if a sufficiently new Git is not available. This option turns off the cache completely; if you want to re-execute a Dockerfile and store the new results in cache, use <b>--rebuild</b> instead.</dd> 
<dt><b><b>--no-lock</b></b></dt> 
<dd>Disable storage directory locking. This lets you run as many concurrent <b>ch-image</b> instances as you want against the same storage directory, which risks corruption but may be OK for some workloads.</dd> 
<dt><b><b>--no-xattrs</b></b></dt> 
<dd>Enforce default handling of xattrs, i.e. do not save them in the build cache or restore them on rebuild. This is the default, but the option is provided to override the <b>$CH_XATTRS</b> environment variable.</dd> 
<dt><b><b>--password-many</b></b></dt> 
<dd>Re-prompt the user every time a registry password is needed.</dd> 
<dt><b><b>--profile</b></b></dt> 
<dd>Dump profile to files <b>/tmp/chofile.p</b> (<b>cProfile</b> dump format) and <b>/tmp/chofile.txt</b> (text summary). You can convert the former to a PDF call graph with <b>gprof2dot -f pstats /tmp/chofile.p</b> <b>| dot -Tpdf -o /tmp/chofile.pdf</b>. This excludes time spend in subprocesses. Profile data should still be written on fatal errors, but not if the program crashes.</dd> 
<dt><b><b>-q, --quiet</b></b></dt> 
<dd>Be quieter; can be repeated. Incompatible with <b>-v</b> and suppresses <b>--debug</b> regardless of option order. See the FAQ entry on verbosity for details.</dd> 
<dt><b><b>--rebuild</b></b></dt> 
<dd>Execute all instructions, even if they are build cache hits, except for <b>FROM</b> which is retrieved from cache on hit.</dd> 
<dt><b><b>-s</b>, <b>--storage DIR</b></b></dt> 
<dd>Set the storage directory (see below for important details).</dd> 
<dt><b><b>--tls-no-verify</b></b></dt> 
<dd>Don’t verify TLS certificates of the repository. (Do not use this option unless you understand the risks.)</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Print extra chatter; can be repeated. See the FAQ entry on verbosity for details.</dd> 
<dt><b><b>--xattrs</b></b></dt> 
<dd>Save xattrs and ACLs in the build cache, and restore them when rebuilding from the cache.</dd>
</dl>
<h2>ARCHITECTURE</h2>
<p>Charliecloud provides the option <b>--arch ARCH</b> to specify the architecture for architecture-aware registry operations. The argument <b>ARCH</b> can be: (1) <b>yolo</b>, to bypass architecture-aware code and use the registry’s default architecture; (2) <b>host</b>, to use the host’s architecture, obtained with the equivalent of <b>uname -m</b> (default if <b>--arch</b> not specified); or (3) an architecture name. If the specified architecture is not available, the error message will list which ones are.</p>
<p><b>Notes:</b></p> <dl> 
<dt>1.</dt> 
<dd><b>ch-image</b> is limited to one image per image reference in builder storage at a time, regardless of architecture. For example, if you say <b>ch-image pull --arch=foo baz</b> and then <b>ch-image</b> <b>pull --arch=bar baz</b>, builder storage will contain one image called “baz”, with architecture “bar”.</dd> 
<dt>2.</dt> 
<dd>Images’ default architecture is usually <b>amd64</b>, so this is usually what you get with <b>--arch=yolo</b>. Similarly, if a registry image is architecture-unaware, it will still be pulled with <b>--arch=amd64</b> and <b>--arch=host</b> on x86-64 hosts (other host architectures must specify <b>--arch=yolo</b> to pull architecture-unaware images).</dd> 
<dt>3.</dt> 
<dd><b>uname -m</b> and image registries often use different names for the same architecture. For example, what <b>uname -m</b> reports as “x86_64” is known to registries as “amd64”. <b>--arch=host</b> should translate if needed, but it’s useful to know this is happening. Directly specified architecture names are passed to the registry without translation.</dd> 
<dt>4.</dt> 
<dd>Registries treat architecture as a pair of items, architecture and sometimes variant (e.g., “arm” and “v7”). Charliecloud treats architecture as a simple string and converts to/from the registry view transparently.</dd>
</dl><h2>AUTHENTICATION</h2>
<p>Charliecloud does not have configuration files; thus, it has no separate <b>login</b> subcommand to store secrets. Instead, Charliecloud will prompt for a username and password when authentication is needed. Note that some repositories refer to the secret as something other than a “password”; e.g., GitLab calls it a “personal access token (PAT)”, Quay calls it an “application token”, and nVidia NGC calls it an “API token”.</p>
<p>For non-interactive authentication, you can use environment variables <b>CH_IMAGE_USERNAME</b> and <b>CH_IMAGE_PASSWORD</b>. Only do this if you fully understand the implications for your specific use case, because it is difficult to securely store secrets in environment variables.</p>
<p>By default for most subcommands, all registry access is anonymous. To instead use authenticated access for everything, specify <b>--auth</b> or set the environment variable <b>$CH_IMAGE_AUTH=yes</b>. The exception is <b>push</b>, which always runs in authenticated mode. Even for pulling public images, it can be useful to authenticate for registries that have per-user rate limits, such as Docker Hub &lt;https://docs.docker.com/docker-hub/download-rate-limit/&gt;. (Older versions of Charliecloud started with anonymous access, then tried to upgrade to authenticated if it seemed necessary. However, this turned out to be brittle; see issue #1318 &lt;https://github.com/hpc/charliecloud/issues/1318&gt;.)</p>
<p>The username and password are remembered for the life of the process and silently re-offered to the registry if needed. One case when this happens is on push to a private registry: many registries will first offer a read-only token when <b>ch-image</b> checks if something exists, then re-authenticate when upgrading the token to read-write for upload. If your site uses one-time passwords such as provided by a security device, you can specify <b>--password-many</b> to provide a new secret each time.</p>
<p>These values are not saved persistently, e.g. in a file. Note that we do use normal Python variables for this information, without pinning them into physical RAM with <a href="/docs/linux/man/2-mlock/">mlock</a>(2) &lt;https://man7.org/linux/man-pages/man2/mlock.2.html&gt; or any other special treatment, so we cannot guarantee they will never reach non-volatile storage.</p> <dl> 
<dt>Technical details</dt> 
<dd> <p>Most registries use something called Bearer authentication &lt;https://datatracker.ietf.org/doc/html/rfc6750&gt;, where the client (e.g., Charliecloud) includes a <i>token</i> in the headers of every HTTP request.</p> <p>The authorization dance is different from the typical UNIX approach, where there is a separate login sequence before any content requests are made. The client starts by simply making the HTTP request it wants (e.g., to <b>GET</b> an image manifest), and if the registry doesn’t like the client’s token (or if there is no token because the client doesn’t have one yet), it replies with HTTP 401 Unauthorized, but crucially it also provides instructions in the response header on how to get a token. The client then follows those instructions, obtains a token, re-tries the request, and (hopefully) all is well. This approach also allows a client to upgrade a token if needed, e.g. when transitioning from asking if a layer exists to uploading its content.</p> <p>The distinction between Charliecloud’s anonymous mode and authenticated modes is that it will only ask for anonymous tokens in anonymous mode and authenticated tokens in authenticated mode. That is, anonymous mode does involve an authentication procedure to obtain a token, but this “authentication” is done anonymously. (Yes, it’s confusing.)</p> <p>Registries also often reply HTTP 401 when an image does not exist, rather than the seemingly more correct HTTP 404 Not Found. This is to avoid information leakage about the existence of images the client is not allowed to pull, and it’s why Charliecloud never says an image simply does not exist.</p> </dd>
</dl>
<h2>STORAGE DIRECTORY</h2>
<p><b>ch-image</b> maintains state using normal files and directories located in its <i>storage directory</i>; contents include various caches and temporary images used for building.</p>
<p>In descending order of priority, this directory is located at:</p> <dl> 
<dt><b><b>-s</b>, <b>--storage DIR</b></b></dt> 
<dd>Command line option.</dd> 
<dt><b><b>$CH_IMAGE_STORAGE</b></b></dt> 
<dd>Environment variable. The path must be absolute, because the variable is likely set in a very different context than when it’s used, which seems error-prone on what a relative path is relative to.</dd> 
<dt><b><b>/var/tmp/$USER.ch</b></b></dt> 
<dd>Default. (Previously, the default was <b>/var/tmp/$USER/ch-image</b>. If a valid storage directory is found at the old default path, <b>ch-image</b> tries to move it to the new default path.)</dd>
</dl>
<p>Unlike many container implementations, there is no notion of storage drivers, graph drivers, etc., to select and/or configure.</p>
<p>The storage directory can reside on any single filesystem (i.e., it cannot be split across multiple filesystems). However, it contains lots of small files and metadata traffic can be intense. For example, the Charliecloud test suite uses approximately 400,000 files and directories in the storage directory as of this writing. Place it on a filesystem appropriate for this; tmpfs’es such as <b>/var/tmp</b> are a good choice if you have enough RAM (<b>/tmp</b> is not recommended because <b>ch-run</b> bind-mounts it into containers by default).</p>
<p>While you can currently poke around in the storage directory and find unpacked images runnable with <b>ch-run</b>, this is not a supported use case. The supported workflow uses <b>ch-convert</b> to obtain a packed image; see the tutorial for details.</p>
<p>The storage directory format changes on no particular schedule. <b>ch-image</b> is normally able to upgrade directories produced by a given Charliecloud version up to one year after that version’s release. Upgrades outside this window and downgrades are not supported. In these cases, <b>ch-image</b> will refuse to run until you delete and re-initialize the storage directory with <b>ch-image reset</b>.</p>
<p><b>Warning:</b></p> <p>Network filesystems, especially Lustre, are typically bad choices for the storage directory. This is a site-specific question and your local support will likely have strong opinions.</p><h2>BUILD CACHE</h2> <h3>Overview</h3>
<p>Subcommands that create images, such as <b>build</b> and <b>pull</b>, can use a build cache to speed repeated operations. That is, an image is created by starting from the empty image and executing a sequence of instructions, largely Dockerfile instructions but also some others like “pull” and “import”. Some instructions are expensive to execute (e.g., <b>RUN wget</b> <b>http://slow.example.com/bigfile</b> or transferring data billed by the byte), so it’s often cheaper to retrieve their results from cache instead.</p>
<p>The build cache uses a relatively new Git under the hood; see the installation instructions for version requirements. Charliecloud implements workarounds for Git’s various storage limitations, so things like file metadata and Git repositories within the image should work. <b>Important exception</b>: No files named <b>.git*</b> or other Git metadata are permitted in the image’s root directory.</p>
<p>Extended attributes &lt;https://man7.org/linux/man-pages/man7/xattr.7.html&gt; (xattrs) are ignored by the build cache by default. Cache support for xattrs belonging to unprivileged xattr namespaces (e.g. <b>user</b>) can be enabled by specifying the <b>--xattrs</b> option or by setting the <b>CH_XATTRS</b> environment variable. If <b>CH_XATTRS</b> is set, you override it with <b>--no-xattrs</b>. <b>Note that extended attributes in privileged xattr</b> <b>namespaces (e.g. :code:`trusted`) cannot be read by :code:`ch-image` and will</b> <b>always be lost without warning.</b></p>
<p>The cache has three modes: <i>enabled</i>, <i>disabled</i>, and a hybrid mode called <i>rebuild</i> where the cache is fully enabled for <b>FROM</b> instructions, but all other operations re-execute and re-cache their results. The purpose of <i>rebuild</i> is to do a clean rebuild of a Dockerfile atop a known-good base image.</p>
<p>Enabled mode is selected with <b>--cache</b> or setting <b>$CH_IMAGE_CACHE</b> to <b>enabled</b>, disabled mode with <b>--no-cache</b> or <b>disabled</b>, and rebuild mode with <b>--rebuild</b> or <b>rebuild</b>. The default mode is <i>enabled</i> if an appropriate Git is installed, otherwise <i>disabled</i>.</p> <h3>Compared to other implementations</h3>
<p><b>Note:</b></p> <p>This section is a lightly edited excerpt from our paper “Charliecloud’s layer-free, Git-based container build cache &lt;https://arxiv.org/abs/2309.00166&gt;”.</p><p>Existing tools such as Docker and Podman implement their build cache with a layered (union) filesystem such as OverlayFS &lt;https://github.com/torvalds/linux/blob/af5f239/Documentation/filesystems/overlayfs.rst&gt; or FUSE-OverlayFS &lt;https://github.com/containers/fuse-overlayfs/tree/v1.12&gt; and tar archives to represent the content of each layer; this approach is standardized by OCI &lt;https://github.com/opencontainers/image-spec/blob/63b8bd0/spec.md&gt;. The layered cache works, but it has drawbacks in three critical areas:</p> <dl> 
<dt>1.</dt> 
<dd><b>Diff format.</b> The tar format is poorly standardized and not designed for diffs &lt;https://www.cyphar.com/blog/post/20190121-ociv2-images-i-tar&gt;. Notably, tar cannot represent file deletion. The workaround used for OCI layers is specially named <i>whiteout</i> files, which means the tar archives cannot be unpacked by standard UNIX tools and require special container-specific processing.</dd> 
<dt>2.</dt> 
<dd><b>Cache overhead.</b> Each time a Dockerfile instruction is started, a new overlay filesystem is mounted atop the existing layer stack. File metadata operations in the instruction then start at the top layer and descend the stack until the layer containing the desired file is reached. The cost of these operations is therefore proportional to the number of layers, i.e., the number of instructions between the empty root image and the instruction being executed. This results in a best practice &lt;https://docs.docker.com/develop/develop-images/dockerfile_best-practices/&gt; of large, complex instructions to minimize their number, which can conflict with simpler, more numerous instructions the user might prefer.</dd> 
<dt>3.</dt> 
<dd><b>De-duplication.</b> Identical files on layers with an ancestry relationship (i.e., instruction <i>A</i> precedes <i>B</i> in a build) are stored only once. However, identical files on layers without this relationship are stored multiple times. For example, if instructions <i>B</i> and <i>B’</i> both follow <i>A</i> — perhaps because <i>B</i> was modified and the image rebuilt — then any files created by both <i>B</i> and <i>B’</i> will be stored twice. <p>Also, similar files are never de-duplicated, regardless of ancestry. For example, if instruction <i>A</i> creates a file and subsequently instruction <i>B</i> modifies a single bit in that file, both versions are stored in their entirety.</p> </dd>
</dl><p>Our Git-based cache addresses the three drawbacks: (1) Git is purpose-built to store changing directory trees, (2) cache overhead is imposed only at instruction commit time, and (3) Git de-duplicates both identical and similar files. Also, it is based on an extremely widely used tool that enjoys development support from well-resourced actors, in particular on scaling (e.g., Microsoft’s large-repository accelerator Scalar &lt;https://devblogs.microsoft.com/devops/introducing-scalar/&gt; was recently merged into Git &lt;https://github.blog/2022-10-03-highlights-from-git-2-38/&gt;).</p>
<p>In addition to these structural advantages, performance experiments reported in our paper above show that the Git-based approach is as good as (and sometimes better than) overlay-based caches. On build time, the two approaches are broadly similar, with one or the other being faster depending on context. Both had performance problems on NFS. Notably, however, the Git-based cache was much faster for a 129-instruction Dockerfile. On disk usage, the winner depended on the condition. For example, we saw the layered cache storing large sibling layers redundantly; on the other hand, the Git-based cache has some obvious redundancies as well, and one must compact it for full de-duplication benefit. However, Git’s de-duplication was quite effective in some conditions and we suspect will prove even better in more realistic scenarios.</p>
<p>That is, we believe our results show that the Git-based build cache is highly competitive with the layered approach, with no obvious inferiority so far and hints that it may be superior on important dimensions. We have ongoing work to explore these questions in more detail.</p> <h3>De-duplication and garbage collection</h3>
<p>Charliecloud’s build cache takes advantage of Git’s file de-duplication features. This operates across the entire build cache, i.e., files are de-duplicated no matter where in the cache they are found or the relationship between their container images. Files are de-duplicated at different times depending on whether they are identical or merely similar.</p>
<p><i>Identical</i> files are de-duplicated at <b>git add</b> time; in <b>ch-image build</b> terms, that’s upon committing a successful instruction. That is, it’s impossible to store two files with the same content in the build cache. If you try — say with <b>RUN yum install -y foo</b> in one Dockerfile and <b>RUN yum install -y foo bar</b> in another, which are different instructions but both install RPM <b>foo</b>’s files — the content is stored once and each copy gets its own metadata and a pointer to the content, much like filesystem hard links.</p>
<p><i>Similar</i> files, however, are only de-duplicated during Git’s garbage collection process. When files are initially added to a Git repository (with <b>git add</b>), they are stored inside the repository as (possibly compressed) individual files, called <i>objects</i> in Git jargon. Upon garbage collection, which happens both automatically when certain parameters are met and explicitly with <b>git gc</b>, these files are archived and (re-)compressed together into a single file called a <i>packfile</i>. Also, existing packfiles may be re-written into the new one.</p>
<p>During this process, similar files are identified, and each set of similar files is stored as one base file plus diffs to recover the others. (Similarity detection seems to be based primarily on file size.) This <i>delta</i> process is agnostic to alignment, which is an advantage over alignment-sensitive block-level de-duplicating filesystems. Exception: “Large” files are not compressed or de-duplicated. We use the Git default threshold of 512 MiB (as of this writing).</p>
<p>Charliecloud runs Git garbage collection at two different times. First, a lighter-weight garbage pass runs automatically when the number of loose files (objects) grows beyond a limit. This limit is in flux as we learn more about build cache performance, but it’s quite a bit higher than the Git default. This garbage runs in the background and can continue after the build completes; you may see Git processes using a lot of CPU.</p>
<p>An important limitation of the automatic garbage is that large packfiles (again, this is in flux, but it’s several GiB) will not be re-packed, limiting the scope of similar file detection. To address this, a heavier garbage collection can be run manually with <b>ch-image build-cache --gc</b>. This will re-pack (and re-write) the entire build cache, de-duplicating all similar files. In both cases, garbage uses all available cores.</p>
<p><b>git build-cache</b> prints the specific garbage collection parameters in use, and <b>-v</b> can be added for more detail.</p> <h3>Large file threshold</h3>
<p>Because Git uses content-addressed storage, upon commit, it must read in full all files modified by an instruction. This I/O cost can be a significant fraction of build time for some images. To mitigate this, regular files larger than the experimental <i>large file threshold</i> are stored outside the Git repository, somewhat like Git Large File Storage &lt;https://git-lfs.github.com/&gt;.</p>
<p><b>ch-image</b> copies large files in and out of images at each instruction commit. It tries to do this with a fast metadata-only copy-on-write operation called “reflink”, but that is only supported with the right Python version, Linux kernel version, and filesystem. If unsupported, Charliecloud falls back to an expensive standard copy, which is likely slower than letting Git deal with the files. See File copy performance for details.</p>
<p>Every version of a large file is stored verbatim and uncompressed (e.g., a large file with a one-byte change will be stored in full twice), so Git’s de-duplication does not apply. <i>However</i>, on filesystems with reflink support, files can share extents (e.g., each of the two files will have its own extent containing the changed byte, but the rest of the extents will remain shared). This provides de-duplication between large files images that share ancestry. Also, unused large files are deleted by <b>ch-image build-cache --gc</b>.</p>
<p>A final caveat: Large files in any image with the same path, mode, size, and mtime (to nanosecond precision if possible) are considered identical, even if their content is not actually identical (e.g., <b><a href="/docs/linux/man/1-touch/">touch</a>(1)</b> shenanigans can corrupt an image).</p>
<p>Option <b>--cache-large</b> sets the threshold in MiB; if not set, environment variable <b>CH_IMAGE_CACHE_LARGE</b> is used; if that is not set either, the default value <b>0</b> indicates that no files are considered large.</p>
<p>(Note that Git has an unrelated setting called <b>core.bigFileThreshold</b>.)</p> <h3>Example</h3>
<p>Suppose we have this Dockerfile:</p> 
<pre>$ cat a.df
FROM alpine:3.17
RUN echo foo
RUN echo bar
</pre>
<p>On our first build, we get:</p> 
<pre>$ ch-image build -t foo -f a.df .
  1. FROM alpine:3.17
[ ... pull chatter omitted ... ]
  2. RUN echo foo
copying image ...
foo
  3. RUN echo bar
bar
grown in 3 instructions: foo
</pre>
<p>Note the dot after each instruction’s line number. This means that the instruction was executed. You can also see this by the output of the two <b>echo</b> commands.</p>
<p>But on our second build, we get:</p> 
<pre>$ ch-image build -t foo -f a.df .
  1* FROM alpine:3.17
  2* RUN echo foo
  3* RUN echo bar
copying image ...
grown in 3 instructions: foo
</pre>
<p>Here, instead of being executed, each instruction’s results were retrieved from cache. (Charliecloud uses lazy retrieval; nothing is actually retrieved until the end, as seen by the “copying image” message.) Cache hit for each instruction is indicated by an asterisk (<b>*</b>) after the line number. Even for such a small and short Dockerfile, this build is noticeably faster than the first.</p>
<p>We can also try a second, slightly different Dockerfile. Note that the first three instructions are the same, but the third is different:</p> 
<pre>$ cat c.df
FROM alpine:3.17
RUN echo foo
RUN echo qux
$ ch-image build -t c -f c.df .
  1* FROM alpine:3.17
  2* RUN echo foo
  3. RUN echo qux
copying image ...
qux
grown in 3 instructions: c
</pre>
<p>Here, the first two instructions are hits from the first Dockerfile, but the third is a miss, so Charliecloud retrieves that state and continues building.</p>
<p>We can also inspect the cache:</p> 
<pre>$ ch-image build-cache --tree
*  (c) RUN echo qux
| *  (a) RUN echo bar
|/
*  RUN echo foo
*  (alpine+3.9) PULL alpine:3.17
*  (root) ROOT
named images:     4
state IDs:        5
commits:          5
files:          317
disk used:        3 MiB
</pre>
<p>Here there are four named images: <b>a</b> and <b>c</b> that we built, the base image <b>alpine:3.17</b> (written as <b>alpine+3.9</b> because colon is not allowed in Git branch names), and the empty base of everything <b>root</b>. Also note how <b>a</b> and <b>c</b> diverge after the last common instruction <b>RUN echo foo</b>.</p> <h2>BUILD</h2>
<p>Build an image from a Dockerfile and put it in the storage directory.</p> <h3>Synopsis</h3> 
<pre>$ ch-image [...] build [-t TAG] [-f DOCKERFILE] [...] CONTEXT
</pre>
<h3>Description</h3>
<p>See below for differences with other Dockerfile interpreters. Charliecloud supports an extended instruction (<b>RSYNC</b>), a few other instructions behave slightly differently, and a few are ignored.</p>
<p>Note that <b>FROM</b> implicitly pulls the base image if needed, so you may want to read about the <b>pull</b> subcommand below as well.</p>
<p>Required argument:</p> <dl> 
<dt><b><b>CONTEXT</b></b></dt> 
<dd>Path to context directory. This is the root of <b>COPY</b> instructions in the Dockerfile. If a single hyphen (<b>-</b>) is specified: (a) read the Dockerfile from standard input, (b) specifying <b>--file</b> is an error, and (c) there is no context, so <b>COPY</b> will fail. (See <b>--file</b> for how to provide the Dockerfile on standard input while also having a context.)</dd>
</dl>
<p>Options:</p> <dl> 
<dt><b><b>-b</b>, <b>--bind SRC[:DST]</b></b></dt> 
<dd>For <b>RUN</b> instructions only, bind-mount <b>SRC</b> at guest <b>DST</b>. The default destination if not specified is to use the same path as the host; i.e., the default is equivalent to <b>--bind=SRC:SRC</b>. If <b>DST</b> does not exist, try to create it as an empty directory, though images do have ten directories <b>/mnt/[0-9]</b> already available as mount points. Can be repeated. <p><b>Note:</b> See documentation for <b>ch-run --bind</b> for important caveats and gotchas.</p> <p><b>Note:</b> Other instructions that modify the image filesystem, e.g. <b>COPY</b>, can only access host files from the context directory, regardless of this option.</p> </dd> 
<dt><b><b>--build-arg KEY[=VALUE]</b></b></dt> 
<dd>Set build-time variable <b>KEY</b> defined by <b>ARG</b> instruction to <b>VALUE</b>. If <b>VALUE</b> not specified, use the value of environment variable <b>KEY</b>.</dd> 
<dt><b><b>-f</b>, <b>--file DOCKERFILE</b></b></dt> 
<dd>Use <b>DOCKERFILE</b> instead of <b>CONTEXT/Dockerfile</b>. If a single hyphen (<b>-</b>) is specified, read the Dockerfile from standard input; like <b>docker build</b>, the context directory is still available in this case.</dd> 
<dt><b><b>--force[=MODE]</b></b></dt> 
<dd>Use unprivileged build with root emulation mode <b>MODE</b>, which can be <b>fakeroot</b>, <b>seccomp</b> (the default), or <b>none</b>. See section “Privilege model” below for details on what this does and when you might need it.</dd> 
<dt><b><b>--force-cmd=CMD,ARG1[,ARG2...]</b></b></dt> 
<dd>If command <b>CMD</b> is found in a <b>RUN</b> instruction, add the comma-separated <b>ARGs</b> to it. For example, <b>--force-cmd=foo,-a,--bar=baz</b> would transform <b>RUN foo -c</b> into <b>RUN foo -a --bar=baz -c</b>. This is intended to suppress validation that defeats <b>--force=seccomp</b> and implies that option. Can be repeated. If specified, replaces (does not extend) the default suppression options. Literal commas can be escaped with backslash; importantly however, backslash will need to be protected from the shell also. Section “Privilege model” below explains why you might need this.</dd> 
<dt><b><b>-n</b>, <b>--dry-run</b></b></dt> 
<dd>Don’t actually execute any Dockerfile instructions.</dd> 
<dt><b><b>--parse-only</b></b></dt> 
<dd>Stop after parsing the Dockerfile.</dd> 
<dt><b><b>-t</b>, <b>--tag TAG</b></b></dt> 
<dd>Name of image to create. If not specified, infer the name:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If Dockerfile named <b>Dockerfile</b> with an extension: use the extension with invalid characters stripped, e.g. <b>Dockerfile.@FOO.bar</b> → <b>foo.bar</b>.</dd> 
<dt>2.</dt> 
<dd>If Dockerfile has extension <b>df</b> or <b>dockerfile</b>: use the basename with the same transformation, e.g. <b>baz.@QUX.dockerfile</b> → <b>baz.qux</b>.</dd> 
<dt>3.</dt> 
<dd>If the directory containing the Dockerfile is not <b>/</b>: use its name with the same transformation,</dd> 
<dt>4.</dt> 
<dd>Otherwise (Dockerfile is in <b>/</b>): use <b>root</b>.</dd>
</dl>
<p>If no colon present in the name, append <b>:latest</b>.</p>
<p>Uses <b>ch-run -w -u0 -g0 --no-passwd --unsafe</b> to execute <b>RUN</b> instructions.</p> <h3>Privilege model</h3> <h3>Overview</h3>
<p><b>ch-image</b> is a <i>fully</i> unprivileged image builder. It does not use any setuid or setcap helper programs, and it does not use configuration files <b>/etc/subuid</b> or <b>/etc/subgid</b>. This contrasts with the “rootless” or “fakeroot &lt;https://sylabs.io/guides/3.7/user-guide/fakeroot.html&gt;” modes of some competing builders, which do require privileged supporting code or utilities.</p>
<p>Without root emulation, this approach does confuse programs that expect to have real root privileges, most notably distribution package installers. This subsection describes why that happens and what you can do about it.</p>
<p><b>ch-image</b> executes all instructions as the normal user who invokes it. For <b>RUN</b>, this is accomplished with <b>ch-run</b> arguments including <b>-w --uid=0 --gid=0</b>. That is, your host EUID and EGID are both mapped to zero inside the container, and only one UID (zero) and GID (zero) are available inside the container. Under this arrangement, processes running in the container for each <b>RUN</b> <i>appear</i> to be running as root, but many privileged system calls will fail without the root emulation methods described below. <b>This</b> <b>affects any fully unprivileged container build, not just Charliecloud.</b></p>
<p>The most common time to see this is installing packages. For example, here is RPM failing to <b><a href="/docs/linux/man/2-chown/">chown</a>(2)</b> a file, which makes the package update fail:</p> 
<pre>  Updating   : 1:dbus-1.10.24-13.el7_6.x86_64                            2/4
Error unpacking rpm package 1:dbus-1.10.24-13.el7_6.x86_64
error: unpacking of archive failed on file /usr/libexec/dbus-1/dbus-daemon-launch-helper;5cffd726: cpio: chown
  Cleanup    : 1:dbus-libs-1.10.24-12.el7.x86_64                         3/4
error: dbus-1:1.10.24-13.el7_6.x86_64: install failed
</pre>
<p>This one is (ironically) <b>apt-get</b> failing to drop privileges:</p> 
<pre>E: setgroups 65534 failed - setgroups (1: Operation not permitted)
E: setegid 65534 failed - setegid (22: Invalid argument)
E: seteuid 100 failed - seteuid (22: Invalid argument)
E: setgroups 0 failed - setgroups (1: Operation not permitted)
</pre>
<p>Charliecloud provides two different mechanisms to avoid these problems. Both involve lying to the containerized process about privileged system calls, but at very different levels of complexity.</p> <h3>Root emulation mode <b>fakeroot</b></h3>
<p>This mode uses <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a>(1)</b> to maintain an elaborate web of deceit that is internally consistent. This program intercepts both privileged system calls (e.g., <b><a href="/docs/linux/man/2-setuid/">setuid</a>(2)</b>) as well as other system calls whose return values depend on those calls (e.g., <b><a href="/docs/linux/man/2-getuid/">getuid</a>(2)</b>), faking success for privileged system calls (perhaps making no system call at all) and altering return values to be consistent with earlier fake success. Charliecloud automatically installs the <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a>(1)</b> program inside the container and then wraps <b>RUN</b> instructions having known privilege needs with it. Thus, this mode is only available for certain distributions.</p>
<p>The advantage of this mode is its consistency; e.g., careful programs that check the new UID after attempting to change it will not notice anything amiss. Its disadvantage is complexity: detailed knowledge and procedures for multiple Linux distributions.</p>
<p>This mode has three basic steps:</p> <dl> 
<dt>1.</dt> 
<dd>After <b>FROM</b>, analyze the image to see what distribution it contains, which determines the specific workarounds.</dd> 
<dt>2.</dt> 
<dd>Before the user command in the first <b>RUN</b> instruction where the injection seems needed, install <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a>(1)</b> in the image, if one is not already installed, as well as any other necessary initialization commands. For example, we turn off the <b>apt</b> sandbox (for Debian Buster) and configure EPEL but leave it disabled (for CentOS/RHEL).</dd> 
<dt>3.</dt> 
<dd>Prepend <b>fakeroot</b> to <b>RUN</b> instructions that seem to need it, e.g. ones that contain <b>apt</b>, <b>apt-get</b>, <b>dpkg</b> for Debian derivatives and <b>dnf</b>, <b>rpm</b>, or <b>yum</b> for RPM-based distributions.</dd>
</dl>
<p><b>RUN</b> instructions that <i>do not</i> seem to need modification are unaffected by this mode.</p>
<p>The details are specific to each distribution. <b>ch-image</b> analyzes image content (e.g., grepping <b>/etc/debian_version</b>) to select a configuration; see <b>lib/force.py</b> for details. <b>ch-image</b> prints exactly what it is doing.</p>
<p><b>Warning:</b></p> <p>Because of <b>fakeroot</b> mode’s complexity, we plan to remove it if <b>seccomp</b> mode performs well enough. If you have a situation where <b>fakeroot</b> mode works and <b>seccomp</b> does not, please let us know.</p><h3>Root emulation mode <b>seccomp</b> (default)</h3>
<p>This mode uses the kernel’s <b><a href="/docs/linux/man/2-seccomp/">seccomp</a>(2)</b> system call filtering to intercept certain privileged system calls, do absolutely nothing, and return success to the program.</p>
<p>Some system calls are quashed regardless of their arguments: <b><a href="/docs/linux/man/2-capset/">capset</a>(2)</b>; <b><a href="/docs/linux/man/2-chown/">chown</a>(2)</b> and friends; <b><a href="/docs/linux/man/2-kexec_load/">kexec_load</a>(2)</b> (used to validate the filter itself); ; and <b><a href="/docs/linux/man/2-setuid/">setuid</a>(2)</b>, <b><a href="/docs/linux/man/2-setgid/">setgid</a>(2)</b>, and <b><a href="/docs/linux/man/2-setgroups/">setgroups</a>(2)</b> along with the other system calls that change user or group. <b><a href="/docs/linux/man/2-mknod/">mknod</a>(2)</b> and <b><a href="/docs/linux/man/2-mknodat/">mknodat</a>(2)</b> are quashed if they try to create a device file (e.g., creating FIFOs works normally).</p>
<p>The advantages of this approach is that it’s much simpler, it’s faster, it’s completely agnostic to libc, and it’s mostly agnostic to distribution. The disadvantage is that it’s a very lazy liar; even the most cursory consistency checks will fail, e.g., <b><a href="/docs/linux/man/2-getuid/">getuid</a>(2)</b> after <b><a href="/docs/linux/man/2-setuid/">setuid</a>(2)</b>.</p>
<p>While this mode does not provide consistency, it does offer a hook to help prevent programs asking for consistency. For example, <b>apt-get -o</b> <b>APT::Sandbox::User=root</b> will prevent <b>apt-get</b> from attempting to drop privileges, which it verifies &lt;https://salsa.debian.org/apt-team/apt/-/blob/cacdb549/apt-pkg/contrib/fileutl.cc#L3343&gt;, exiting with failure if the correct IDs are not found (which they won’t be under this approach). This can be expressed with <b>--force-cmd=apt-get,-o,APT::Sandbox::User=root</b>, though this particular case is built-in and does not need to be specified. The full default configuration, which is applied regardless of the image distribution, can be examined in the source file <b>force.py</b>. If any <b>--force-cmd</b> are specified, this replaces (rather than extends) the default configuration.</p>
<p>Note that because the substitutions are a simple regex with no knowledge of shell syntax, they can cause unwanted modifications. For example, <b>RUN</b> <b>apt-get install -y apt-get</b> will be run as <b>/bin/sh -c &quot;apt-get -o</b> <b>APT::Sandbox::User=root install -y apt-get -o APT::Sandbox::User=root&quot;</b>. One workaround is to add escape syntax transparent to the shell; e.g., <b>RUN</b> <b>apt-get install -y apt-get</b>.</p>
<p>This mode executes <i>all</i> <b>RUN</b> instructions with the <b><a href="/docs/linux/man/2-seccomp/">seccomp</a>(2)</b> filter and has no knowledge of which instructions actually used the intercepted system calls. Therefore, the printed “instructions modified” number is only a count of instructions with a hook applied as described above.</p> <h3><b>RUN</b> logging</h3>
<p>In terminal output, image metadata, and the build cache, the <b>RUN</b> instruction is always logged as <b>RUN.S</b>, <b>RUN.F</b>, or <b>RUN.N</b>. The letter appended to the instruction reflects the root emulation mode used during the build in which the instruction was executed. <b>RUN.S</b> indicates <b>seccomp</b>, <b>RUN.F</b> indicates <b>fakeroot</b>, and <b>RUN.N</b> indicates that neither form of root emulation was used (<b>--force=none</b>).</p> <h3>Compatibility and behavior differences</h3>
<p><b>ch-image</b> is an independent implementation and shares no code with other Dockerfile interpreters. It uses a formal Dockerfile parsing grammar developed from the Dockerfile reference documentation &lt;https://docs.docker.com/engine/reference/builder/&gt; and miscellaneous other sources, which you can examine in the source code.</p>
<p>We believe this independence is valuable for several reasons. First, it helps the community examine Dockerfile syntax and semantics critically, think rigorously about what is really needed, and build a more robust standard. Second, it yields disjoint sets of bugs (note that Podman, Buildah, and Docker all share the same Dockerfile parser). Third, because it is a much smaller code base, it illustrates how Dockerfiles work more clearly. Finally, it allows straightforward extensions if needed to support scientific computing.</p>
<p><b>ch-image</b> tries hard to be compatible with Docker and other interpreters, though as an independent implementation, it is not bug-compatible.</p>
<p>The following subsections describe differences from the Dockerfile reference that we expect to be approximately permanent. For not-yet-implemented features and bugs in this area, see related issues &lt;https://github.com/hpc/charliecloud/issues?q=is%3Aissue+is%3Aopen+sort%3Aupdated-desc+label%3Aimage&gt; on GitHub.</p>
<p>None of these are set in stone. We are very interested in feedback on our assessments and open questions. This helps us prioritize new features and revise our thinking about what is needed for HPC containers.</p> <h3>Context directory</h3>
<p>The context directory is bind-mounted into the build, rather than copied like Docker. Thus, the size of the context is immaterial, and the build reads directly from storage like any other local process would (i.e., it is reasonable use <b>/</b> for the context). However, you still can’t access anything outside the context directory.</p> <h3>Variable substitution</h3>
<p>Variable substitution happens for <i>all</i> instructions, not just the ones listed in the Dockerfile reference.</p>
<p><b>ARG</b> and <b>ENV</b> cause cache misses upon <i>definition</i>, in contrast with Docker where these variables miss upon <i>use</i>, except for certain cache-excluded variables that never cause misses, listed below.</p>
<p>Note that <b>ARG</b> and <b>ENV</b> have different syntax despite very similar semantics.</p>
<p><b>ch-image</b> passes the following proxy environment variables in to the build. Changes to these variables do not cause a cache miss. They do not require an <b>ARG</b> instruction, as documented &lt;https://docs.docker.com/engine/reference/builder/#predefined-args&gt; in the Dockerfile reference. Unlike Docker, they are available if the same-named environment variable is defined; <b>--build-arg</b> is not required.</p> 
<pre>HTTP_PROXY
http_proxy
HTTPS_PROXY
https_proxy
FTP_PROXY
ftp_proxy
NO_PROXY
no_proxy
</pre>
<p>In addition to those listed in the Dockerfile reference, these environment variables are passed through in the same way:</p> 
<pre>SSH_AUTH_SOCK
USER
</pre>
<p>Finally, these variables are also pre-defined but are unrelated to the host environment:</p> 
<pre>PATH=/ch/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
TAR_OPTIONS=--no-same-owner
</pre>
<h3><b>ARG</b></h3>
<p>Variables set with <b>ARG</b> are available anywhere in the Dockerfile, unlike Docker, where they only work in <b>FROM</b> instructions, and possibly in other <b>ARG</b> before the first <b>FROM</b>.</p> <h3><b>FROM</b></h3>
<p>The <b>FROM</b> instruction accepts option <b>--arg=NAME=VALUE</b>, which serves the same purpose as the <b>ARG</b> instruction. It can be repeated.</p> <h3><b>LABEL</b></h3>
<p>The <b>LABEL</b> instruction accepts <b>key=value</b> pairs to add metadata for an image. Unlike Docker, multiline values are not supported; see issue #1512 &lt;https://github.com/hpc/charliecloud/issues/1512&gt;. Can be repeated.</p> <h3><b>COPY</b></h3>
<p><b>Note:</b></p> <p>The behavior described here matches Docker’s now-deprecated legacy builder &lt;https://docs.docker.com/engine/deprecated/#legacy-builder-for-linux-images&gt;. Docker’s new builder, BuildKit, has different behavior in some cases, which we have not characterized.</p><p>Especially for people used to UNIX <b><a href="/docs/linux/man/1-cp/">cp</a>(1)</b>, the semantics of the Dockerfile <b>COPY</b> instruction can be confusing.</p>
<p>Most notably, when a source of the copy is a directory, the <i>contents</i> of that directory, not the directory itself, are copied. This is documented, but it’s a real gotcha because that’s not what <b><a href="/docs/linux/man/1-cp/">cp</a>(1)</b> does, and it means that many things you can do in one <b><a href="/docs/linux/man/1-cp/">cp</a>(1)</b> command require multiple <b>COPY</b> instructions.</p>
<p>Also, the reference documentation is incomplete. In our experience, Docker also behaves as follows; <b>ch-image</b> does the same in an attempt to be bug-compatible.</p> <dl> 
<dt>1.</dt> 
<dd>You can use absolute paths in the source; the root is the context directory.</dd> 
<dt>2.</dt> 
<dd>Destination directories are created if they don’t exist in the following situations:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If the destination path ends in slash. (Documented.)</dd> 
<dt>2.</dt> 
<dd>If the number of sources is greater than 1, either by wildcard or explicitly, regardless of whether the destination ends in slash. (Not documented.)</dd> 
<dt>3.</dt> 
<dd>If there is a single source and it is a directory. (Not documented.)</dd>
</dl>
<dl> 
<dt>3.</dt> 
<dd>Symbolic links behave differently depending on how deep in the copied tree they are. (Not documented.)</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Symlinks at the top level — i.e., named as the destination or the source, either explicitly or by wildcards — are dereferenced. They are followed, and whatever they point to is used as the destination or source, respectively.</dd> 
<dt>2.</dt> 
<dd>Symlinks at deeper levels are not dereferenced, i.e., the symlink itself is copied.</dd>
</dl>
<dl> 
<dt>4.</dt> 
<dd>If a directory appears at the same path in source and destination, and is at the 2nd level or deeper, the source directory’s metadata (e.g., permissions) are copied to the destination directory. (Not documented.)</dd> 
<dt>5.</dt> 
<dd>If an object (a) appears in both the source and destination, (b) is at the 2nd level or deeper, and (c) is different file types in source and destination, the source object will overwrite the destination object. (Not documented.)</dd>
</dl><p>We expect the following differences to be permanent:</p> <ul> <li>Wildcards use Python glob semantics, not the Go semantics.</li> <li><b>COPY --chown</b> is ignored, because it doesn’t make sense in an unprivileged build.</li>
</ul><h3>Features we do not plan to support</h3> <ul> <li>Parser directives are not supported. We have not identified a need for any of them.</li> <li><b>EXPOSE</b>: Charliecloud does not use the network namespace, so containerized processes can simply listen on a host port like other unprivileged processes.</li> <li><b>HEALTHCHECK</b>: This instruction’s main use case is monitoring server processes rather than applications. Also, it requires a container supervisor daemon, which we have no plans to add.</li> <li><b>MAINTAINER</b> is deprecated.</li> <li><b>STOPSIGNAL</b> requires a container supervisor daemon process, which we have no plans to add.</li> <li><b>USER</b> does not make sense for unprivileged builds.</li> <li><b>VOLUME</b>: Charliecloud has good support for bind mounts; we anticipate that it will continue to focus on that and will not introduce the volume management features that Docker has.</li>
</ul><h3><b>RSYNC</b> (Dockerfile extension)</h3>
<p><b>Warning:</b></p> <p>This instruction is experimental and may change or be removed.</p><h3>Overview</h3>
<p>Copying files is often simple but has numerous difficult corner cases, e.g. when dealing with symbolic or hard links. The standard instruction <b>COPY</b> deals with many of these corner cases differently from other UNIX utilities, lacks complete documentation, and behaves inconsistently between different Dockerfile interpreters (e.g., Docker’s legacy builder vs. BuildKit), as detailed above. On the other hand, <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> is an extremely capable, widely used file copy tool, with detailed options to specify behavior and 25 years of history dealing with weirdness.</p>
<p><b>RSYNC</b> (also spelled <b>NSYNC</b>) is a Charliecloud extension that gives copying behavior identical to <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b>. In fact, Charliecloud’s current implementation literally calls the host’s <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> to do the copy, though this may change in the future. There is no list form of <b>RSYNC</b>.</p>
<p>The two key usage challenges are trailing slashes on paths and symlink handling. In particular, the default symlink handling seemed reasonable to us, but you may want something different. See the arguments and examples below. Importantly, <b>COPY</b> is not any less fraught, and you have no choice about what to do with symlinks.</p> <h3>Arguments</h3>
<p><b>RSYNC</b> takes the same arguments as <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b>, so refer to its man page &lt;https://man7.org/linux/man-pages/man1/rsync.1.html&gt; for a detailed explanation of all the options (with possible emphasis on its symlink options &lt;https://man7.org/linux/man-pages/man1/rsync.1.html#SYMBOLIC_LINKS&gt;). Sources are relative to the context directory even if they look absolute with a leading slash. Any globbed sources are processed by <b>ch-image(1)</b> using Python rules, i.e., <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> sees the expanded sources with no wildcards. Relative destinations are relative to the image’s current working directory, while absolute destinations refer to the image’s root.</p>
<p>For arguments that read input from a file (e.g. <b>--exclude-from</b> or <b>--files-from</b>), relative paths are relative to the context directory, absolute paths refer to the image root, and <b>-</b> (standard input) is an error.</p>
<p>For example,</p> 
<pre>WORKDIR /foo
RSYNC --foo src1 src2 dst
</pre>
<p>is translated to (the equivalent of):</p> 
<pre>$ mkdir -p /foo
$ rsync -@=-1 -AHSXpr --info=progress2 -l --safe-links \
        --foo /context/src1 /context/src2 /storage/imgroot/foo/dst2
</pre>
<p>Note the extensive default arguments to <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b>. <b>RSYNC</b> takes a single instruction option beginning with <b>+</b> (plus) that is shorthand for a group of <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options. This single option is one of:</p> <dl> 
<dt><b><b>+m</b></b></dt> 
<dd>Preserves metadata and directory structure. Symlinks are skipped <i>with a</i> <i>warning</i>. Equivalent to all of:</dd>
</dl> <ul> <li><b>-@=-1</b>: use nanosecond precision when comparing timestamps.</li> <li><b>-A</b>: preserve ACLs.</li> <li><b>-H</b>: preserve hard link groups.</li> <li><b>-S</b>: preserve file sparseness when possible.</li> <li><b>-X</b>: preserve xattrs in <b>user.*</b> namespace.</li> <li><b>-p</b>: preserve permissions.</li> <li><b>-r</b>: recurse into directories.</li> <li><b>--info=progress2</b> (only if stderr is a terminal): show progress meter (note subtleties in interpretation &lt;https://unix.stackexchange.com/questions/215271&gt;).</li>
</ul>
<dl> 
<dt><b><b>+l</b> (default)</b></dt> 
<dd>Like <b>+m</b>, but <i>silently skips</i> “unsafe” symlinks whose target is outside the top-of-transfer directory. Preserves:</dd>
</dl> <ul> <li>Metadata.</li> <li>Directory structure.</li> <li>Symlinks, if a link’s target is within the “top-of-transfer directory”. This is not the context directory and often not the source either. Also, this creates broken symlinks if the target is not within the source but is within the top-of-transfer. See examples below.</li>
</ul>
<p>Equivalent to the <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options listed for <b>+m</b> plus <b>--links</b> (copy symlinks as symlinks unless otherwise specified) and <b>--safe-links</b> (silently skip unsafe symlinks).</p>
<dl> 
<dt><b><b>+u</b></b></dt> 
<dd>Like <b>+l</b>, but <i>replaces</i> with their target “unsafe” symlinks whose target is outside the top-of-transfer directory, and thus <i>can copy data</i> <i>outside the context directory into the image</i>. Preserves:</dd>
</dl> <ul> <li>Metadata.</li> <li>Directory structure.</li> <li>Symlinks, if a link’s target is within the “top-of-transfer directory”. This is not the context directory and often not the source either. Also, this creates broken symlinks if the target is not within the source but is within the top-of-transfer. See examples below.</li>
</ul>
<p>Equivalent to the <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options listed for <b>+m</b> plus <b>--links</b> (copy symlinks as symlinks unless otherwise specified) and <b>--copy-unsafe-links</b> (copy the target of unsafe symlinks).</p>
<dl> 
<dt><b><b>+z</b></b></dt> 
<dd>No default arguments. Directories will not be descended, no metadata will be preserved, and both hard and symbolic links will be ignored, except as otherwise specified by <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options starting with a hyphen. (Note that <b>-a</b>/<b>--archive</b> is discouraged because it omits some metadata and handles symlinks inappropriately for containers.)</dd>
</dl>
<p><b>Note:</b></p> <p><b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> supports a configuration file <b>~/.popt</b> that alters its command line processing. Currently, this configuration is respected for <b>RSYNC</b> arguments, but that may change without notice.</p><h3>Disallowed <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> features</h3>
<p>A small number of <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> features are actively disallowed:</p> <dl> 
<dt>1.</dt> 
<dd><b>rsync:</b> and <b>ssh:</b> transports are an error. Charliecloud needs access to the entire input to compute cache hit or miss, and these transports make that impossible. It is possible these will become available in the future (please let us know if that is your use case!). For now, the workaround is to install <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> in the image and use it in a <b>RUN</b> instruction, though only the instruction text will be considered for the cache.</dd> 
<dt>2.</dt> 
<dd>Option arguments must be delimited with <b>=</b> (equals). For example, to set the block size to 4 MiB, you must say <b>--block-size=4M</b> or <b>-B=4M</b>. <b>-B4M</b> will be interpreted as the three arguments <b>-B</b>, <b>-4</b>, and <b>-M</b>; <b>--block-size 4M</b> will be interpreted as <b>--block-size</b> with no argument and a copy source named <b>4M</b>. This is so Charliecloud can process <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options without knowing which ones take an argument.</dd> 
<dt>3.</dt> 
<dd>Invalid <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> options:</dd>
</dl> <dl> 
<dt><b><b>--daemon</b></b></dt> 
<dd>Running <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> in daemon mode does not make sense for container build.</dd> 
<dt><b><b>-n</b>, <b>--dry-run</b></b></dt> 
<dd>This makes the copy a no-op, and Charliecloud may want to use it internally in the future.</dd> 
<dt><b><b>--remove-source-files</b></b></dt> 
<dd>This would let the instruction alter the context directory.</dd>
</dl>
<p>Note that there are likely other flags that don’t make sense and/or cause undesirable behavior. We have not characterized this problem.</p> <h3>Build cache</h3>
<p>The instruction is a cache hit if the metadata of all source files is unchanged (specifically: filename, file type and permissions, xattrs, size, and last modified time). Unlike Docker, Charliecloud does not use file contents. This has two implications. First, it is possible to fool the cache by manually restoring the last-modified time. Second, <b>RSYNC</b> is I/O-intensive even when it hits, because it must <b><a href="/docs/linux/man/2-stat/">stat</a>(2)</b> every source file before checking the cache. However, this is still less I/O than reading the file content too.</p>
<p>Notably, Charliecloud’s cache ignores <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b>’s own internal notion of whether anything would be transferred (e.g., <b>rsync -ni</b>). This may change in the future.</p> <h3>Examples and tutorial</h3>
<p>All of these examples use the same input, whose content will be introduced gradually, using edited output of <b>ls -oghR</b> (which is like <b>ls</b> <b>-lhR</b> but omits user and group). Examples assume a umask of <b>0007</b>. The Dockerfile instructions listed also assume a preceding:</p> 
<pre>FROM alpine:3.17
RUN mkdir /dst
</pre>
<p>i.e., a simple base image containing a top-level directory <b>dst</b>.</p>
<p>Many additional examples are available in the source code in the file <b>test/build/50_rsync.bats</b>.</p>
<p>We begin by copying regular files. The context directory <b>ctx</b> contains, in part, two directories containing one regular file each. Note that one of these files (<b>file-basic1</b>) and one of the directories (<b>basic1</b>) have strange permissions.</p> 
<pre>./ctx:
drwx---r-x 2  60 Oct 11 13:20 basic1
drwxrwx--- 2  60 Oct 11 13:20 basic2
./ctx/basic1:
-rw----r-- 1 12 Oct 11 13:20 file-basic1
./ctx/basic2:
-rw-rw---- 1 12 Oct 11 13:20 file-basic2
</pre>
<p>The simplest form of <b>RSYNC</b> is to copy a single file into a specified directory:</p> 
<pre>RSYNC /basic1/file-basic1 /dst
</pre>
<p>resulting in:</p> 
<pre>$ ls -oghR dst
dst:
-rw----r-- 1 12 Oct 11 13:26 file-basic1
</pre>
<p>Note that <b>file-basic1</b>’s metadata — here its odd permissions — are preserved. <b>1</b> is the number of hard links to the file, and <b>12</b> is the file size.</p>
<p>One can also rename the destination by specifying a new file name, and with <b>+z</b>, not copy metadata (from here on the <b>ls</b> command is omitted for brevity):</p> 
<pre>RSYNC +z /basic1/file-basic1 /dst/file-basic1_nom
</pre>

<pre>dst:
-rw------- 1 12 Sep 21 15:51 file-basic1_nom
</pre>
<p>A trailing slash on the destination creates a new directory and places the source file within:</p> 
<pre>RSYNC /basic1/file-basic1 /dst/new/
</pre>

<pre>dst:
drwxrwx--- 1 22 Oct 11 13:26 new
dst/new:
-rw----r-- 1 12 Oct 11 13:26 file-basic1
</pre>
<p>With multiple source files, the destination trailing slash is optional:</p> 
<pre>RSYNC /basic1/file-basic1 /basic2/file-basic2 /dst/newB
</pre>

<pre>dst:
drwxrwx--- 1 44 Oct 11 13:26 newB
dst/newB:
-rw----r-- 1 12 Oct 11 13:26 file-basic1
-rw-rw---- 1 12 Oct 11 13:26 file-basic2
</pre>
<p>For directory sources, the presence or absence of a trailing slash is highly significant. Without one, the directory itself is placed in the destination (recall that this would rename a source <i>file</i>):</p> 
<pre>RSYNC /basic1 /dst/basic1_new
</pre>

<pre>dst:
drwxrwx--- 1 12 Oct 11 13:28 basic1_new
dst/basic1_new:
drwx---r-x 1 22 Oct 11 13:28 basic1
dst/basic1_new/basic1:
-rw----r-- 1 12 Oct 11 13:28 file-basic1
</pre>
<p>A source trailing slash means copy the <i>contents of</i> a directory rather than the directory itself. Importantly, however, the directory’s metadata is copied to the destination directory.</p> 
<pre>RSYNC /basic1/ /dst/basic1_renamed
</pre>

<pre>dst:
drwx---r-x 1 22 Oct 11 13:28 basic1_renamed
dst/basic1_renamed:
-rw----r-- 1 12 Oct 11 13:28 file-basic1
</pre>
<p>One gotcha is that <b>RSYNC +z</b> is a no-op if the source is a directory:</p> 
<pre>RSYNC +z /basic1 /dst/basic1_newC
</pre>

<pre>dst:
</pre>
<p>At least <b>-r</b> is needed with <b>+z</b> in this case:</p> 
<pre>RSYNC +z -r /basic1/ /dst/basic1_newD
</pre>

<pre>dst:
drwx------ 1 22 Oct 11 13:28 basic1_newD
dst/basic1_newD:
-rw------- 1 12 Oct 11 13:28 file-basic1
</pre>
<p>Multiple source directories can be specified, including with wildcards. This example also illustrates that copies files are by default merged with content already existing in the image.</p> 
<pre>RUN mkdir /dst/dstC &amp;&amp; echo file-dstC &gt; /dst/dstC/file-dstC
RSYNC /basic* /dst/dstC
</pre>

<pre>dst:
drwxrwx--- 1 42 Oct 11 13:33 dstC
dst/dstC:
drwx---r-x 1 22 Oct 11 13:33 basic1
drwxrwx--- 1 22 Oct 11 13:33 basic2
-rw-rw---- 1 10 Oct 11 13:33 file-dstC
dst/dstC/basic1:
-rw----r-- 1 12 Oct 11 13:33 file-basic1
dst/dstC/basic2:
-rw-rw---- 1 12 Oct 11 13:33 file-basic2
</pre>
<p>Trailing slashes can be specified independently for each source:</p> 
<pre>RUN mkdir /dst/dstF &amp;&amp; echo file-dstF &gt; /dst/dstF/file-dstF
RSYNC /basic1 /basic2/ /dst/dstF
</pre>

<pre>dst:
drwxrwx--- 1 52 Oct 11 13:33 dstF
dst/dstF:
drwx---r-x 1 22 Oct 11 13:33 basic1
-rw-rw---- 1 12 Oct 11 13:33 file-basic2
-rw-rw---- 1 10 Oct 11 13:33 file-dstF
dst/dstF/basic1:
-rw----r-- 1 12 Oct 11 13:33 file-basic1
</pre>
<p>Bare <b>/</b> (i.e., the entire context directory) is considered to have a trailing slash:</p> 
<pre>RSYNC / /dst
</pre>

<pre>dst:
drwx---r-x 1  22 Oct 11 13:33 basic1
drwxrwx--- 1  22 Oct 11 13:33 basic2
dst/basic1:
-rw----r-- 1 12 Oct 11 13:33 file-basic1
dst/basic2:
-rw-rw---- 1 12 Oct 11 13:33 file-basic2
</pre>
<p>To <i>replace</i> (rather than merge with) existing content, use <b>--delete</b>. Note also that wildcards can be combined with trailing slashes and that the directory gets the metadata of the <i>first</i> slashed directory.</p> 
<pre>RUN mkdir /dst/dstG &amp;&amp; echo file-dstG &gt; /dst/dstG/file-dstG
RSYNC --delete /basic*/ /dst/dstG
</pre>

<pre>dst:
drwx---r-x 1 44 Oct 11 14:00 dstG
dst/dstG:
-rw----r-- 1 12 Oct 11 14:00 file-basic1
-rw-rw---- 1 12 Oct 11 14:00 file-basic2
</pre>
<p>Symbolic links in the source(s) add significant complexity. Like <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b>, <b>RSYNC</b> can do one of three things with a given symlink:</p> <dl> 
<dt>1.</dt> 
<dd>Ignore it, silently or with a warning.</dd> 
<dt>2.</dt> 
<dd>Preserve it: copy as a symlink, with the same target.</dd> 
<dt>3.</dt> 
<dd>Dereference it: copy the target instead.</dd>
</dl><p>These actions are selected independently for <i>safe symlinks</i> and <i>unsafe</i> <i>symlinks</i>. Safe symlinks are those which point to a target within the <i>top of</i> <i>transfer</i>, which is the deepest directory in the source path with a trailing slash. For example, <b>/foo/bar</b>’s top-of-transfer is <b>/foo</b> (regardless of whether <b>bar</b> is a directory or file), while <b>/foo/bar/</b>’s top-of-transfer is <b>/foo/bar</b>.</p>
<p>For the symlink examples, the context contains two sub-directories with a variety of symlinks, as well as a sibling file and directory outside the context. All of these links are valid on the host. In this listing, the absolute path to the parent of the context directory is replaced with <b>/...</b>.</p> 
<pre>.:
drwxrwx--- 9 200 Oct 11 14:00 ctx
drwxrwx--- 2  60 Oct 11 14:00 dir-out
-rw-rw---- 1   9 Oct 11 14:00 file-out
./ctx:
drwxrwx--- 3 320 Oct 11 14:00 sym1
./ctx/sym1:
lrwxrwxrwx 1 13 Oct 11 14:00 dir-out_rel -&gt; ../../dir-out
drwxrwx--- 2 60 Oct 11 14:00 dir-sym1
lrwxrwxrwx 1  8 Oct 11 14:00 dir-sym1_direct -&gt; dir-sym1
lrwxrwxrwx 1 10 Oct 11 14:00 dir-top_rel -&gt; ../dir-top
lrwxrwxrwx 1 47 Oct 11 14:00 file-out_abs -&gt; /.../file-out
lrwxrwxrwx 1 14 Oct 11 14:00 file-out_rel -&gt; ../../file-out
-rw-rw---- 1 10 Oct 11 14:00 file-sym1
lrwxrwxrwx 1 57 Oct 11 14:00 file-sym1_abs -&gt; /.../ctx/sym1/file-sym1
lrwxrwxrwx 1  9 Oct 11 14:00 file-sym1_direct -&gt; file-sym1
lrwxrwxrwx 1 17 Oct 11 14:00 file-sym1_upover -&gt; ../sym1/file-sym1
lrwxrwxrwx 1 51 Oct 11 14:00 file-top_abs -&gt; /.../ctx/file-top
lrwxrwxrwx 1 11 Oct 11 14:00 file-top_rel -&gt; ../file-top
./ctx/sym1/dir-sym1:
-rw-rw---- 1 14 Oct 11 14:00 dir-sym1.file
./dir-out:
-rw-rw---- 1 13 Oct 11 14:00 dir-out.file
</pre>
<p>By default, safe symlinks are preserved while unsafe symlinks are silently ignored:</p> 
<pre>RSYNC /sym1 /dst
</pre>

<pre>dst:
drwxrwx--- 1 206 Oct 11 17:10 sym1
dst/sym1:
drwxrwx--- 1 26 Oct 11 17:10 dir-sym1
lrwxrwxrwx 1  8 Oct 11 17:10 dir-sym1_direct -&gt; dir-sym1
lrwxrwxrwx 1 10 Oct 11 17:10 dir-top_rel -&gt; ../dir-top
-rw-rw---- 1 10 Oct 11 17:10 file-sym1
lrwxrwxrwx 1  9 Oct 11 17:10 file-sym1_direct -&gt; file-sym1
lrwxrwxrwx 1 17 Oct 11 17:10 file-sym1_upover -&gt; ../sym1/file-sym1
lrwxrwxrwx 1 17 Oct 11 17:10 file-sym2_upover -&gt; ../sym2/file-sym2
lrwxrwxrwx 1 11 Oct 11 17:10 file-top_rel -&gt; ../file-top
dst/sym1/dir-sym1:
-rw-rw---- 1 14 Oct 11 17:10 dir-sym1.file
</pre>
<p>The source files have four rough fates:</p> <dl> 
<dt>1.</dt> 
<dd>Regular files and directories (<b>file-sym1</b> and <b>dir-sym1</b>). These are copied into the image unchanged, including metadata.</dd> 
<dt>2.</dt> 
<dd>Safe symlinks, now broken. This is one of the gotchas of <b>RSYNC</b>’s top-of-transfer directory (here host path <b>./ctx</b>, image path <b>/</b>) differing from the source directory (<b>./ctx/sym1</b>, <b>/sym1</b>), because the latter lacks a trailing slash. <b>dir-top_rel</b>, <b>file-sym2_upover</b>, and <b>file-top_rel</b> all ascend only as high as <b>./ctx</b> (host path, <b>/</b> image) before re-descending. This is within the top-of-transfer, so the symlinks are safe and thus copied unchanged, but their targets were not included in the copy.</dd> 
<dt>3.</dt> 
<dd>Safe symlinks, still valid.</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>dir-sym1_direct</b> and <b>file-sym1_direct</b> point directly to files in the same directory.</dd> 
<dt>2.</dt> 
<dd><b>dir-sym1_upover</b> and <b>file-sym1_upover</b> point to files in the same directory, but by first ascending into their parent — within the top-of-transfer, so they are safe — and then re-descending. If <b>sym1</b> were renamed during the copy, these links would break.</dd>
</dl>
<dl> 
<dt>4.</dt> 
<dd>Unsafe symlinks, which are ignored by the copy and do not appear in the image.</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Absolute symlinks are always unsafe (<b>*_abs</b>).</dd> 
<dt>2.</dt> 
<dd><b>dir-out_rel</b> and <b>file-out_rel</b> are relative symlinks that ascend above the top-of-transfer, in this case to targets outside the context, and are thus unsafe.</dd>
</dl>
<p>The top-of-transfer can be changed to <b>sym1</b> with a trailing slash. This also adds <b>sym1</b> to the destination so the resulting directory structure is the same.</p> 
<pre>RSYNC /sym1/ /dst/sym1
</pre>

<pre>dst:
drwxrwx--- 1 96 Oct 11 17:10 sym1
dst/sym1:
drwxrwx--- 1 26 Oct 11 17:10 dir-sym1
lrwxrwxrwx 1  8 Oct 11 17:10 dir-sym1_direct -&gt; dir-sym1
-rw-rw---- 1 10 Oct 11 17:10 file-sym1
lrwxrwxrwx 1  9 Oct 11 17:10 file-sym1_direct -&gt; file-sym1
dst/sym1/dir-sym1:
-rw-rw---- 1 14 Oct 11 17:10 dir-sym1.file
</pre>
<p><b>*_upover</b> and <b>*-out_rel</b> are now unsafe and replaced with their targets.</p>
<p>Another common use case is to follow unsafe symlinks and copy their targets in place of the links. This is accomplished with <b>+u</b>:</p> 
<pre>RSYNC +u /sym1/ /dst/sym1
</pre>

<pre>dst:
drwxrwx--- 1 352 Oct 11 17:10 sym1
dst/sym1:
drwxrwx--- 1 24 Oct 11 17:10 dir-out_rel
drwxrwx--- 1 26 Oct 11 17:10 dir-sym1
lrwxrwxrwx 1  8 Oct 11 17:10 dir-sym1_direct -&gt; dir-sym1
drwxrwx--- 1 24 Oct 11 17:10 dir-top_rel
-rw-rw---- 1  9 Oct 11 17:10 file-out_abs
-rw-rw---- 1  9 Oct 11 17:10 file-out_rel
-rw-rw---- 1 10 Oct 11 17:10 file-sym1
-rw-rw---- 1 10 Oct 11 17:10 file-sym1_abs
lrwxrwxrwx 1  9 Oct 11 17:10 file-sym1_direct -&gt; file-sym1
-rw-rw---- 1 10 Oct 11 17:10 file-sym1_upover
-rw-rw---- 1 10 Oct 11 17:10 file-sym2_abs
-rw-rw---- 1 10 Oct 11 17:10 file-sym2_upover
-rw-rw---- 1  9 Oct 11 17:10 file-top_abs
-rw-rw---- 1  9 Oct 11 17:10 file-top_rel
dst/sym1/dir-out_rel:
-rw-rw---- 1 13 Oct 11 17:10 dir-out.file
dst/sym1/dir-sym1:
-rw-rw---- 1 14 Oct 11 17:10 dir-sym1.file
dst/sym1/dir-top_rel:
-rw-rw---- 1 13 Oct 11 17:10 dir-top.file
</pre>
<p>Now all the unsafe symlinks noted above are present in the image, but they have changed to the normal files and directories pointed to.</p>
<p><b>Warning:</b></p> <p>This feature lets you copy files outside the context into the image, unlike other container builders where <b>COPY</b> can never access anything outside the context.</p><p>The sources themselves, if symlinks, do not get special treatment:</p> 
<pre>RSYNC /sym1/file-sym1_direct /sym1/file-sym1_upover /dst
</pre>

<pre>dst:
lrwxrwxrwx 1 9 Oct 11 17:10 file-sym1_direct -&gt; file-sym1
</pre>
<p>Note that <b>file-sym1_upover</b> does not appear in the image, despite being named explicitly in the instruction, because it is an unsafe symlink.</p>
<p>If the <i>destination</i> is a symlink to a file, and the source is a file, the link is replaced and the target is unchanged. (If the source is a directory, that is an error.)</p> 
<pre>RUN touch /dst/file-dst &amp;&amp; ln -s file-dst /dst/file-dst_direct
RSYNC /file-top /dst/file-dst_direct
</pre>

<pre>dst:
-rw-rw---- 1 0 Oct 11 17:42 file-dst
-rw-rw---- 1 9 Oct 11 17:42 file-dst_direct
</pre>
<p>If the destination is a symlink to a directory, the link is followed:</p> 
<pre>RUN mkdir /dst/dir-dst &amp;&amp; ln -s dir-dst /dst/dir-dst_direct
RSYNC /file-top /dst/dir-dst_direct
</pre>

<pre>dst:
drwxrwx--- 1 16 Oct 11 17:50 dir-dst
lrwxrwxrwx 1  7 Oct 11 17:50 dir-dst_direct -&gt; dir-dst
dst/dir-dst:
-rw-rw---- 1 9 Oct 11 17:50 file-top
</pre>
<h3>Examples</h3>
<p>Build image <b>bar</b> using <b>./foo/bar/Dockerfile</b> and context directory <b>./foo/bar</b>:</p> 
<pre>$ ch-image build -t bar -f ./foo/bar/Dockerfile ./foo/bar
[...]
grown in 4 instructions: bar
</pre>
<p>Same, but infer the image name and Dockerfile from the context directory path:</p> 
<pre>$ ch-image build ./foo/bar
[...]
grown in 4 instructions: bar
</pre>
<p>Build using humongous vendor compilers you want to bind-mount instead of installing into the image:</p> 
<pre>$ ch-image build --bind /opt/bigvendor:/opt .
$ cat Dockerfile
FROM centos:7
RUN /opt/bin/cc hello.c
#COPY /opt/lib/*.so /usr/local/lib   # fail: COPY doesn’t bind mount
RUN cp /opt/lib/*.so /usr/local/lib  # possible workaround
RUN ldconfig
</pre>
<h2>BUILD-CACHE</h2> 
<pre>$ ch-image [...] build-cache [...]
</pre>
<p>Print basic information about the cache. If <b>-v</b> is given, also print some Git statistics and the Git repository configuration.</p>
<p>If any of the following options are given, do the corresponding operation before printing. Multiple options can be given, in which case they happen in this order.</p> <dl> 
<dt><b><b>--dot</b></b></dt> 
<dd>Create a DOT export of the tree named <b>./build-cache.dot</b> and a PDF rendering <b>./build-cache.pdf</b>. Requires <b>graphviz</b> and <b>git2dot</b>.</dd> 
<dt><b><b>--gc</b></b></dt> 
<dd>Run Git garbage collection on the cache, including full de-duplication of similar files. This will immediately remove all cache entries not currently reachable from a named branch (which is likely to cause corruption if the build cache is being accessed concurrently by another process). The operation can take a long time on large caches.</dd> 
<dt><b><b>--reset</b></b></dt> 
<dd>Clear and re-initialize the build cache.</dd> 
<dt><b><b>--tree</b></b></dt> 
<dd>Print a text tree of the cache using Git’s <b>git log --graph</b> feature. If <b>-v</b> is also given, the tree has more detail.</dd>
</dl>
<h2>DELETE</h2> 
<pre>$ ch-image [...] delete IMAGE_GLOB [IMAGE_GLOB ... ]
</pre>
<p>Delete the image(s) described by each <b>IMAGE_GLOB</b> from the storage directory (including all build stages).</p>
<p><b>IMAGE_GLOB</b> can be either a plain image reference or an image reference with glob characters to match multiple images. For example, <b>ch-image</b> <b>delete 'foo*'</b> will delete all images whose names start with <b>foo</b>. Multiple images and/or globs can also be given in a single command line.</p>
<p>Importantly, this sub-command <i>does not</i> also remove the image from the build cache. Therefore, it can be used to reduce the size of the storage directory, trading off the time needed to retrieve an image from cache.</p>
<p><b>Warning:</b></p> <p>Glob characters must be quoted or otherwise protected from the shell, which also desires to interpret them and will do so incorrectly.</p><h2>GESTALT</h2> 
<pre>$ ch-image [...] gestalt [SELECTOR]
</pre>
<p>Provide information about the configuration and available features &lt;https://apple.fandom.com/wiki/Gestalt&gt; of <b>ch-image</b>. End users generally will not need this; it is intended for testing and debugging.</p>
<p><b>SELECTOR</b> is one of:</p> <ul> <li><b>bucache</b>. Exit successfully if the build cache is available, unsuccessfully with an error message otherwise. With <b>-v</b>, also print version information about dependencies.</li> <li><b>bucache-dot</b>. Exit successfully if build cache DOT trees can be written, unsuccessfully with an error message otherwise. With <b>-v</b>, also print version information about dependencies.</li> <li><b>dependencies</b>. Report dependency problems on standard output, if any, and exit. If all is well, there is no output and the exit is successful; in case of problems, the exit is unsuccessful.</li> <li><b>python-path</b>. Print the path to the Python interpreter in use and exit successfully.</li> <li><b>storage-path</b>. Print the storage directory path and exit successfully.</li>
</ul>
<h2>LIST</h2>
<p>Print information about images. If no argument given, list the images in builder storage.</p> <h3>Synopsis</h3> 
<pre>$ ch-image [...] list [-l] [IMAGE_REF]
</pre>
<h3>Description</h3>
<p>Optional argument:</p> <dl> 
<dt><b><b>-l</b>, <b>--long</b></b></dt> 
<dd>Use long format (name, last change timestamp) when listing images.</dd> 
<dt><b><b>-u</b>, <b>--undeletable</b></b></dt> 
<dd>List images that can be undeleted. Can also be spelled <b>--undeleteable</b>.</dd> 
<dt><b><b>IMAGE_REF</b></b></dt> 
<dd>Print details of what’s known about <b>IMAGE_REF</b>, both locally and in the remote registry, if any.</dd>
</dl>
<h3>Examples</h3>
<p>List images in builder storage:</p> 
<pre>$ ch-image list
alpine:3.17 (amd64)
alpine:latest (amd64)
debian:buster (amd64)
</pre>
<p>Print details about Debian Buster image:</p> 
<pre>$ ch-image list debian:buster
details of image:    debian:buster
in local storage:    no
full remote ref:     registry-1.docker.io:443/library/debian:buster
available remotely:  yes
remote arch-aware:   yes
host architecture:   amd64
archs available:     386       bae2738ed83
                     amd64     98285d32477
                     arm/v7    97247fd4822
                     arm64/v8  122a0342878
</pre>
<p>For remotely available images like Debian Buster, the associated digest is listed beside each available architecture. Importantly, this feature does <i>not</i> provide the hash of the local image, which is only calculated on push.</p> <h2>IMPORT</h2> 
<pre>$ ch-image [...] import PATH IMAGE_REF
</pre>
<p>Copy the image at <b>PATH</b> into builder storage with name <b>IMAGE_REF</b>. <b>PATH</b> can be:</p> <ul> <li>an image directory</li> <li>a tarball with no top-level directory (a.k.a. a “tarbomb &lt;https://en.wikipedia.org/wiki/Tar_(computing)#Tarbomb&gt;”)</li> <li>a standard tarball with one top-level directory</li>
</ul><p>If the imported image contains Charliecloud metadata, that will be imported unchanged, i.e., images exported from <b>ch-image</b> builder storage will be functionally identical when re-imported.</p>
<p><b>Warning:</b></p> <p>Descendant images (i.e., <b>FROM</b> the imported <b>IMAGE_REF</b>) are linked using <b>IMAGE_REF</b> only. If a new image is imported under a new <b>IMAGE_REF</b>, all instructions descending from that <b>IMAGE_REF</b> will still hit, even if the new image is different.</p><h2>PULL</h2>
<p>Pull the image described by the image reference <b>IMAGE_REF</b> from a repository to the local filesystem.</p> <h3>Synopsis</h3> 
<pre>$ ch-image [...] pull [...] IMAGE_REF [DEST_REF]
</pre>
<p>See the FAQ for the gory details on specifying image references.</p> <h3>Description</h3>
<p>Destination:</p> <dl> 
<dt><b><b>DEST_REF</b></b></dt> 
<dd>If specified, use this as the destination image reference, rather than <b>IMAGE_REF</b>. This lets you pull an image with a complicated reference while storing it locally with a simpler one.</dd>
</dl>
<p>Options:</p> <dl> 
<dt><b><b>--last-layer N</b></b></dt> 
<dd>Unpack only <b>N</b> layers, leaving an incomplete image. This option is intended for debugging.</dd> 
<dt><b><b>--parse-only</b></b></dt> 
<dd>Parse <b>IMAGE_REF</b>, print a parse report, and exit successfully without talking to the internet or touching the storage directory.</dd>
</dl>
<p>This script does a fair amount of validation and fixing of the layer tarballs before flattening in order to support unprivileged use despite image problems we frequently see in the wild. For example, device files are ignored, and file and directory permissions are increased to a minimum of <b>rwx------</b> and <b>rw-------</b> respectively. Note, however, that symlinks pointing outside the image are permitted, because they are not resolved until runtime within a container.</p>
<p>The following metadata in the pulled image is retained; all other metadata is currently ignored. (If you have a need for additional metadata, please let us know!)</p> <ul> <li>Current working directory set with <b>WORKDIR</b> is effective in downstream Dockerfiles.</li> <li>Environment variables set with <b>ENV</b> are effective in downstream Dockerfiles and also written to <b>/ch/environment</b> for use in <b>ch-run --set-env</b>.</li> <li>Mount point directories specified with <b>VOLUME</b> are created in the image if they don’t exist, but no other action is taken.</li>
</ul>
<p>Note that some images (e.g., those with a “version 1 manifest”) do not contain metadata. A warning is printed in this case.</p> <h3>Examples</h3>
<p>Download the Debian Buster image matching the host’s architecture and place it in the storage directory:</p> 
<pre>$ uname -m
aarch32
pulling image:    debian:buster
requesting arch:  arm64/v8
manifest list: downloading
manifest: downloading
config: downloading
layer 1/1: c54d940: downloading
flattening image
layer 1/1: c54d940: listing
validating tarball members
resolving whiteouts
layer 1/1: c54d940: extracting
image arch: arm64
done
</pre>
<p>Same, specifying the architecture explicitly:</p> 
<pre>$ ch-image --arch=arm/v7 pull debian:buster
pulling image:    debian:buster
requesting arch:  arm/v7
manifest list: downloading
manifest: downloading
config: downloading
layer 1/1: 8947560: downloading
flattening image
layer 1/1: 8947560: listing
validating tarball members
resolving whiteouts
layer 1/1: 8947560: extracting
image arch: arm (may not match host arm64/v8)
</pre>
<h2>PUSH</h2>
<p>Push the image described by the image reference <b>IMAGE_REF</b> from the local filesystem to a repository.</p> <h3>Synopsis</h3> 
<pre>$ ch-image [...] push [--image DIR] IMAGE_REF [DEST_REF]
</pre>
<p>See the FAQ for the gory details on specifying image references.</p> <h3>Description</h3>
<p>Destination:</p> <dl> 
<dt><b><b>DEST_REF</b></b></dt> 
<dd>If specified, use this as the destination image reference, rather than <b>IMAGE_REF</b>. This lets you push to a repository without permanently adding a tag to the image.</dd>
</dl>
<p>Options:</p> <dl> 
<dt><b><b>--image DIR</b></b></dt> 
<dd>Use the unpacked image located at <b>DIR</b> rather than an image in the storage directory named <b>IMAGE_REF</b>.</dd>
</dl>
<p>Because Charliecloud is fully unprivileged, the owner and group of files in its images are not meaningful in the broader ecosystem. Thus, when pushed, everything in the image is flattened to user:group <b>root:root</b>. Also, setuid/setgid bits are removed, to avoid surprises if the image is pulled by a privileged container implementation.</p> <h3>Examples</h3>
<p>Push a local image to the registry <b>example.com:5000</b> at path <b>/foo/bar</b> with tag <b>latest</b>. Note that in this form, the local image must be named to match that remote reference.</p> 
<pre>$ ch-image push example.com:5000/foo/bar:latest
pushing image:   example.com:5000/foo/bar:latest
layer 1/1: gathering
layer 1/1: preparing
preparing metadata
starting upload
layer 1/1: a1664c4: checking if already in repository
layer 1/1: a1664c4: not present, uploading
config: 89315a2: checking if already in repository
config: 89315a2: not present, uploading
manifest: uploading
cleaning up
done
</pre>
<p>Same, except use local image <b>alpine:3.17</b>. In this form, the local image name does not have to match the destination reference.</p> 
<pre>$ ch-image push alpine:3.17 example.com:5000/foo/bar:latest
pushing image:   alpine:3.17
destination:     example.com:5000/foo/bar:latest
layer 1/1: gathering
layer 1/1: preparing
preparing metadata
starting upload
layer 1/1: a1664c4: checking if already in repository
layer 1/1: a1664c4: not present, uploading
config: 89315a2: checking if already in repository
config: 89315a2: not present, uploading
manifest: uploading
cleaning up
done
</pre>
<p>Same, except use unpacked image located at <b>/var/tmp/image</b> rather than an image in <b>ch-image</b> storage. (Also, the sole layer is already present in the remote registry, so we don’t upload it again.)</p> 
<pre>$ ch-image push --image /var/tmp/image example.com:5000/foo/bar:latest
pushing image:   example.com:5000/foo/bar:latest
image path:      /var/tmp/image
layer 1/1: gathering
layer 1/1: preparing
preparing metadata
starting upload
layer 1/1: 892e38d: checking if already in repository
layer 1/1: 892e38d: already present
config: 546f447: checking if already in repository
config: 546f447: not present, uploading
manifest: uploading
cleaning up
done
</pre>
<h2>RESET</h2> 
<pre>$ ch-image [...] reset
</pre>
<p>Delete all images and cache from ch-image builder storage.</p> <h2>MODIFY</h2>
<p>Modify an image with shell commands, possibly interactively.</p> <h3>Synopsis</h3> 
<pre>$ ch-image [...] shell [...] SOURCE DEST [SCRIPT]
</pre>
<h3>Description</h3>
<p>This subcommand modifies <b>SOURCE</b> using shell commands to create <b>DEST</b>. These commands can be provided either interactively (discouraged) or non-interactively. In the non-interactive case, the commands are repackaged internally into a Dockerfile.</p>
<p>Options:</p> <dl> 
<dt><b><b>-c CMD</b></b></dt> 
<dd>Run <b>CMD</b> as though specified by a <b>RUN</b> instruction. Can be repeated to run multiple commands sequentially.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Execute the shell in interactive mode (by specifying <b>-i</b> to it) even if standard input is not a TTY.</dd> 
<dt><b><b>-S</b>, <b>--shell SHELL</b></b></dt> 
<dd>Use <b>SHELL</b> instead of the default <b>/bin/sh</b>.</dd>
</dl>
<p>The following options are shared with <b>ch-image build</b>. For more details about these options, see the section on build.</p> <dl> 
<dt><b><b>-b</b>, <b>--bind SRC[:DST]</b></b></dt> 
<dd>For <b>RUN</b> instructions only, bind-mount <b>SRC</b> at guest <b>DST</b>.</dd> 
<dt><b><b>--build-arg KEY[=VALUE]</b></b></dt> 
<dd>Set build-time variable <b>KEY</b> defined by <b>ARG</b> instruction to <b>VALUE</b>.</dd> 
<dt><b><b>--force[=MODE]</b></b></dt> 
<dd>Use unprivileged build with root emulation mode <b>MODE</b>.</dd> 
<dt><b><b>--force-cmd=CMD,ARG1[,ARG2...]</b></b></dt> 
<dd>If command <b>CMD</b> is found in a <b>RUN</b> instruction, add the comma-separated <b>ARGs</b> to it.</dd>
</dl>
<p><b>ch-image modify</b> operates in one of the following three modes. If the mode desired is ambiguous, that is an error.</p> <h3>Non-interactive mode, commands specified with <b>-c</b></h3>
<p>The following are equivalent:</p> 
<pre>$ ch-image modify -S /bin/ash -c 'echo hello' -c 'echo world' foo bar
</pre>
<p>and:</p> 
<pre>$ ch-image build -t bar &lt;&lt;'EOF'
FROM foo
SHELL /bin/ash
RUN echo hello
RUN echo world
EOF
</pre>
<p><b>ch-image</b> simply builds a Dockerfile internally that uses <b>foo</b> as a base image, starts with an appropriate <b>SHELL</b> if <b>-S</b> was given, converts each <b>-c</b> to a <b>RUN</b> command, and executes this Dockerfile to produce image <b>bar</b>. As with regular Dockerfiles, if any command fails, the build fails and no further commands are attempted.</p>
<p>This mode provides detailed image provenance just like a Dockerfile.</p> <h3>Non-interactive mode using a shell script</h3>
<p>The following are equivalent:</p> 
<pre>$ ch-image modify foo bar /baz/qux.sh
</pre>
<p>and:</p> 
<pre>$ ch-image build -t bar -f - / &lt;&lt;'EOF'
FROM foo
COPY /baz/qux.sh /ch/script.sh
RUN /bin/sh /ch/script.sh
</pre>
<p>That is, <b>ch-image</b> uses <b>COPY</b> to put the script inside the image, then runs it.</p>
<p>If <b>SCRIPT</b> is not provided, standard input is not a TTY, and <b>-i</b> is not specified, a script is read from stdin instead. In this case, standard input is copied in full to a file in a temporary directory, which is used as the context. The file’s modification time is set to 1993-10-21T10:00:00Z and its name to a hash of the content, so the cache hits if the content is the same and misses if not. That is, the following are equivalent:</p> 
<pre>$ ch-image modify foo bar &lt;&lt;'EOF'
echo hello world
EOF
</pre>
<p>and:</p> 
<pre>$ ctx=$(mktemp -d)
$ cat &gt; $ctx/foo &lt;&lt;'EOF'
echo hello world
EOF
$ hash=$(md5sum $ctx/foo)
$ mv $ctx/foo $ctx/$hash
$ touch -d 1993-10-21T10:00:00Z $ctx/$hash
$ ch-image build -t bar -f - $ctx &lt;&lt;EOF
FROM foo
COPY $hash /ch/script.sh   # note: substituted by shell, not ch-image(1)
RUN /bin/sh /ch/script.sh
</pre>
<p>Importantly:</p> <dl> 
<dt>1.</dt> 
<dd>Any shebang line is ignored.</dd> 
<dt>2.</dt> 
<dd>The script receives no arguments.</dd> 
<dt>3.</dt> 
<dd>Cache semantics are the same as a normal <b>COPY</b> instruction, i.e., if the script’s name, permissions, size, or modification time change, then the <b>COPY</b> is re-executed. Be cognizant in particular of mtime when creating the file automatically (this is why a script is also accepted on standard input).</dd>
</dl><p>If the shell exits successfully (i.e., exit code zero), the image changes are saved; if unsuccessfully, they are discarded. Thus, judicious use of <b>set -e</b>, explicit <b>exit</b>, etc. are recommended.</p>
<p>This mode does work with the cache but provides a looser and less transparent provenance than a Dockerfile.</p> <h3>Interactive mode</h3>
<p><b>Warning:</b></p> <p>Interactive mode is strongly discouraged because it gives no record of how an image was created and interacts poorly with the build cache. Even when iterating a container, it rarely saves time over editing a Dockerfile or shell script. Only use it if you really know what you are doing.</p><p>If <b>SCRIPT</b> is not provided and standard input <i>is</i> a TTY, or if <b>-i</b> is specified <b>ch-image modify</b> opens an interactive shell. That is, the following are roughly equivalent (assuming a terminal):</p> 
<pre>$ ch-image modify foo bar
</pre>
<p>and:</p> 
<pre>$ ch-convert foo /tmp/foo
$ ch-run -w /tmp/foo -- /bin/sh -i
[... interactive session ...]
$ ch-convert /tmp/foo bar
</pre>
<p>except that the parent of image <b>bar</b> is <b>foo</b> rather than the empty root image.</p>
<p>This mode largely defeats the cache. While images descending from <b>DEST</b> will use the latest version (as <b>FROM</b> normally behaves), no other operations can re-use the results with a cache hit, and <b>ch-image modify</b> cannot have a cache hit itself. (This is implemented with a random state ID.) We reasoned that making an interactive session cache-aware would be too difficult both conceptually and to implement. The mode is much like <b>ch-image import</b> in this regard.</p>
<p>For example, starting with a non-empty cache:</p> 
<pre>$ ch-image build-cache --tree
 *  (bar) IMPORT bar
 | *  (foo) IMPORT foo
 |/
 *  (root) ROOT
 named images:       3
 state IDs:          3
 large files:        0
 commits:            3
 internal files:     7 K
 disk used:        227 MiB
 $ ch-image modify foo baz
 copying image from cache ...
 [...]
 &gt; exit
 $ ch-image build-cache --tree
 *  (baz) MODIFY interactive
 *  (foo) IMPORT foo
 | *  (bar) IMPORT bar
 |/
 *  (root) ROOT
 named images:       4
 state IDs:          4
 large files:        0
 commits:            4
 internal files:     7 K
 disk used:        227 MiB
</pre>
<h2>UNDELETE</h2> 
<pre>$ ch-image [...] undelete IMAGE_REF
</pre>
<p>If <b>IMAGE_REF</b> has been deleted but is in the build cache, recover it from the cache. Only available when the cache is enabled, and will not overwrite <b>IMAGE_REF</b> if it exists.</p> <h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b><b>CH_IMAGE_USERNAME</b>, <b>CH_IMAGE_PASSWORD</b></b></dt> 
<dd>Username and password for registry authentication. <b>See important caveats</b> <b>in section “Authentication” above.</b></dd>
</dl><dl> 
<dt><b><b>CH_LOG_FILE</b></b></dt> 
<dd>If set, append log chatter to this file, rather than standard error. This is useful for debugging situations where standard error is consumed or lost. <p>Also sets verbose mode if not already set (equivalent to <b>--verbose</b>).</p> </dd> 
<dt><b><b>CH_LOG_FESTOON</b></b></dt> 
<dd>If set, prepend PID and timestamp to logged chatter.</dd> 
<dt><b><b>CH_XATTRS</b></b></dt> 
<dd>If set, save xattrs in the build cache and restore them when rebuilding from the cache (equivalent to <b>--xattrs</b>).</dd>
</dl><h2>REPORTING BUGS</h2>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>charliecloud(7)</p>
<p>Full documentation at: &lt;&lt;https://hpc.github.io/charliecloud&gt;&gt;</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
