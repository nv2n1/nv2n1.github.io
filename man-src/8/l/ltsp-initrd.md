---
title: "ltsp-initrd(8)"
name: "ltsp-initrd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-initrd/"
description: "ltsp initrd – create the ltsp.img initrd add-on"
---

<p><b>ltsp initrd</b> - create the ltsp.img initrd add-on</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] initrd</code></pre><h2>DESCRIPTION</h2>
<p>Create a secondary initrd in /srv/tftp/ltsp/ltsp.img, that contains the LTSP client code from /usr/share/ltsp/{client,common} and everything under /etc/ltsp, including the ltsp.conf settings file. Additionally it contains the server users and groups lists (passwd/group) and public SSH keys. LTSP clients receive this initrd in addition to their usual one.</p>

<p>This means that whenever you add new users or edit <b>ltsp.conf(5)</b>, you need to run <b>ltsp initrd</b> to update <b>ltsp.img</b>, and reboot the clients.</p>

<p>It also means that you can very easily put template xorg.conf or sshfs or other files in /etc/ltsp, and have them on the clients in seconds, without having to run <b>ltsp image</b>.</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
 <h2>EXAMPLES</h2>
<p>Most live CDs do not contain sshfs, so by default you can only use NFS home with them. But sshfs is a small binary without many dependencies, so you may usually provide it to the clients if you include it to ltsp.img:</p>

<pre>mkdir -p /etc/ltsp/bin
cp /usr/bin/sshfs /etc/ltsp/bin/sshfs-$(uname -m)
ltsp initrd
</pre>

<p>You can even provide multiple sshfs versions for different architectures. LTSP contains code to automatically use those sshfs binaries if it can't find the /usr/bin/sshfs one.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
