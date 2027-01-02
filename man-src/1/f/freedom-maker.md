---
title: "freedom-maker(1)"
name: "freedom-maker"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freedom-maker/"
description: "freedom-maker – image builder for FreedomBox"
---

<p>freedom-maker – image builder for FreedomBox</p> <h2>SYNOPSIS</h2>
<pre><code>freedom-maker [--build-stamp] [--image-size] [--build-mirror] [--mirror] [--distribution] [--add-release-component] [--package] [--custom-package] [--enable-backports] [--disable-backports] [--build-dir] [--log-level] [--hostname] [--sign] [--force] [--build-in-ram] [--skip-compression] [--with-build-dep] [targets] [-h, --help]</code></pre><h2>DESCRIPTION</h2>
<p>FreedomBox is a community project to develop, design and promote personal servers running free software for private, personal communications. It is a networking appliance designed to allow interfacing with the rest of the Internet under conditions of protected privacy and data security. It hosts applications such as blog, wiki, website, social network, email, web proxy and a Tor relay on a device that can replace a wireless router so that data stays with the users.</p>
<p>freedom-maker is a tool to build FreedomBox images for various single board computers, virtual machines and general purpose computers.</p> <h2>OPTIONS</h2>
<p><b>--build-stamp</b></p>
<p>Build stamp to use on image file names</p>
<p><b>--image-size</b></p>
<p>Size of the image to build</p>
<p><b>--build-mirror</b></p>
<p>Debian mirror to use for building</p>
<p><b>--mirror</b></p>
<p>Debian mirror to use in built image</p>
<p><b>--distribution</b></p>
<p>Debian release to use in built image</p>
<p><b>--add-release-component</b></p>
<p>Add an extra Debian release component (other than main)</p>
<p><b>--package</b></p>
<p>Install additional packages in the image</p>
<p><b>--custom-package</b></p>
<p>Install package from DEB file into the image</p>
<p><b>--enable-backports</b></p>
<p>Deprecated: Backports are now enabled for stable images by default</p>
<p><b>--disable-backports</b></p>
<p>Disable backports in the image</p>
<p><b>--build-dir</b></p>
<p>Directory to build images and create log file</p>
<p><b>--log-level'</b></p>
<p>The logging level - choose one of ('critical', 'error', 'warn', 'info', 'debug'). Default log level is 'debug'.</p>
<p><b>--hostname</b></p>
<p>Hostname to set inside the built images</p>
<p><b>--sign</b></p>
<p>Sign the images with default GPG key after building</p>
<p><b>--force</b></p>
<p>Force rebuild of images even when required image exists</p>
<p><b>--build-in-ram</b></p>
<p>Build the image in RAM so that it is faster, requires free RAM about the size of disk image</p>
<p><b>--with-build-dep</b></p>
<p>Include build dependencies in the image</p>
<p><b>targets</b></p>
<p>Image targets to build. Choose one or more of a20-olinuxino-lime, a20-olinuxino-lime2, a20-olinuxino-micro, amd64, arm64, armhf, banana-pro, beaglebone, cubieboard2, cubietruck, lamobo-r1, orange-pi-zero, pcduino3, pine64-lts, pine64-plus, qemu-amd64, raspberry2, raspberry3, raspberry3-b-plus, raspberry64, vagrant virtualbox-amd64</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Build BeagleBone image</b></p>
 <pre>$ freedom-maker beaglebone</pre> <p>Build a FreedomBox image for the BeagleBone Single Board Computer.</p>
<p><b>Example 2. Build all images</b></p>
 <pre>$ freedommaker a20-olinuxino-lime a20-olinuxino-lime2
      a20-olinuxino-micro amd64 arm64 armhf banana-pro beaglebone cubieboard2
      cubietruck lamobo-r1 orange-pi-zero pcduino3 pine64-lts pine64-plus
      qemu-amd64 raspberry2 raspberry3 raspberry3-b-plus raspberry64 vagrant
      virtualbox-amd64</pre> <p>Build all the available FreedomBox images using freedom-maker.</p> <h2>BUGS</h2>
<p>See the <b>freedom-maker issue tracker</b>[1] for a full list of known issues and TODO items.</p> <h2>AUTHOR</h2>
<p>FreedomBox Developers</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>freedom-maker issue tracker</dd>
</dl>
<p>https://salsa.debian.org/freedombox-team/freedom-maker/-/issues</p>
