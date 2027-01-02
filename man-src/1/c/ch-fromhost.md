---
title: "ch-fromhost(1)"
name: "ch-fromhost"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch-fromhost/"
description: "ch-fromhost – Inject files from the host into an image directory, with various magic"
---

<p>ch-fromhost – Inject files from the host into an image directory, with various magic</p> <h2>SYNOPSIS</h2>
<pre><code>$ ch-fromhost [OPTION ...] [FILE_OPTION ...] IMGDIR</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b></p> <p>This command is experimental. Features may be incomplete and/or buggy. Please report any issues you find, so we can fix them!</p><p>Inject files from the host into the Charliecloud image directory <b>IMGDIR</b>.</p>
<p>The purpose of this command is to inject arbitrary host files into a container necessary to access host specific resources; usually GPU or proprietary interconnects. <b>It is not a general copy-to-image tool</b>; see further discussion on use cases below.</p>
<p>It should be run after:code:<i>ch-convert</i> and before <b>ch-run</b>. After invocation, the image is no longer portable to other hosts.</p>
<p>Injection is not atomic; if an error occurs partway through injection, the image is left in an undefined state and should be re-unpacked from storage. Injection is currently implemented using a simple file copy, but that may change in the future.</p>
<p>Arbitrary file and libfabric injection are handled differently.</p> <h3>Arbitrary files</h3>
<p>Arbitrary file paths that contain the strings <b>/bin</b> or <b>/sbin</b> are assumed to be executables and placed in <b>/usr/bin</b> within the container. Paths that are not loadable libfabric providers and contain the strings <b>/lib</b> or <b>.so</b> are assumed to be shared libraries and are placed in the first-priority directory reported by <b>ldconfig</b> (see <b>--lib-path</b> below). Other files are placed in the directory specified by <b>--dest</b>.</p>
<p>If any shared libraries are injected, run <b>ldconfig</b> inside the container (using <b>ch-run -w</b>) after injection.</p> <h3>Libfabric</h3>
<p>MPI implementations have numerous ways of communicating messages over interconnects. We use libfabric (OFI), an OpenFabric framework that exports fabric communication services to applications, to manage these communications with built-in, or loadable, fabric providers.</p> <ul> <li>&lt;https://ofiwg.github.io/libfabric&gt;</li> <li>&lt;https://ofiwg.github.io/libfabric/v1.14.0/man/fi_provider.3.html&gt;</li>
</ul>
<p>Using OFI, we can (a) uniformly manage fabric communication services for both OpenMPI and MPICH, and (b) use simplified methods of accessing proprietary host hardware, e.g., Cray’s Gemini/Aries and Slingshot (CXI).</p>
<p>OFI providers implement the application facing software interfaces needed to access network specific protocols, drivers, and hardware. Loadable providers, i.e., compiled OFI libraries that end in <b>-fi.so</b>, for example, Cray’s <b>libgnix-fi.so</b>, can be copied into, and used, by an image with a MPI configured against OFI. Alternatively, the image’s <b>libfabric.so</b> can be overwritten with the host’s. See details and quirks below.</p> <h2>OPTIONS</h2> <h3>To specify which files to inject</h3> <dl> 
<dt><b><b>-c</b>, <b>--cmd CMD</b></b></dt> 
<dd>Inject files listed in the standard output of command <b>CMD</b>.</dd> 
<dt><b><b>-f</b>, <b>--file FILE</b></b></dt> 
<dd>Inject files listed in the file <b>FILE</b>.</dd> 
<dt><b><b>-p</b>, <b>--path PATH</b></b></dt> 
<dd>Inject the file at <b>PATH</b>.</dd> 
<dt><b><b>--cray-cxi</b></b></dt> 
<dd>Inject cray-libfabric for slingshot. This is equivalent to <b>--path $CH_FROMHOST_OFI_CXI</b>, where <b>$CH_FROMHOST_OFI_CXI</b> is the path to the Cray host libfabric <b>libfabric.so</b>.</dd> 
<dt><b><b>--cray-gni</b></b></dt> 
<dd>Inject cray gemini/aries GNI libfabric provider <b>libgnix-fi.so</b>. This is equivalent to <b>--fi-provider $CH_FROMHOST_OFI_GNI</b>, where <b>CH_FROMHOST_OFI_GNI</b> is the path to the Cray host ugni provider <b>libgnix-fi.so</b>.</dd> 
<dt><b><b>--nvidia</b></b></dt> 
<dd>Use <b>nvidia-container-cli list</b> (from <b>libnvidia-container</b>) to find executables and libraries to inject.</dd>
</dl>
<p>These can be repeated, and at least one must be specified.</p> <h3>To specify the destination within the image</h3> <dl> 
<dt><b><b>-d</b>, <b>--dest DST</b></b></dt> 
<dd>Place files specified later in directory <b>IMGDIR/DST</b>, overriding the inferred destination, if any. If a file’s destination cannot be inferred and <b>--dest</b> has not been specified, exit with an error. This can be repeated to place files in varying destinations.</dd>
</dl>
<h3>Additional arguments</h3> <dl> 
<dt><b><b>--print-cray-fi</b></b></dt> 
<dd>Print inferred destination for libfabric replacement.</dd> 
<dt><b><b>--print-fi</b></b></dt> 
<dd>Print the guest destination path for libfabric provider(s).</dd> 
<dt><b><b>--print-lib</b></b></dt> 
<dd>Print the guest destination path for shared libraries inferred as described above.</dd> 
<dt><b><b>--no-ldconfig</b></b></dt> 
<dd>Don’t run <b>ldconfig</b> even if we appear to have injected shared libraries.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Be more verbose about what is going on. Can be repeated.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit.</dd>
</dl>
<p><b>Warning:</b></p> <p><b>ldconfig</b> often prints scary-looking warnings on stderr even everything is going well. By default, we suppress these, but you can see them with sufficient verbosity. For example:</p> 
<pre>$ ch-fromhost --print-lib /var/tmp/bullseye
/usr/local/lib
$ ch-fromhost -v --print-lib /var/tmp/bullseye
asking ldconfig for inferred shared library destination
inferred shared library destination: /var/tmp/bullseye//usr/local/lib
/usr/local/lib
$ ch-fromhost -v -v --print-lib /var/tmp/bullseye
asking ldconfig for inferred shared library destination
/sbin/ldconfig: Can't stat /usr/local/lib/x86_64-linux-gnu: No such file or directory
/sbin/ldconfig: Path `/lib/x86_64-linux-gnu' given more than once
/sbin/ldconfig: Path `/usr/lib/x86_64-linux-gnu' given more than once
/sbin/ldconfig: /lib/x86_64-linux-gnu/ld-2.31.so is the dynamic linker, ignoring
inferred shared library destination: /var/tmp/bullseye//usr/local/lib
/usr/local/lib
</pre>
<p>See issue #732 &lt;https://github.com/hpc/charliecloud/issues/732&gt; for an example of how this was confusing for users.</p>
<h2>WHEN TO USE CH-FROMHOST</h2>
<p>This command does a lot of heuristic magic; while it <i>can</i> copy arbitrary files into an image, this usage is discouraged and prone to error. Here are some use cases and the recommended approach:</p> <dl> 
<dt>1.</dt> 
<dd><i>I have some files on my build host that I want to include in the image.</i> Use the <b>COPY</b> instruction within your Dockerfile. Note that it’s OK to build an image that meets your specific needs but isn’t generally portable, e.g., only runs on specific micro-architectures you’re using.</dd> 
<dt>2.</dt> 
<dd><i>I have an already built image and want to install a program I compiled</i> <i>separately into the image.</i> Consider whether a building a new derived image with a Dockerfile is appropriate. Another good option is to bind-mount the directory containing your program at run time. A less good option is to <b><a href="/docs/linux/man/1-cp/">cp</a>(1)</b> the program into your image, because this permanently alters the image in a non-reproducible way.</dd> 
<dt>3.</dt> 
<dd><i>I have some shared libraries that I need in the image for functionality or</i> <i>performance, and they aren’t available in a place where I can use</i> <b>COPY</b>. This is the intended use case of <b>ch-fromhost</b>. You can use <b>--cmd</b>, <b>--file</b>, <b>--ofi</b>, and/or <b>--path</b> to put together a custom solution. But, please consider filing an issue so we can package your functionality with a tidy option like <b>--nvidia</b>.</dd>
</dl><h2>LIBFABRIC USAGE AND QUIRKS</h2>
<p>The implementation of libfabric provider injection and replacement is experimental and has a couple quirks.</p> <dl> 
<dt>1.</dt> 
<dd>Containers must have the following software installed:</dd>
</dl> <dl> 
<dt>a.</dt> 
<dd>libfabric (&lt;https://ofiwg.github.io/libfabric/&gt;). See <b>charliecloud/examples/Dockerfile.libfabric</b>.</dd> 
<dt>b.</dt> 
<dd>Corresponding open source MPI implementation configured and built against the container libfabric, e.g., - MPICH &lt;https://www.mpich.org/&gt;, or - OpenMPI &lt;https://www.open-mpi.org/&gt;. See <b>charliecloud/examples/Dockerfile.mpich</b> and <b>charliecloud/examples/Dockerfile.openmpi</b>.</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>At run time, a libfabric provider can be specified with the variable <b>FI_PROVIDER</b>. The path to search for shared providers can be specified with <b>FI_PROVIDER_PATH</b>. These variables can be inherited from the host or explicitly set with the container’s environment file <b>/ch/environment</b> via <b>--set-env</b>. <p>To avoid issues and reduce complexity, the inferred injection destination for libfabric providers and replacement will always at the path in the image where <b>libfabric.so</b> is found.</p> </dd> 
<dt>3.</dt> 
<dd>The Cray GNI loadable provider, <b>libgnix-fi.so</b>, will link to compiler(s) in the programming environment by default. For example, if it is built under the <b>PrgEnv-intel</b> programming environment, it will have links to files at paths <b>/opt/gcc</b> and <b>/opt/intel</b> that <b>ch-run</b> will not bind automatically. <p>Managing all possible bind mount paths is untenable. Thus, this experimental implementation injects libraries linked to a <b>libgnix-fi.so</b> built with the minimal modules necessary to compile, i.e.:</p> </dd>
</dl> <ul> <li>modules</li> <li>craype-network-aries</li> <li>eproxy</li> <li>slurm</li> <li>cray-mpich</li> <li>craype-haswell</li> <li>craype-hugepages2M</li>
</ul>
<p>A Cray GNI provider linked against more complicated PE’s will still work, assuming 1) the user explicitly bind-mounts missing libraries listed from its <b>ldd</b> output, and 2) all such libraries do not conflict with container functionality, e.g., <b>glibc.so</b>, etc.</p>
<dl> 
<dt>4.</dt> 
<dd>At the time of this writing, a Cray Slingshot optimized provider is not available; however, recent libfabric source activity indicates there may be at some point, see: &lt;https://github.com/ofiwg/libfabric/pull/7839We&gt;. <p>For now, on Cray systems with Slingshot, CXI, we need overwrite the container’s <b>libfabric.so</b> with the hosts using <b>--path</b>. See examples for details.</p> </dd> 
<dt>5.</dt> 
<dd>Tested only for C programs compiled with GCC. Additional bind mount or kludging may be needed for untested use cases. If you’d like to use another compiler or programming environment, please get in touch so we can implement the necessary support.</dd>
</dl><p>Please file a bug if we missed anything above or if you know how to make the code better.</p> <h2>NOTES</h2>
<p>Symbolic links are dereferenced, i.e., the files pointed to are injected, not the links themselves.</p>
<p>As a corollary, do not include symlinks to shared libraries. These will be re-created by <b>ldconfig</b>.</p>
<p>There are two alternate approaches for nVidia GPU libraries:</p> <dl> 
<dt>1.</dt> 
<dd>Link <b>libnvidia-containers</b> into <b>ch-run</b> and call the library functions directly. However, this would mean that Charliecloud would either (a) need to be compiled differently on machines with and without nVidia GPUs or (b) have <b>libnvidia-containers</b> available even on machines without nVidia GPUs. Neither of these is consistent with Charliecloud’s philosophies of simplicity and minimal dependencies.</dd> 
<dt>2.</dt> 
<dd>Use <b>nvidia-container-cli configure</b> to do the injecting. This would require that containers have a half-started state, where the namespaces are active and everything is mounted but <b><a href="/docs/linux/man/2-pivot_root/">pivot_root</a>(2)</b> has not been performed. This is not feasible because Charliecloud has no notion of a half-started container.</dd>
</dl>
<p>Further, while these alternate approaches would simplify or eliminate this script for nVidia GPUs, they would not solve the problem for other situations.</p> <h2>BUGS</h2>
<p>File paths may not contain colons or newlines.</p>
<p><b>ldconfig</b> tends to print <b>stat</b> errors; these are typically non-fatal and occur when trying to probe common library paths. See issue #732 &lt;https://github.com/hpc/charliecloud/issues/732&gt;.</p> <h2>EXAMPLES</h2> <h3>libfabric</h3>
<p>Cray Slingshot CXI injection.</p>
<p>Replace image libabfric, i.e., <b>libfabric.so</b>, with Cray host’s libfabric at host path <b>/opt/cray-libfabric/lib64/libfabric.so</b>.</p> 
<pre>$ ch-fromhost -v --path /opt/cray-libfabric/lib64/libfabric.so /tmp/ompi
[ debug ] queueing files
[ debug ]    cray libfabric: /opt/cray-libfabric/lib64/libfabric.so
[ debug ] searching image for inferred libfabric destination
[ debug ]    found /tmp/ompi/usr/local/lib/libfabric.so
[ debug ] adding cray libfabric libraries
[ debug ]    skipping /lib64/libcom_err.so.2
[...]
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libcxi.so.1
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libcxi.so.1.2.1
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libjson-c.so.3
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libjson-c.so.3.0.1
[...]
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libssh.so.4
[ debug ] queueing files
[ debug ]    shared library: /usr/lib64/libssh.so.4.7.4
[...]
[ debug ] inferred shared library destination: /tmp/ompi//usr/local/lib
[ debug ] injecting into image: /tmp/ompi/
[ debug ]    mkdir -p /tmp/ompi//var/lib/hugetlbfs
[ debug ]    mkdir -p /tmp/ompi//var/spool/slurmd
[ debug ]    echo '/usr/lib64' &gt;&gt; /tmp/ompi//etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    /opt/cray-libfabric/lib64/libfabric.so -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libcxi.so.1 -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libcxi.so.1.2.1 -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libjson-c.so.3 -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libjson-c.so.3.0.1 -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libssh.so.4 -&gt; /usr/local/lib (inferred)
[ debug ]    /usr/lib64/libssh.so.4.7.4 -&gt; /usr/local/lib (inferred)
[ debug ] running ldconfig
[ debug ]    ch-run -w /tmp/ompi/ -- /sbin/ldconfig
[ debug ] validating ldconfig cache
done
</pre>
<p>Same as above, except also inject Cray’s <b>fi_info</b> to verify Slingshot provider access.</p> 
<pre>$ ch-fromhost -v --path /opt/cray/libfabric/1.15.0.0/lib64/libfabric.so \
              -d /usr/local/bin \
              --path /opt/cray/libfabric/1.15.0.0/lib64/libfabric.so \
              /tmp/ompi
[...]
$ ch-run /tmp/ompi/ -- fi_info -p cxi
provider: cxi
  fabric: cxi
  [...]
  type: FI_EP_RDM
  protocol: FI_PROTO_CXI
</pre>
<p>Cray GNI shared provider injection.</p>
<p>Add Cray host built GNI provider <b>libgnix-fi.so</b> to the image and verify with <b>fi_info</b>.</p> 
<pre>$ ch-fromhost -v --path /home/ofi/libgnix-fi.so /tmp/ompi
[ debug ] queueing files
[ debug ]    libfabric shared provider: /home/ofi/libgnix-fi.so
[ debug ] searching /tmp/ompi for libfabric shared provider destination
[ debug ]    found: /tmp/ompi/usr/local/lib/libfabric.so
[ debug ] inferred provider destination: //usr/local/lib/libfabric
[ debug ] injecting into image: /tmp/ompi
[ debug ]    mkdir -p /tmp/ompi//usr/local/lib/libfabric
[ debug ]    mkdir -p /tmp/ompi/var/lib/hugetlbfs
[ debug ]    mkdir -p /tmp/ompi/var/opt/cray/alps/spool
[ debug ]    mkdir -p /tmp/ompi/opt/cray/wlm_detect
[ debug ]    mkdir -p /tmp/ompi/etc/opt/cray/wlm_detect
[ debug ]    mkdir -p /tmp/ompi/opt/cray/udreg
[ debug ]    mkdir -p /tmp/ompi/opt/cray/xpmem
[ debug ]    mkdir -p /tmp/ompi/opt/cray/ugni
[ debug ]    mkdir -p /tmp/ompi/opt/cray/alps
[ debug ]    echo '/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/opt/cray/alps/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/opt/cray/udreg/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/opt/cray/ugni/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/opt/cray/wlm_detect/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/opt/cray/xpmem/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    echo '/usr/lib64' &gt;&gt; /tmp/ompi/etc/ld.so.conf.d/ch-ofi.conf
[ debug ]    /home/ofi/libgnix-fi.so -&gt; //usr/local/lib/libfabric (inferred)
[ debug ] running ldconfig
[ debug ]    ch-run -w /tmp/ompi -- /sbin/ldconfig
[ debug ] validating ldconfig cache
done
$ ch-run /tmp/ompi -- fi_info -p gni
provider: gni
  fabric: gni
  [...]
  type: FI_EP_RDM
  protocol: FI_PROTO_GNI
</pre>
<h3>Arbitrary</h3>
<p>Place shared library <b>/usr/lib64/libfoo.so</b> at path <b>/usr/lib/libfoo.so</b> (assuming <b>/usr/lib</b> is the first directory searched by the dynamic loader in the image), within the image <b>/var/tmp/baz</b> and executable <b>/bin/bar</b> at path <b>/usr/bin/bar</b>. Then, create appropriate symlinks to <b>libfoo</b> and update the <b>ld.so</b> cache.</p> 
<pre>$ cat qux.txt
/bin/bar
/usr/lib64/libfoo.so
$ ch-fromhost --file qux.txt /var/tmp/baz
</pre>
<p>Same as above:</p> 
<pre>$ ch-fromhost --cmd 'cat qux.txt' /var/tmp/baz
</pre>
<p>Same as above:</p> 
<pre>$ ch-fromhost --path /bin/bar --path /usr/lib64/libfoo.so /var/tmp/baz
</pre>
<p>Same as above, but place the files into <b>/corge</b> instead (and the shared library will not be found by <b>ldconfig</b>):</p> 
<pre>$ ch-fromhost --dest /corge --file qux.txt /var/tmp/baz
</pre>
<p>Same as above, and also place file <b>/etc/quux</b> at <b>/etc/quux</b> within the container:</p> 
<pre>$ ch-fromhost --file qux.txt --dest /etc --path /etc/quux /var/tmp/baz
</pre>
<p>Inject the executables and libraries recommended by nVidia into the image, and then run <b>ldconfig</b>:</p> 
<pre>$ ch-fromhost --nvidia /var/tmp/baz
asking ldconfig for shared library destination
/sbin/ldconfig: Can’t stat /libx32: No such file or directory
/sbin/ldconfig: Can’t stat /usr/libx32: No such file or directory
shared library destination: /usr/lib64//bind9-export
injecting into image: /var/tmp/baz
  /usr/bin/nvidia-smi -&gt; /usr/bin (inferred)
  /usr/bin/nvidia-debugdump -&gt; /usr/bin (inferred)
  /usr/bin/nvidia-persistenced -&gt; /usr/bin (inferred)
  /usr/bin/nvidia-cuda-mps-control -&gt; /usr/bin (inferred)
  /usr/bin/nvidia-cuda-mps-server -&gt; /usr/bin (inferred)
  /usr/lib64/libnvidia-ml.so.460.32.03 -&gt; /usr/lib64//bind9-export (inferred)
  /usr/lib64/libnvidia-cfg.so.460.32.03 -&gt; /usr/lib64//bind9-export (inferred)
[...]
  /usr/lib64/libGLESv2_nvidia.so.460.32.03 -&gt; /usr/lib64//bind9-export (inferred)
  /usr/lib64/libGLESv1_CM_nvidia.so.460.32.03 -&gt; /usr/lib64//bind9-export (inferred)
running ldconfig
</pre>
<h2>ACKNOWLEDGEMENTS</h2>
<p>This command was inspired by the similar Shifter &lt;http://www.nersc.gov/research-and-development/user-defined-images/&gt; feature that allows Shifter containers to use the Cray Aries network. We particularly appreciate the help provided by Shane Canon and Doug Jacobsen during our implementation of <b>--cray-mpi</b>.</p>
<p>We appreciate the advice of Ryan Olson at nVidia on implementing <b>--nvidia</b>.</p> <h2>REPORTING BUGS</h2>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>charliecloud(7)</p>
<p>Full documentation at: &lt;&lt;https://hpc.github.io/charliecloud&gt;&gt;</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
