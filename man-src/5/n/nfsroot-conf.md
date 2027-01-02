---
title: "nfsroot.conf(5)"
name: "nfsroot-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nfsroot-conf/"
description: "nfsroot.conf – nfsroot configuration for FAI"
---

<p>nfsroot.conf – nfsroot configuration for FAI</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/fai/nfsroot.conf</code></pre><h2>DESCRIPTION</h2>
<p>The nfsroot is a file system on the install server. It is used during installation by the install clients.</p>
<p><b>nfsroot.conf</b> defines the essential options for the install server, which are mostly used inside the nfsroot. Use <a href="/docs/linux/man/1-bash/">bash</a>(1) syntax for defining variables.</p>
 <h2>VARIABLES</h2>
<dl> 
<dt><b>FAI_DEBOOTSTRAP</b></dt> 
<dd>Two or three parameters for <a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8), space separated. Debootstrap is called as the first part of fai-make-nfsroot unless -B is used. This variable defines SUITE and MIRROR for debootstrap. The third parameter is the name of the bootstrap script variant to use. Example: <p>FAI_DEBOOTSTRAP=&quot;bullseye http://deb.debian.org/debian&quot;</p>  </dd> 
<dt><b>NFSROOT_ETC_HOSTS</b></dt> 
<dd>This multiline variable is added to /etc/hosts inside the nfsroot. You can use this when DNS is not available on the clients. Example: <p>NFSROOT_ETC_HOSTS=&quot;192.168.33.250 faiserver&quot;</p>  </dd> 
<dt><b>FAI_ROOTPW</b></dt> 
<dd>The encrypted root password on all install clients during the installation process. Used when log in via ssh. This is not the password for the new installed system. Example: <p>FAI_ROOTPW='$1$kBnWcO.E$djxB128U7dMkrltJHPf6d1' # pw is fai</p> <p>Use mkpasswd, htpasswd or md5pass for generating the password hash.</p> <p>echo &quot;yoursecrectpassword&quot; | mkpasswd -m md5 -s</p>  </dd> 
<dt><b>NFSROOT</b></dt> 
<dd>Directory on the install server where the nfsroot is created.  </dd> 
<dt><b>TFTPROOT</b></dt> 
<dd>Directory on the install server for the tftp data, used by PXE network boot.  </dd> 
<dt><b>FAI_CONFIGDIR</b></dt> 
<dd>Location of the configuration space on the install server. Used by fai-cd(8), fai-mirror(1) and fai-setup(8).  </dd> 
<dt><b>SERVERINTERFACE</b></dt> 
<dd>Used to specify the interface when detecting the subnet for the exportfs line. Only needed when the install server has multiple interfaces.  </dd> 
<dt><b>SSH_IDENTITY</b></dt> 
<dd>Location of a ssh public key file. This user can log into the install clients in as root without a password. Only useful with FAI_FLAGS=&quot;sshd&quot;. Example: <p>SSH_IDENTITY=/home/admin/.ssh/id_rsa.pub</p>  </dd> 
<dt><b>NFSROOT_HOOKS</b></dt> 
<dd>Directory of hooks to be sourced at the end of fai-make-nfsroot, i.e. they have to be shell scripts.  </dd> 
<dt><b>NFSROOT_SERVER</b></dt> 
<dd>IP address of the NFS server for the rootfs if not on the DHCP server. This is only used by fai-chboot to work around dracut's DHCP handling which prefers the DHCP server's IP address above all other DHCP options.  </dd> 
<dt><b>FAI_DEBOOTSTRAP_OPTS</b></dt> 
<dd>Options that will be passed to <a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8). Used for excluding packages and for specifying a different architecture.  </dd>
</dl> <h2>NOTES</h2>
<p>Normally, the nfsroot is mounted by the install kernel via NFS. It's also used on the FAI CD. FAI clients can also receive the nfsroot via http. There you have to create a compressed squashfs image of the nfsroot with fai-cd(8).</p>
 <h2>SEE ALSO</h2>
<p><b>fai-make-nfsroot</b>(8), <b>fai-setup</b>(8), <b>fai</b>(8) <b>fai-mirror(1)</b> <b>fai-chboot(8)</b></p>
<p>This file is part of FAI (Fully Automatic Installation). The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Thomas Lange &lt;lange@cs.uni-koeln.de&gt;.</p>
