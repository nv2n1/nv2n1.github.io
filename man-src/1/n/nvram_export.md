---
title: "nvram_export(1)"
name: "nvram_export"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvram_export/"
description: "nvram_export – Cisco NVRAM configuration export"
---

<p>nvram_export – Cisco NVRAM configuration export</p> <h2>SYNOPSIS</h2>
<pre><code>nvram_export nvram_file config_file [ private_file ]</code></pre><h2>DESCRIPTION</h2>
<p>Exports configuration files <b>startup-config</b> and <b>private-config</b> from a dynamips NVRAM file to the target files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>nvram_file</b></dt> 
<dd>File that contains the NVRAM data. On some platforms, NVRAM is simulated inside the ROM.</dd> 
<dt><b>config_file</b></dt> 
<dd>File for 'startup-config'.</dd> 
<dt><b>private_file</b></dt> 
<dd>File for 'private-config'.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="https://github.com/GNS3/dynamips/issues">https://github.com/GNS3/dynamips/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dynamips</b>(1), <b>hypervisor_mode</b>(7) <br/> <a href="http://www.gns3.net/dynamips/">http://www.gns3.net/dynamips/</a> <br/> <a href="http://forum.gns3.net/">http://forum.gns3.net/</a> <br/> <a href="https://github.com/GNS3/dynamips">https://github.com/GNS3/dynamips</a></p> <h2>OLD WEBSITES</h2>
<p><a href="http://www.ipflow.utc.fr/index.php/">http://www.ipflow.utc.fr/index.php/</a> <br/> <a href="http://www.ipflow.utc.fr/blog/">http://www.ipflow.utc.fr/blog/</a> <br/> <a href="http://hacki.at/7200emu/index.php">http://hacki.at/7200emu/index.php</a></p> <h2>AUTHOR</h2>
<p><b>dynamips</b> is being maintained by Flávio J. Saraiva &lt;flaviojs2005@gmail.com&gt;. This manual page was initially written by Erik Wenzel &lt;erik@debian.org&gt; for the Debian GNU/Linux system.</p>
