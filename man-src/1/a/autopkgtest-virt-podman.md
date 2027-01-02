---
title: "autopkgtest-virt-podman(1)"
name: "autopkgtest-virt-podman"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-podman/"
description: "autopkgtest-virt-docker, autopkgtest-virt-podman – autopkgtest virtualisation server using Docker/Podman"
---

<p>autopkgtest-virt-docker, autopkgtest-virt-podman – autopkgtest virtualisation server using Docker/Podman</p>
 <h2>SYNOPSIS</h2>
<p>autopkgtest-virt-docker [options] docker-image [-- extra docker-run args...]</p><p>autopkgtest-virt-podman [options] podman-image [-- extra podman-run args...]</p><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-docker</b> provides an autopkgtest virtualization server using Docker or Podman. It adapts the functionality provided by the <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) or <b><a href="/docs/linux/man/1-podman/">podman</a></b>(1) command line for use by autopkgtest.</p>
<p>Normally, <b>autopkgtest-virt-docker</b> will be invoked by <b>autopkgtest</b>.</p>
 <h2>HOST REQUIREMENTS</h2>
<p>When run as <b>autopkgtest-virt-podman</b> or with the <b>--podman</b> option (recommended), this autopkgtest virtualization server requires <b><a href="/docs/linux/man/1-podman/">podman</a></b>(1), from the podman package. Unprivileged access to user namespaces must be enabled (this is true by default in Debian 11 or later), and the current user must have at least 65536 subordinate user IDs allocated in <b>/etc/subuid</b> and 65536 subordinate group IDs in <b>/etc/subgid</b>. See <b>/usr/share/doc/podman/README.Debian</b> for more details.</p>
<p>When run as <b>autopkgtest-virt-docker</b> or with the <b>--docker</b> option, this autopkgtest virtualization server requires <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1), from the docker.io package. The current user must have access to the Docker daemon socket <b>/run/docker.sock</b>, unless the <b>--sudo</b> option is used. Note that either of these makes the user root-equivalent on the host system. Using Podman instead of Docker is recommended.</p>
 <h2>IMAGE REQUIREMENTS</h2>
<p>The image must contain <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) with a suitable configuration.</p>
<p>The image should either provide the <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8) program (part of the <b>passwd</b> package, which is <b>Priority: required</b>), or have an unprivileged user pre-created in the uid range 1000 to 59999.</p>
<p>When using Podman, if the image contains an init system, it should be labelled with, for example, <b>LABEL org.debian.autopkgtest.init=systemd</b>. This allows <b>autopkgtest-virt-podman</b> to detect the init system automatically, making it unnecessary to specify the <b>--init</b> option. A suitable label is added by commands like <b>autopkgtest-build-podman --init=systemd</b>, but can also be done for images that were created differently. The known values that are used by <b>autopkgtest-build-podman</b>(1) are <b>none</b>, <b>systemd</b>, <b>sysv-rc</b> and <b>openrc</b>, but any non-empty value except for <b>none</b> is assumed to indicate that <b>/sbin/init</b> will be present and functional.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--docker</b></dt> 
<dd>Use Docker containers and the Docker container manager. This is the default when invoked as <b>autopkgtest-virt-docker</b>.  </dd> 
<dt><b>--podman</b></dt> 
<dd>Use Podman containers and the Podman container manager. This is the default when invoked as <b>autopkgtest-virt-podman</b>.  </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging output.  </dd> 
<dt><b>--init</b></dt> 
<dd>Launches the container by running <b>/sbin/init</b> as the initial command. When using Podman, the default is to use the init system if the image has been labelled as containing one: see the &quot;Image Requirements&quot; section above. This option is unlikely to work when using Docker.</dd>
<dd>When using <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) as init, note that some of the execution environment options described in <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5) require the container to have <b>CAP_SYS_ADMIN</b>, which has unclear security implications: it certainly reduces hardening between the host and the container, and might be sufficient to allow code that runs as root in the container to compromise processes outside the container that are running under the same uid as <b>autopkgtest-virt-podman</b>, for example by unmounting filesystems that are used to &quot;mask&quot; security-sensitive parts of <b>/proc</b> and <b>/sys</b>. If this is consistent with your security model, it can be allowed by passing the <b>--cap-add=CAP_SYS_ADMIN</b> option to <b><a href="/docs/linux/man/1-podman-run/">podman-run</a></b>(1):</dd> 
 
<dd><pre>autopkgtest ... -- podman --init $IMAGE -- --cap-add=CAP_SYS_ADMIN
    </pre>  </dd></dl>
<dl> 
<dt><b>--no-init</b></dt> 
<dd>Launches the container by running <b>sleep infinity</b> as the initial command. This is the default for Docker, and for Podman images that have <b>LABEL org.debian.autopkgtest.init=none</b> or no <b>org.debian.autopkgtest.init</b> label at all. The image will not be able to provide the <b>isolation-container</b> autopkgtest capability when this option is used.  </dd> 
<dt><b>-p</b> | <b>--pull</b></dt> 
<dd>Pulls the specified image before setting up the container. By default the image is expected to already be present.  </dd> 
<dt><b>-s</b> | <b>--sudo</b></dt> 
<dd>Run Docker or Podman commands through sudo. For Podman, this is rarely useful, because Podman usually runs unprivileged. For Docker, use this option if you run autopkgtest as a normal user who does not have access to the docker daemon (i.e. is not a member of the <b>docker</b> group).  </dd>
</dl>
<p>You can pass additional options to Docker or Podman: anything after a <b>--</b> gets passed verbatim to <b><a href="/docs/linux/man/1-docker-run/">docker-run</a></b>(1) or <b><a href="/docs/linux/man/1-podman-run/">podman-run</a></b>(1).</p>
 <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-docker</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>EXAMPLES</h2>
<p>You can create an image suitable for autopkgtest from the semi-official Debian base images, like <b>debian:unstable</b>, or from the official Ubuntu base images, like <b>ubuntu:bionic</b>:</p>
 <pre>autopkgtest-build-podman --image debian:sid
autopkgtest hello_2.8-4.dsc -- podman localhost/autopkgtest/debian:sid
</pre> <p>If you would prefer not to trust images downloaded from docker.io, an equivalent image can be built from a minbase tarball generated by <b>mmdebstrap</b>(1):</p>
 <pre>mmdebstrap --variant=minbase sid - | autopkgtest-build-podman --release=sid --tarball=-
autopkgtest hello_2.8-4.dsc -- podman localhost/autopkgtest/debian:sid
</pre> <p>Alternatively, you can test a container that runs a base image directly. However, most images need <b>apt-get update</b> before <b>apt</b> will work, so calling <b>autopkgtest</b> with <b>--setup-commands=&quot;apt-get update&quot;</b> will be needed:</p>
 <pre>autopkgtest hello_2.8-4.dsc --setup-commands=&quot;apt-get update&quot; -- podman debian:sid
</pre>  <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>autopkgtest-build-docker</b>(1), <b><a href="/docs/linux/man/1-docker-run/">docker-run</a></b>(1), <b><a href="/docs/linux/man/1-podman-run/">podman-run</a></b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-virt-docker</b> was written by Mathieu Parent &lt;math.parent@gmail.com&gt;.</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2015 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
