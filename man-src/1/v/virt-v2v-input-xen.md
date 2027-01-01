---
title: "virt-v2v-input-xen(1)"
name: "virt-v2v-input-xen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-input-xen/"
description: "virt-v2v-input-xen – Using virt-v2v to convert guests from Xen"
---

<p>virt-v2v-input-xen – Using virt-v2v to convert guests from Xen</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v -ic 'xen+ssh://root@xen.example.com'
          -ip passwordfile
          GUEST_NAME [-o* options]</code></pre><h2>DESCRIPTION</h2>
<p>This page documents how to use <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) to convert guests from RHEL 5 Xen, or SLES and OpenSUSE Xen hosts.</p> <h2>INPUT FROM XEN</h2> <h3>SSH authentication</h3>
<p>You can use SSH password authentication, by supplying the name of a file containing the password to the <i>-ip</i> option (note this option does <i>not</i> take the password directly). You may need to adjust <i>/etc/ssh/sshd_config</i> on the Xen server to set &quot;PasswordAuthentication yes&quot;.</p>
<p>If you are not using password authentication, an alternative is to use ssh-agent, and add your ssh public key to <i>/root/.ssh/authorized_keys</i> (on the Xen host). After doing this, you should check that passwordless access works from the virt-v2v server to the Xen host. For example:</p>

<pre> $ ssh root@xen.example.com
 [ logs straight into the shell, no password is requested ]
</pre>
<p>Note that support for non-interactive authentication via the <i>-ip</i> option is incomplete. Some operations remain that still require the user to enter the password manually. Therefore ssh-agent is recommended over the <i>-ip</i> option. See https://bugzilla.redhat.com/1854275.</p>
<p>With some modern ssh implementations, legacy crypto algorithms required to interoperate with RHEL 5 sshd are disabled. To enable them, you may need to add the following &quot;Host&quot; stanza to your <i>~/.ssh/config</i>:</p>

<pre> Host xen.example.com
   KexAlgorithms            +diffie-hellman-group14-sha1
   MACs                     +hmac-sha1
   HostKeyAlgorithms        +ssh-rsa
   PubkeyAcceptedKeyTypes   +ssh-rsa
   PubkeyAcceptedAlgorithms +ssh-rsa
</pre>
<p>(&quot;PubkeyAcceptedKeyTypes&quot; and &quot;PubkeyAcceptedAlgorithms&quot; have identical meaning; the former is the old option name, the latter is the new one. Virt-v2v uses both &quot;libssh&quot; and &quot;ssh&quot; when converting a guest from Xen, and on some operating systems, &quot;libssh&quot; and &quot;ssh&quot; may not both accept the same option variant.)</p>
<p>When connecting to RHEL 5 sshd from RHEL 9, the SHA1 algorithm's use in signatures has to be re-enabled at the OpenSSL level, in addition to the above SSH configuration. Create a file called <i>$HOME</i><i>/openssl-sha1.cnf</i> with the following contents:</p>

<pre> .include /etc/ssl/openssl.cnf
 [openssl_init]
 alg_section = evp_properties
 [evp_properties]
 rh-allow-sha1-signatures = yes
</pre>
<p>and export the following variable into the environment of the &quot;virt-v2v&quot; process:</p>

<pre> OPENSSL_CONF=$HOME/openssl-sha1.cnf
</pre>
<p>Note that the &quot;OPENSSL_CONF&quot; environment variable will only take effect if the libvirt client library used by virt-v2v is at least version 8.6.0.</p> <h3>Test libvirt connection to remote Xen host</h3>
<p>Use the <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1) command to list the guests on the remote Xen host:</p>

<pre> $ virsh -c xen+ssh://root@xen.example.com list --all
  Id    Name                           State
 ----------------------------------------------------
  0     Domain-0                       running
  -     rhel49-x86_64-pv               shut off
</pre>
<p>You should also try dumping the metadata from any guest on your server, like this:</p>

<pre> $ virsh -c xen+ssh://root@xen.example.com dumpxml rhel49-x86_64-pv
 &lt;domain type='xen'&gt;
   &lt;name&gt;rhel49-x86_64-pv&lt;/name&gt;
   [...]
 &lt;/domain&gt;
</pre>
<p><b>If the above commands do not work, then virt-v2v is not going to</b> <b>work either</b>. Fix your libvirt configuration or the remote server before continuing.</p>
<p><b>If the guest disks are located on a host block device</b>, then the conversion will fail. See &quot;Xen or ssh conversions from block devices&quot; below for a workaround.</p> <h3>Importing a guest</h3>
<p>To import a particular guest from a Xen server, do:</p>

<pre> $ virt-v2v -ic 'xen+ssh://root@xen.example.com' \
           rhel49-x86_64-pv \
           -o local -os /var/tmp
</pre>
<p>where &quot;rhel49-x86_64-pv&quot; is the name of the guest (which must be shut down).</p>
<p>In this case the output flags are set to write the converted guest to a temporary directory as this is just an example, but you can also write to libvirt or any other supported target.</p> <h3>Xen or ssh conversions from block devices</h3>
<p>Currently virt-v2v cannot directly access a Xen guest (or any guest located remotely over ssh) if that guest’s disks are located on host block devices.</p>
<p>To tell if a Xen guest uses host block devices, look at the guest XML. You will see:</p>

<pre>  &lt;disk type='block' device='disk'&gt;
    ...
    &lt;source dev='/dev/VG/guest'/&gt;
</pre>
<p>where &quot;type='block'&quot;, &quot;source dev=&quot; and &quot;/dev/...&quot; are all indications that the disk is located on a host block device.</p>
<p>This happens because the qemu ssh block driver that we use to access remote disks uses the ssh sftp protocol, and this protocol cannot correctly detect the size of host block devices.</p>
<p>The workaround is to copy the block device from the remote Xen server to a regular local file, copy the libvirt guest XML, adjust the &quot;disk&quot; element to point to the local file, and use &quot;-i libvirtxml&quot; mode instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
