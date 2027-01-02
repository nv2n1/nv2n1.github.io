---
title: "ltsp-nfs(8)"
name: "ltsp-nfs"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-nfs/"
description: "ltsp nfs – configure NFS exports for LTSP"
---

<p><b>ltsp nfs</b> - configure NFS exports for LTSP</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] nfs [-h nfs-home] [t nfs-tftp]</code></pre><h2>DESCRIPTION</h2>
<p>Install /etc/exports.d/ltsp-nfs.conf in order to export /srv/ltsp ($BASE_DIR), /srv/tftp/ltsp ($TFTP_DIR) and optionally /home ($HOME_DIR).</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-h</b>, <b>--nfs-home</b>=<i>0|1</i></dt> 
<dd>Export /home over NFS3. Defaults to 0. Note that NFS3 is insecure for home, so by default SSHFS is used. To specify a different directory, set $HOME_DIR in /etc/ltsp/ltsp.conf.  </dd> 
<dt><b>-t</b>, <b>--nfs-tftp</b>=<i>0|1</i></dt> 
<dd>Export /srv/tftp/ltsp over NFS3. Defaults to 1. To specify a different directory, set $TFTP_DIR in /etc/ltsp/ltsp.conf.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To export /home over NFS (insecure), use the following ltsp.conf parameters:</p>

<pre>[server]
NFS_HOME=1
[clients]
FSTAB_HOME=&quot;server:/home /home nfs defaults,nolock 0 0&quot;
</pre>

<p>And run these commands on the server:</p>

<pre>ltsp initrd  # This is needed whenever ltsp.conf is modified
ltsp nfs
</pre>

<p>To export only some user homes over NFS while the rest still use SSHFS, use these lines in ltsp.conf instead:</p>

<pre>[server]
NFS_HOME=1
HOME_DIR=/home/nfs
[clients]
FSTAB_HOME=&quot;server:/home/nfs /home nfs defaults,nolock 0 0&quot;
</pre>

<p>Then run the following commands on the server, to move some home directories under /home/nfs and to create appropriate symlinks in case the users ever need to SSH to the server. Note that the NFS server doesn't follow symlinks outside of an export:</p>

<pre>mkdir /home/nfs
for u in guest01 guest02; do
    mv &quot;/home/$u&quot; /home/nfs/
    ln -s &quot;nfs/$u&quot; &quot;/home/$u&quot;
done
ltsp initrd
ltsp nfs
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
