---
title: "x2gothinclient_preptftpboot(8)"
name: "x2gothinclient_preptftpboot"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gothinclient_preptftpboot/"
description: "x2gothinclient_preptftpboot – Prepare PXE/Syslinux Boot Environment (delivered via tftpd) on X2Go PXE Server."
---

<p>x2gothinclient_preptftpboot – Prepare PXE/Syslinux Boot Environment (delivered via tftpd) on X2Go PXE Server.</p> <h2>SYNOPSIS</h2>
<pre><code>x2gothinclient_preptftpboot</code></pre><h2>DESCRIPTION</h2>
<p>This helper script prepares X2Go's PXE/Syslinux boot environment. As X2Go PXE server you can either use your X2Go server itself or a dedicated machine or VM that merely serves as PXE boot server.</p>
<p>Please run the <b>x2gothinclient_create</b> helper script first before you run this script.</p>
<p>This script can only be called if the PXE boot dir (default: /srv/tftp) does not already contain any other PXE/Syslinux boot environment.</p> <h2>MANUAL STEPS AFTER SCRIPT HAS RUN</h2>
<p>At the end of <b>x2gothinclient_preptftpboot</b> 2-3 manual steps are still needed (as displayed by the script itself when run)... The $TC_* variables mentioned in the text below have to be obtained from <i>/etc/x2go/x2gothinclient_settings</i>.</p>
<p> <br/> 1. Make sure your DHCP server's configuration points to:</p>
<p> <br/> next-server &lt;IP-or-hostname-of-this-server&gt;; <br/> filename '/pxelinux.0';</p>
<p> <br/> 2. Export the X2Go Thin Client chroot environment via NFSv3:</p>
<p> <br/> * Add this line to /etc/exports... (in one line):</p>
<p> <br/> $TC_CHROOT \         &lt;network&gt;/&lt;netmask&gt;(ro,async,no_root_squash,no_subtree_check)</p>
<p> <br/> * ... and then restart your NFS server with:</p>
<p> <br/> /etc/init.d/nfs-kernel-server restart</p>
<p> <br/> 3. Customize PXE/Syslinux files in $TC_TFTP_BOOT/ (optional):</p>
<p> <br/> * customize PXE boot menu, take a look at</p>
<p> <br/> $TC_TFTP_BOOT/default.cfg</p>
<p> <br/> and proceed from there on... <br/> * use your own boot loader background image: 640x480px, <br/> 16bit colour depth, file: $TC_TFTP_BOOT/x2go-tce.png</p> <h2>OPTIONS</h2>
<p><b>x2gothinclient_pretftpboot</b> has no known options.</p> <h2>FILES</h2>
<p>/etc/x2go/x2gothinclient_settings <br/> Configuration file for x2gothinclient_* scripts.</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
