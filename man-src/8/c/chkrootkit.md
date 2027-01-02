---
title: "chkrootkit(8)"
name: "chkrootkit"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chkrootkit/"
description: "chkrootkit – Scan the system for signs of rootkits"
---

<p>chkrootkit – Scan the system for signs of rootkits</p>
 <h2>SYNOPSIS</h2>
<pre><code>chkrootkit [OPTIONS] [TEST...]</code></pre><h2>DESCRIPTION</h2>
<p><b>chkrootkit</b> examines the target system for signs that it has been tampered with. Some tools which <b>chkrootkit</b> uses can be found in <b>/usr/lib/chkrootkit</b>.</p>
 <h2>OPTIONS</h2>
<p>Unlike usual programmes, options cannot be 'combined', so you need to write '<b>-q -n</b>' instead of '<b>-qn</b>'</p>

<dl> 
<dt><b>-q</b></dt> 
<dd>Enter quiet mode. This suppresses output of tests that find nothing suspicious.  </dd> 
<dt><b>-x</b></dt> 
<dd>Enter expert mode. This makes many tests produces additional output showing what they have found.  </dd> 
<dt><b>-d</b></dt> 
<dd>Enter debug mode. This shows exactly what chkrootkit is doing at every step (it includes running chkrootkit with <b>set -x</b>).  </dd> 
<dt><b>-e &quot;</b><i>FILE1</i>[ <i>FILE2</i>...]<b>&quot;</b></dt> 
<dd>Exclude listed files from the results of some tests. The list should be space-separated (which will generally require quoting when run from a shell). You can also specify <b>-e</b> several times. Use this to remove false positives from the result of many tests - see <b>/usr/share/doc/chkrootkit/README.FALSE-POSITIVES.gz</b>.  </dd> 
<dt><b>-s</b> <i>REGEXP</i></dt> 
<dd>Similar to <b>-e</b> but only applies to the result of the sniffer test. This test will class standard network managers like <b>systemd-networkd</b>(1), <b>NetworkManager</b>(1) or <b>wpa_supplicant</b>(1) as packet sniffers. You can remove such messages from the output with something like <b>chkrootkit -s '(systemd-networkd|NetworkManager|wpa_supplicant)'</b> (you may want to use a more precise regular expression, see <b>/etc/chkrootkit/chkrootkit.conf</b>). The argument can be any regular expression understood by <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) and is applied to every line of the output of the <b>ifpromisc</b> test .  </dd> 
<dt><b>-p</b> <i>DIR1</i>[<b>:</b><i>DIR2</i>...]</dt> 
<dd>Specify an alternative <i>$PATH</i>. <b>chkrootkit</b> assumes that standard programmes, like <i><a href="/docs/linux/man/1-find/">find</a></i>(1) and<i><a href="/docs/linux/man/1-grep/">grep</a></i>(1), are uncompromised. The intention is that you place trusted copies of such binaries where they cannot be modified and invoke with something like <b>chkrootkit -p /media/usb</b>  </dd> 
<dt><b>-r</b> <i>DIR</i></dt> 
<dd>Use <i>DIR</i> as the root directory. For example, you might mount a compromised disk on an uncompromised system and run <b>chkrootkit -r /mnt</b>.  </dd> 
<dt><b>-n</b></dt> 
<dd>make some tests ignore NFS-mounted directories.  </dd> 
<dt><b>-T</b> <i>FSTYPE</i><b></b></dt> 
<dd>make some tests ignore file systems of type <i>FSTYPE</i>. This uses <b><a href="/docs/linux/man/1-find/">find</a></b>(1)'s <b>-fstype</b> option.  </dd> 
<dt><b>-l</b></dt> 
<dd>Print available tests.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print a short help message and exit.  </dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Manual page written by Yotam Rubin &lt;yotam@makif.omer.k12.il&gt;, Marcos Fouces &lt;marcos@debian.org&gt;, Lantz Moore &lt;lmoore@debian.org&gt;, and Richard Lewis &lt;richard.lewis.debian@googlemail.com&gt; for the Debian project. It may be used by others.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-strings/">strings</a></b>(1) <b>chklastlog</b>(8) <b>chkwtmp</b>(8)</p>
