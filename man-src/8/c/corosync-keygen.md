---
title: "corosync-keygen(8)"
name: "corosync-keygen"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-keygen/"
description: "corosync-keygen – Generate an authentication key for Corosync."
---

<p>corosync-keygen – Generate an authentication key for Corosync.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-keygen [-k &lt;filename&gt;] [-m &lt;randomfile&gt;] [-s size] [-l] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>If you want to configure corosync to use cryptographic techniques to ensure authenticity and privacy of the messages, you will need to generate a private key.</p>
<p><b>corosync-keygen</b> creates this key and writes it to /etc/corosync/authkey or to file specified by -k option.</p>
<p>This private key must be copied to every processor in the cluster. If the private key isn't the same for every node, those nodes with nonmatching private keys will not be able to join the same configuration.</p>
<p>Copy the key to some security transportable storage or use ssh to transmit the key from node to node. Then install the key with the command:</p>
<p>unix#: install -D --group=0 --owner=0 --mode=0400 /path_to_authkey/authkey /etc/corosync/authkey</p>
<p>If a message &quot;Invalid digest&quot; appears from the corosync executive, the keys are not consistent between processors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k &lt;filename&gt;</b></dt> 
<dd>This specifies the fully qualified path to the shared key to create. <br/> The default is /etc/corosync/authkey.</dd> 
<dt><b>-r</b></dt> 
<dd>Random number source file. Default is /dev/urandom. As an example /dev/random may be used when really superb randomness is needed.</dd> 
<dt><b>-s size</b></dt> 
<dd>Size of the generated key in bytes. Default is 256 bytes. Allowed range is &lt;128, 4096&gt;.</dd> 
<dt><b>-l</b></dt> 
<dd>Option is not used and it's kept only for compatibility.</dd> 
<dt><b>-h</b></dt> 
<dd>Print basic usage.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Generate the key.</dt> 
<dd> <pre># corosync-keygen
Corosync Cluster Engine Authentication key generator.
Gathering 2048 bits for key from /dev/urandom.
Writing corosync key to /etc/corosync/authkey</pre>  </dd> 
<dt>Generate longer key and store it in the /tmp/authkey file.</dt> 
<dd> <pre>$ corosync-keygen -s 2048 -k /tmp/authkey
Corosync Cluster Engine Authentication key generator.
Gathering 16384 bits for key from /dev/urandom.
Writing corosync key to /tmp/authkey.</pre>  </dd> 
<dt>Generate superb key using /dev/random</dt> 
<dd> <pre># corosync-keygen -r /dev/random
Gathering 2048 bits for key from /dev/random.
Press keys on your keyboard to generate entropy.
Press keys on your keyboard to generate entropy (1128 bits still needed).
Press keys on your keyboard to generate entropy (504 bits still needed).
Press keys on your keyboard to generate entropy (128 bits still needed).
Press keys on your keyboard to generate entropy (32 bits still needed).
Writing corosync key to /etc/corosync/authkey.</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7), <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5),</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
