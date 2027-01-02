---
title: "sbuild-setup(7)"
name: "sbuild-setup"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sbuild-setup/"
description: "sbuild-setup – sbuild setup procedure"
---

<p>sbuild-setup – sbuild setup procedure</p> <h2>DESCRIPTION</h2>
<p><b>sbuild</b> uses chroots to build packages within, to provide a minimal and consistent build environment. This man page describes the procedure to create a chroot by hand using debootstrap. These are only guidelines; depending upon the setup required, several of the steps may be omitted entirely.</p> <h2>QUICK START</h2>
<p>Simply running <b>sbuild-createchroot</b> will perform all the setup steps described in detail below. See the section “<i>sbuild-createchroot</i>” below, as well as <b>sbuild-createchroot</b>(8).</p> <h2>CHROOT SETUP</h2>
<p>This guide sets up a lenny chroot on a powerpc machine. Adjust the names for other suites and architectures.</p> <h3>1. Run debootstrap to create the chroot</h3>
<p># <b>mkdir -p /srv/chroot/lenny</b><b></b> <br/>
</p>
<p>The author has each chroot as a separate LVM logical volume (LV). Create and mount an LV here if required:</p>
<p># <b>lvcreate -L 4G -n lenny_chroot -Z y volume-group</b><b></b> <br/>
</p>
<p>Add to /etc/fstab and mount (see next section for full fstab example). Finally, run debootstrap to create the chroot:</p>
<p># <b>debootstrap --variant=buildd lenny /srv/chroot/lenny http://deb.debian.org/debian/</b><b></b> <br/>
</p> <h3>2. Set up additional mounts</h3>
<p>An example <i>/etc/fstab</i>:</p>

<table> <tr> <td colspan="6">/dev/volume-group/lenny_chroot \</td> </tr> <tr> <td></td> <td>/srv/chroot/lenny</td> <td>ext3</td> <td>defaults</td> <td>0</td> <td>2</td> </tr> <tr> <td>/dev/pts</td> <td>/srv/chroot/lenny/dev/pts</td> <td>none</td> <td>rw,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td>tmpfs</td> <td>/srv/chroot/lenny/dev/shm</td> <td>tmpfs</td> <td>defaults</td> <td>0</td> <td>0</td> </tr> <tr> <td>proc</td> <td>/srv/chroot/lenny/proc</td> <td>proc</td> <td>defaults</td> <td>0</td> <td>0</td> </tr> <tr> <td colspan="6">/dev/volume-group/home \</td> </tr> <tr> <td></td> <td>/srv/chroot/lenny/home</td> <td>ext3</td> <td>quota</td> <td>0</td> <td>0</td> </tr> <tr> <td>/tmp</td> <td>/srv/chroot/lenny/tmp</td> <td>none</td> <td>rw,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td>/etc/passwd</td> <td>/srv/chroot/lenny/etc/passwd</td> <td>none</td> <td>ro,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td>/etc/shadow</td> <td>/srv/chroot/lenny/etc/shadow</td> <td>none</td> <td>ro,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td>/etc/group</td> <td>/srv/chroot/lenny/etc/group</td> <td>none</td> <td>ro,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td>/etc/gshadow</td> <td>/srv/chroot/lenny/etc/gshadow</td> <td>none</td> <td>ro,bind</td> <td>0</td> <td>0</td> </tr> <tr> <td colspan="6">/etc/resolv.conf \</td> </tr> <tr> <td></td> <td colspan="5">/srv/chroot/lenny/etc/resolv.conf \</td> </tr> <tr> <td></td> <td></td> <td>none</td> <td>ro,bind</td> <td>0</td> <td>0</td> </tr>
</table>
<p>If the bind mountpoints don't exist in the chroot, touch them:</p>
<p># <b>touch /srv/chroot/lenny/etc/resolv.conf</b><b></b></p>
<p>Next, mount them all.</p>
<p>Depending on your kernel version and security considerations, you may wish to do this part slightly differently. With a Linux kernel, at least version 2.6 is required for bind mounts, and devpts (CONFIG_UNIX98_PTYS) for <i>/dev/pts</i>. Other guides recommend copying the files, but this method keeps them up-to-date at no cost.</p>
<p>If using sbuild with schroot, <i>passwd</i>, <i>shadow</i>, <i>group</i>, <i>gshadow</i> and <i>resolv.conf</i> can be updated automatically at the start of each build, so no action is required here. schroot can also automatically mount all of the extra filesystems, so all the other mounts may be omitted.</p>
<p>To disable networking, don't bind mount <i>/etc/resolv.conf</i>. This will prevent APT from working inside the chroot, but prevents package building from having working network access (no nameservers).</p> <h3>3. Edit <b><i>sources.list</i></b></h3>
<p>Create or edit <i>/srv/chroot/lenny/etc/apt/sources.list</i>, and add all the APT sources required to obtain binary and source packages for your chosen distribution:</p>
<p>deb http://security.debian.org/ lenny/updates main <br/> deb-src http://security.debian.org/ lenny/updates main <br/> <br/> deb http://deb.debian.org/debian/ lenny main <br/> deb-src http://deb.debian.org/debian/ lenny main <br/>
</p> <h3>4. Configure dchroot or schroot</h3>
<p>This is entirely optional, but will make the chroot environment easier to access and administer.</p>
<p>For dchroot, add the following line to <i>/etc/dchroot.conf</i>:</p>
<p>lenny /srv/chroot/lenny <br/>
</p>
<p>For schroot, add a group to <i>/etc/schroot/schroot.conf</i> (or a new file <i>/etc/schroot/chroot.d/lenny</i>), for example:</p>
<p>[lenny] <br/> type=directory <br/> description=Debian lenny (stable) <br/> location=/srv/chroot/lenny <br/> priority=2 <br/> groups=root,sbuild <br/> root-groups=sbuild <br/> aliases=stable <br/> run-setup-scripts=true <br/> run-session-scripts=true <br/>
</p> <h3>5. Log into chroot</h3>
<p># <b>dchroot -c lenny</b><b></b> <br/>
</p>
<p>or</p>
<p>$ <b>schroot -c lenny -u root</b><b></b> <br/>
</p> <h3>6. Set up packages for sbuild</h3>
<p>While running as root inside the chroot:</p>
<p># <b>apt-get update</b><b></b> <br/> # <b>apt-get dist-upgrade</b><b></b> <br/> # <b>apt-get install debconf</b><b></b> <br/> # <b>dpkg-reconfigure -plow debconf</b><b></b> <br/>
</p>
<p>Answer the debconf questions as follows:</p>
<dl> 
<dt><b>interface</b></dt> 
<dd>choose <i>6/Noninteractive</i></dd> 
<dt><b>priority</b></dt> 
<dd>choose <i>1/Critical</i></dd>
</dl>
<p>You only need to run dpkg-reconfigure if you weren't asked the questions during the debconf install. Next, install the packages required for building packages:</p>
<p># <b>apt-get install fakeroot build-essential</b><b></b> <br/> # <b>apt-get install makedev</b><b></b> <br/> # <b>cd /dev/</b><b></b> <br/> # <b>/sbin/MAKEDEV generic</b><b></b> <br/> # <b>touch /etc/mtab</b><b></b> <br/>
</p>
<p>For some security, we don't bind mount /dev, so it can't access e.g. USB devices</p> <h3>7. sbuild setup</h3>
<p>While running as root inside the chroot:</p>
<p># <b>mkdir /build</b><b></b> <br/> # <b>chown root:sbuild /build</b><b></b> <br/> # <b>chmod 02775 /build</b><b></b> <br/> # <b>mkdir -p /var/lib/sbuild/srcdep-lock</b><b></b> <br/> # <b>chown -R root:sbuild /var/lib/sbuild</b><b></b> <br/> # <b>chmod -R 02775 /var/lib/sbuild</b><b></b> <br/>
</p>
<p>Note that when using sbuild with schroot, this setup is done at the start of each build, so is not required here.</p> <h3>8. Finished</h3>
<p>Congratulations! You should now have a fully configured and operational chroot.</p> <h2>SBUILD-CREATECHROOT</h2>
<p>This script will automatically perform a number of the steps described above, including:</p>
<dl> 
<dt>•</dt> 
<dd>Running debootstrap.</dd> 
<dt>•</dt> 
<dd>Setting up APT sources in <i>/etc/apt/sources.list</i>.</dd> 
<dt>•</dt> 
<dd>Setting up a minimal <i>/etc/passwd</i></dd> 
<dt>•</dt> 
<dd>Setting up /build and /var/lib/sbuild with appropriate ownership and permissions.</dd>
</dl>
<p>After it has done this, you do still need to do some manual setup, completing the steps it missed out above, for example.</p> <h2>USER SETUP</h2> <h3>1. Group membership</h3>
<p>As root, run:</p>
<p># <b>sbuild-adduser user</b><b></b> <br/>
</p>
<p>Alternatively, add the user to the <i>sbuild</i> group by hand:</p>
<p># <b>adduser user</b> sbuild<b></b></p> <h3>2. <b><i>~/.sbuildrc</i></b></h3>
<p>Configure the user's <i>~/.sbuildrc</i>:</p>
<p>$ <b>cp /usr/share/doc/sbuild/examples/example.sbuildrc ~user</b>/.sbuildrc<b></b> <br/>
</p>
<p>Edit to set the correct mail address to send log files to, and the correct maintainer name and/or uploader name.</p> <h3>3. Build directories</h3>
<p>Create directories to contain packages and log files. (.sbuildrc may have configured different locations; the default build directory is the current directory, and the default $log_dir is ~/logs):</p>
<p>$ <b>mkdir ~/logs</b><b></b> <br/>
</p> <h3>4. Finished</h3>
<p>The user should now be able to run sbuild.</p>
<p>$ <b>sbuild ...</b><b></b> <br/>
</p> <h2>AUTHORS</h2>
<p>Roger Leigh.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2008 Roger Leigh &lt;rleigh@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>debootstrap</b>(1), <b>sbuild</b>(1), <b>sbuild-adduser</b>(8), <b>sbuild-createchroot</b>(8).</p>
