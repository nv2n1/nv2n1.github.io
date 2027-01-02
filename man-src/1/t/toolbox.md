---
title: "toolbox(1)"
name: "toolbox"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox/"
description: "toolbox – Tool for containerized command line environments on Linux"
---

<p>toolbox – Tool for containerized command line environments on Linux</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox [--assumeyes | -y]
[--help | -h]
[--log-level LEVEL]
[--log-podman]
[--verbose | -v]
COMMAND [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p>Toolbox is a tool for Linux operating systems, which allows the use of containerized command line environments. It is built on top of Podman and other standard container technologies from OCI.</p>

<p>This is particularly useful on OSTree based operating systems like Fedora CoreOS and Silverblue. The intention of these systems is to discourage installation of software on the host, and instead install software as (or in) containers — they mostly don't even have package managers like DNF or YUM. This makes it difficult to set up a development environment or install tools for debugging in the usual way.</p>

<p>Toolbox solves this problem by providing a fully mutable container within which one can install their favourite development and debugging tools, editors and SDKs. For example, it's possible to do <b>yum install ansible</b> without affecting the base operating system.</p>

<p>However, this tool doesn't <i>require</i> using an OSTree based system. It works equally well on Fedora Workstation and Server, and that's a useful way to incrementally adopt containerization.</p>

<p>The toolbox environment is based on an OCI image. On Fedora this is the <b>fedora-toolbox</b> image. This image is used to create a toolbox container that seamlessly integrates with the rest of the operating system by providing access to the user's home directory, the Wayland and X11 sockets, networking (including Avahi), removable devices (like USB sticks), systemd journal, SSH agent, D-Bus, ulimits, /dev and the udev database, etc..</p>
 <h2>Supported operating system distributions</h2>
<p>By default, Toolbox tries to use an image matching the host operating system distribution for creating containers. If the host is not supported, then it falls back to a Fedora image. Supported host operating systems are:</p>
<ul> <li>Fedora</li> <li>Red Hat Enterprise Linux &gt;= 8.5  </li>
</ul>
<p>However, it's possible to create containers for a different distribution through the use of the <b>--distro</b> and <b>--release</b> options that are accepted by the relevant commands, or their counterparts in the configuration file. The <b>--distro</b> flag specifies the name of the distribution, and <b>--release</b> specifies its version. Supported combinations are:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Distro</b></td> <td><b>Release</b></td> </tr> <tr> <td>fedora</td> <td>&lt;release&gt; or f&lt;release&gt; eg., 36 or f36</td> </tr> <tr> <td>rhel</td> <td>&lt;major&gt;.&lt;minor&gt; eg., 8.5</td> </tr>
</table>
 <h2>GLOBAL OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--assumeyes, -y</b></p>

<p>Automatically answer yes for all questions.</p>

<p><b>--help, -h</b></p>

<p>Print a synopsis of this manual and exit.</p>

<p><b>--log-level</b>=<i>level</i></p>

<p>Log messages above specified level: debug, info, warn, error, fatal or panic (default: error)</p>

<p><b>--log-podman</b></p>

<p>Show log messages of invocations of Podman based on the logging level specified by option <b>log-level</b>.</p>

<p><b>--verbose, -v</b></p>

<p>Same as <b>--log-level=debug</b>. Use <b>-vv</b> to include <b>--log-podman</b>.</p>
 <h2>COMMANDS</h2>
<p>Commands for working with toolbox containers and images:</p>

<p><b>toolbox-create(1)</b></p>

<p>Create a new toolbox container.</p>

<p><b>toolbox-enter(1)</b></p>

<p>Enter a toolbox container for interactive use.</p>

<p><b>toolbox-help(1)</b></p>

<p>Display help information about Toolbox.</p>

<p><b>toolbox-init-container(1)</b></p>

<p>Initialize a running container.</p>

<p><b>toolbox-list(1)</b></p>

<p>List existing toolbox containers and images.</p>

<p><b>toolbox-rm(1)</b></p>

<p>Remove one or more toolbox containers.</p>

<p><b>toolbox-rmi(1)</b></p>

<p>Remove one or more toolbox images.</p>

<p><b>toolbox-run(1)</b></p>

<p>Run a command in an existing toolbox container.</p>
 <h2>FILES</h2>
<p><b>toolbox.conf(5)</b></p>

<p>Toolbox configuration file.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, https://github.com/containers/toolbox</p>
