---
title: "singularity-build(1)"
name: "singularity-build"
section: "1"
letter: "s"
url: "/docs/linux/man/1-singularity-build/"
description: "apptainer-build – Build an Apptainer image"
---

<p>apptainer-build – Build an Apptainer image</p>

 <h2>SYNOPSIS</h2>
<pre><code>apptainer build [local options...]</code></pre><h2>DESCRIPTION</h2>
<p>IMAGE PATH:</p>

<p>When Apptainer builds the container, output can be one of a few formats:</p>

<pre>  default:    The compressed Apptainer read only image format (default)
  sandbox:    This is a read-write container within a directory structure
</pre>

<p>note: It is a common workflow to use the &quot;sandbox&quot; mode for development of the <br/> container, and then build it as a default Apptainer image for production <br/> use. The default format is immutable.</p>

<p>BUILD SPEC:</p>

<p>The build spec target is a definition (def) file, local image, or URI that can <br/> be used to create an Apptainer container. Several different local target <br/> formats exist:</p>

<pre>  def file  : This is a recipe for building a container (examples below)
  directory:  A directory structure containing a (ch)root file system
  image:      A local image on your machine (will convert to sif if
              it is legacy format)
</pre>

<p>Targets can also be remote and defined by a URI of the following formats:</p>

<pre>  library://  an image library (no default)
  docker://   a Docker/OCI registry (default Docker Hub)
  shub://     an Apptainer registry (default Singularity Hub)
  oras://     an OCI registry that holds SIF files using ORAS
</pre>

<p>Temporary files:</p>

<p>The location used for temporary directories defaults to '/tmp' but <br/> can be overridden by the TMPDIR environment variable, and that can be <br/> overridden by the APPTAINER_TMPDIR environment variable. The <br/> temporary directory used during a build must be on a filesystem that <br/> has enough space to hold the entire container image, uncompressed, <br/> including any temporary files that are created and later removed <br/> during the build. You may need to set APPTAINER_TMPDIR or TMPDIR when <br/> building a large container on a system that has a small /tmp filesystem.</p>

 <h2>OPTIONS</h2>
<p><b>--arch</b>=&quot;arm64&quot; 	architecture to build for</p>

<p><b>--arch-variant</b>=&quot;&quot; 	architecture variant to build for</p>

<p><b>--authfile</b>=&quot;&quot; 	Docker-style authentication file to use for writing/reading OCI registry credentials</p>

<p><b>-B</b>, <b>--bind</b>=[] 	a user-bind path specification. spec has the format src[:dest[:opts]],where src and dest are outside and inside paths. If dest is not given,it is set equal to src. Mount options ('opts') may be specified as 'ro'(read-only) or 'rw' (read/write, which is the default).Multiple bind paths can be given by a comma separated list.</p>

<p><b>--build-arg</b>=[] 	defines variable=value to replace {{ variable }} entries in build definition file</p>

<p><b>--build-arg-file</b>=&quot;&quot; 	specifies a file containing variable=value lines to replace '{{ variable }}' with value in build definition files</p>

<p><b>--disable-cache</b>[=false] 	do not use cache or create cache</p>

<p><b>--docker-host</b>=&quot;&quot; 	specify a custom Docker daemon host</p>

<p><b>--docker-login</b>[=false] 	login to a Docker Repository interactively</p>

<p><b>-e</b>, <b>--encrypt</b>[=false] 	build an image with an encrypted file system</p>

<p><b>-f</b>, <b>--fakeroot</b>[=false] 	build with the appearance of running as root (default when building from a definition file unprivileged)</p>

<p><b>--fix-perms</b>[=false] 	ensure owner has rwX permissions on all container content for oci/docker sources</p>

<p><b>-F</b>, <b>--force</b>[=false] 	overwrite an image file if it exists</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for build</p>

<p><b>--json</b>[=false] 	interpret build definition as JSON</p>

<p><b>--library</b>=&quot;&quot; 	container Library URL</p>

<p><b>--mksquashfs-args</b>=&quot;&quot; 	extra arguments to pass to mksquashfs when creating SIF files</p>

<p><b>--mount</b>=[] 	a mount specification e.g. 'type=bind,source=/opt,destination=/hostopt'.</p>

<p><b>--no-cleanup</b>[=false] 	do NOT clean up bundle after failed build, can be helpful for debugging</p>

<p><b>--no-https</b>[=false] 	use http instead of https for docker:// oras:// and library:///... URIs</p>

<p><b>-T</b>, <b>--notest</b>[=false] 	build without running tests in %test section</p>

<p><b>--nv</b>[=false] 	inject host Nvidia libraries during build for post and test sections</p>

<p><b>--nvccli</b>[=false] 	use nvidia-container-cli for GPU setup (experimental)</p>

<p><b>--passphrase</b>[=false] 	prompt for an encryption passphrase</p>

<p><b>--pem-path</b>=&quot;&quot; 	enter an path to a PEM formatted RSA key for an encrypted container</p>

<p><b>--rocm</b>[=false] 	inject host Rocm libraries during build for post and test sections</p>

<p><b>-s</b>, <b>--sandbox</b>[=false] 	build image as sandbox format (chroot directory structure)</p>

<p><b>--section</b>=[all] 	only run specific section(s) of deffile (setup, post, files, environment, test, labels, none)</p>

<p><b>-u</b>, <b>--update</b>[=false] 	run definition over existing container (skips header)</p>

<p><b>--userns</b>[=false] 	build without using setuid even if available</p>

<p><b>--warn-unused-build-args</b>[=false] 	shows warning instead of fatal message when build args are not exact matched</p>

<p><b>--writable-tmpfs</b>[=false] 	during the %test section, makes the file system accessible as read-write with non persistent data (with overlay support only)</p>

 <h2>EXAMPLE</h2>
<pre>  DEF FILE BASE OS:
      Library:
          Bootstrap: library
          From: debian:9
      Docker:
          Bootstrap: docker
          From: tensorflow/tensorflow:latest
          IncludeCmd: yes # Use the CMD as runscript instead of ENTRYPOINT
      Singularity Hub:
          Bootstrap: shub
          From: singularityhub/centos
      YUM/RHEL:
          Bootstrap: yum
          OSVersion: 7
          MirrorURL: http://mirror.centos.org/centos-%{OSVERSION}/%{OSVERSION}/os/x86_64/
          Include: yum
      SUSE:
          Bootstrap: zypper # on SLE system registration of build host is used
          Include: zypper
      
      openSUSE:
          Bootstrap: zypper
          MirrorURL: http://download.opensuse.org/distribution/openSUSE-stable/repo/oss
          Include: zypper
      Debian/Ubuntu:
          Bootstrap: debootstrap
          OSVersion: trusty
          MirrorURL: http://us.archive.ubuntu.com/ubuntu/
      Local Image:
          Bootstrap: localimage
          From: /home/dave/starter.img
      Scratch:
          Bootstrap: scratch # Populate the container with a minimal rootfs in %setup
  DEFFILE SECTIONS:
  The following sections are presented in the order of processing, with the exception
  that labels and environment can also be manipulated in %post.
      %pre
          echo &quot;This is a scriptlet that will be executed on the host, as root before&quot;
          echo &quot;the container has been bootstrapped. This section is not commonly used.&quot;
      %setup
          echo &quot;This is a scriptlet that will be executed on the host, as root, after&quot;
          echo &quot;the container has been bootstrapped. To install things into the container&quot;
          echo &quot;reference the file system location with $APPTAINER_ROOTFS.&quot;
      %files
          /path/on/host/file.txt /path/on/container/file.txt
          relative_file.txt /path/on/container/relative_file.txt
      %post
          echo &quot;This scriptlet section will be executed from within the container after&quot;
          echo &quot;the bootstrap/base has been created and setup.&quot;
      %environment
          LUKE=goodguy
          VADER=badguy
          HAN=someguy
          export HAN VADER LUKE
      %test
          echo &quot;Define any test commands that should be executed after container has been&quot;
          echo &quot;built. This scriptlet will be executed from within the running container&quot;
          echo &quot;as the root user. Pay attention to the exit/return value of this scriptlet&quot;
          echo &quot;as any non-zero exit code will be assumed as failure.&quot;
          exit 0
      %runscript
          echo &quot;Define actions for the container to be executed with the run command or&quot;
          echo &quot;when container is executed.&quot;
      %startscript
          echo &quot;Define actions for container to perform when started as an instance.&quot;
      %labels
          HELLO MOTO
          KEY VALUE
      %help
          This is a text file to be displayed with the run-help command.
  COMMANDS:
      Build a sif file from an Apptainer recipe file:
          $ apptainer build /tmp/debian0.sif /path/to/debian.def
      Build a sif image from the Library:
          $ apptainer build /tmp/debian1.sif library://debian:latest
      Build a base sandbox from DockerHub, make changes to it, then build sif
          $ apptainer build --sandbox /tmp/debian docker://debian:latest
          $ apptainer exec --writable /tmp/debian apt-get install python
          $ apptainer build /tmp/debian2.sif /tmp/debian
</pre>

 <h2>SEE ALSO</h2>
<p><b>apptainer(1)</b></p>

 <h2>HISTORY</h2>
<p>28-Aug-2026 Auto generated by spf13/cobra</p>
