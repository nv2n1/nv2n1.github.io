---
title: "autopkgtest-buildvm-ubuntu-cloud(1)"
name: "autopkgtest-buildvm-ubuntu-cloud"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-buildvm-ubuntu-cloud/"
description: "autopkgtest-buildvm-ubuntu-cloud – Create Ubuntu cloud image based VM for autopkgtest-virt-qemu"
---

<p>autopkgtest-buildvm-ubuntu-cloud – Create Ubuntu cloud image based VM for autopkgtest-virt-qemu</p>
 <h2>SYNOPSIS</h2>
<pre><code>autopkgtest-buildvm-ubuntu-cloud [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-buildvm-ubuntu-cloud</b> downloads an Ubuntu cloud image and configures it for autopkgtest's QEMU runner (<b>autopkgtest-virt-qemu</b>):</p>

<ul> <li>Resize the image adding 20 GB to its default size (you can change this with an option), which ought to be sufficient for most tests.  </li> <li>Create an user &quot;ubuntu&quot; with password &quot;ubuntu&quot;.  </li> <li>Add apt sources for &quot;restricted&quot; and &quot;multiverse&quot; components.  </li> <li>Create an init.d script to start a root shell on ttyS1 at boot, so that <b>autopkgtest-virt-qemu</b> can be used without additional arguments or logging in through ttyS0. <p>You can select release, architecture, apt proxy, etc. with options. The defaults are aimed at testing the development series of the architecture of your host system.</p>  </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> arch</i><b> | --arch=</b><i>arch</i></dt> 
<dd>Ubuntu architecture name, e. g. &quot;i386&quot; or &quot;amd64&quot;. Default is the host system architecture.  </dd> 
<dt><b>-r</b><i> codename</i><b> | --release=</b><i>codename</i></dt> 
<dd>Ubuntu release code name, e. g. &quot;trusty&quot;. Default is the current development series (this needs <b>python-distro-info</b> installed).  </dd> 
<dt><b>-m</b><i> URL</i><b> | --mirror=</b><i>URL</i></dt> 
<dd>Mirror for apt (default: <b>http://archive.ubuntu.com/ubuntu).</b>  </dd> 
<dt><b>-p</b><i> URL</i><b> | --proxy=</b><i>URL</i></dt> 
<dd>Proxy for apt. If you have an apt proxy configured on the local host, the VM will automatically use this; otherwise there is no default.   </dd> 
<dt><b>--cloud-image-url=</b><i>URL</i></dt> 
<dd>URL from where to download the cloud images (default: http://cloud-images.ubuntu.com).  </dd> 
<dt><b>-s</b><i> DISK_SIZE</i><b> | --disk-size=</b><i>DISK_SIZE</i></dt> 
<dd>Grow downloaded image by this size (default: 20G).  </dd> 
<dt><b>-o</b><i> DIR</i><b> | --output-dir=</b><i>DIR</i></dt> 
<dd>Output directory for generated image (default: current directory).  </dd> 
<dt><b>--force-use-cached</b></dt> 
<dd>Use cached image without verifying it against the currently published digests.  </dd> 
<dt><b>-q</b><i> command</i><b> | --qemu-command=</b><i>command</i></dt> 
<dd>QEMU command to run. This defaults to the <b>qemu-system-*</b> that matches your system architecture.  </dd> 
<dt><b>-v</b> | <b>--verbose</b></dt> 
<dd>Show VM guest and cloud-init output.  </dd> 
<dt><b>--no-apt-upgrade</b></dt> 
<dd>Do not run apt-get dist-upgrade during initialization.  </dd> 
<dt><b>--post-command=</b><i>COMMAND</i></dt> 
<dd>Run shell command in the VM after the setup.  </dd> 
<dt><b>--metadata=</b><i>METADATA_FILE</i></dt> 
<dd>Use a custom cloud-init metadata file to initialize the cloud image VM.  </dd> 
<dt><b>--userdata=</b><i>USERDATA_FILE</i></dt> 
<dd>Use a custom cloud-init userdata file to initialize the cloud image VM.  </dd> 
<dt><b>--timeout=</b><i>SECONDS</i></dt> 
<dd>Timeout for cloud-init. Default is 3600 s.  </dd> 
<dt><b>--ram-size=</b><i>MiB</i></dt> 
<dd>VM RAM size in MiB. Default is 512 MiB.  </dd> 
<dt><b>--cpus=</b><i>CPUS</i></dt> 
<dd>VM number of CPUs. Default is 1.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>If you use lots of options, you can put parts of, or the whole command line into a text file, with one line per option. E. g. you can create a file <i>trusty-i386.cfg</i> with contents like</p>
 <pre>-rtrusty
-ai386
--proxy=http://mysquid.mynetwork
-v
</pre> <p>and then run</p>
 <pre>autopkgtest-buildvm-ubuntu-cloud @trusty-i386.cfg
</pre> <p>The contents of the configuration file will be expanded in-place as if you would have given its contents on the command line. Please ensure that you <b>don't place spaces</b> between short options and their values, they would become a part of the argument value.</p>
 <h2>ENVIRONMENT</h2>
<p>If the <b>$AUTOPKGTEST_KEEP_APT_SOURCES</b> environment variable is set to a non-empty value, <b>autopkgtest-buildvm-ubuntu-cloud</b> will keep whatever <b>/etc/apt/sources.list</b> was set in the downloaded image.</p>
<p>Otherwise, if the <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES_FILE=/home/me/ubuntu/sources.list</b>, then <b>autopkgtest-buildvm-ubuntu-cloud</b> will read that file (on the host system) and use it to populate <b>/etc/apt/sources.list</b> in the virtual machine; or if the <b>$AUTOPKGTEST_APT_SOURCES</b> environment variable is set to a non-empty value, for example <b>AUTOPKGTEST_APT_SOURCES=$(cat /home/me/ubuntu/sources.list)</b>, <b>autopkgtest-buildvm-ubuntu-cloud</b> will write it directly into <b>/etc/apt/sources.list</b> in the virtual machine.</p>
<p>When <b>$AUTOPKGTEST_APT_SOURCES_FILE</b> or <b>$AUTOPKGTEST_APT_SOURCES</b> contain sources in the deb822 format, then sources are written to <b>/etc/apt/sources.list.d/ubuntu.sources</b> in the virtual machine, rather than <b>/etc/apt/sources.list.</b></p>
 <h2>SEE ALSO</h2>
<p><b>autopkgtest-virt-qemu</b>(1), <b>autopkgtest</b>(1), <b>http://cloud-images.ubuntu.com</b>, <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p><b>autopkgtest-buildvm-ubuntu-cloud</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;</p>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2014 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
