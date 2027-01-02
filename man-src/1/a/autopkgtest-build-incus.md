---
title: "autopkgtest-build-incus(1)"
name: "autopkgtest-build-incus"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-build-incus/"
description: "autopkgtest-build-lxd, autopkgtest-build-incus – Create or update autopkgtest container for autopkgtest-virt-lxd or autopkgtest-virt-incus"
---

<p>autopkgtest-build-lxd, autopkgtest-build-incus – Create or update autopkgtest container for autopkgtest-virt-lxd or autopkgtest-virt-incus</p>
 <h2>SYNOPSIS</h2>
<p>autopkgtest-build-lxd image</p><p>autopkgtest-build-incus image</p><h2>DESCRIPTION</h2>
<p><b>autopkgtest-build-lxd</b> creates or updates a LXD or Incus image which is optimized for autopkgtest's LXD/Incus runner <b>autopkgtest-virt-lxd</b>(1) or <b>autopkgtest-virt-incus</b>(1).</p>
<p>When run as <b>autopkgtest-build-lxd</b> or with the <b>--lxd</b> option, LXD is used. When run as <b>autopkgtest-build-incus</b> or with the <b>--incus</b> option, Incus is used.</p>
<p>The images produced by this tool are intended to be suitable for use with either LXD or Incus.</p>
<p>It builds a temporary container from an existing given image, runs autopkgtest's standard <b>setup-commands/setup-testbed</b> script, and publishes it as a new image with the alias <b>autopkgtest/</b><i>distro</i>/<i>release</i>/<i>architecture</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Display help message and exit.  </dd> 
<dt><b>--vm</b></dt> 
<dd>Prepare a VM image instead of a container image, to be used with <b>autopkgtest-virt-lxd --vm</b> or <b>autopkgtest-virt-incus --vm</b>.  </dd> 
<dt><b>--lxd</b></dt> 
<dd>Use LXD. This is the default when invoked as <b>autopkgtest-build-lxd</b>.  </dd> 
<dt><b>--incus</b></dt> 
<dd>Use Incus. This is the default when invoked as <b>autopkgtest-build-incus</b>.  </dd> 
<dt><b>-r REMOTE | --remote REMOTE</b></dt> 
<dd>Run container or VM on given remote host instead of locally; see <b>lxc remote list</b> or <b>incus remote list</b>.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the <b>$AUTOPKGTEST_KEEP_APT_SOURCES</b> environment variable is set to a non-empty value, <b>autopkgtest-build-lxd</b> will keep whatever <b>/etc/apt/sources.list</b> was present in the existing image.</p>
<p>Otherwise, if the <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES_FILE=/home/me/mydistro/sources.list</b>, then <b>autopkgtest-build-lxd</b> will read that file (on the host system) and use it to populate <b>/etc/apt/sources.list</b> in the container; or if the <b>$AUTOPKGTEST_APT_SOURCES</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES=$(cat /home/me/mydistro/sources.list)</b>, <b>autopkgtest-build-lxd</b> will write it directly into <b>/etc/apt/sources.list</b> in the container.</p>
<p>When <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> or <b>$AUTOPKGTEST_APT_SOURCES</b> contain sources in the deb822 format, then sources are written to <b>/etc/apt/sources.list.d/&lt;distro&gt;.sources</b> in the container, rather than <b>/etc/apt/sources.list.</b></p>
<p>You can specify an apt proxy to use in the container in the <b>$AUTOPKGTEST_APT_PROXY</b> environment variable. If you have an apt proxy configured on the host, the container will automatically use this, otherwise there is no default.</p>
<p>For dist-upgrading <i>image</i> to a newer release you can specify the destination release in the <b>$RELEASE</b> environment variable. This is useful when a new distribution series has just been opened and there are no standard images for that available yet.</p>
 <h2>EXAMPLE</h2>
<p>Build a local autopkgtest container image for Debian forky amd64, using Incus, and based on the stock Debian image from the public <b>images.linuxcontainers.org</b> remote:</p>
<p>$ autopkgtest-build-incus images:debian/forky/amd64</p>
<p>or using LXD, and based on the stock Debian image from the public <b>images.lxd.canonical.com</b> remote:</p>
<p>$ autopkgtest-build-lxd images:debian/forky/amd64</p>
<p>Build a local Incus autopkgtest virtual machine image for Debian sid amd64, by upgrading from a stock forky virtual machine image:</p>
<p>$ RELEASE=sid autopkgtest-build-incus --vm images:debian/forky/amd64</p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest-virt-lxd</b>(1), <b>autopkgtest</b>(1), <b>lxc</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-build-lxd</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2015 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
