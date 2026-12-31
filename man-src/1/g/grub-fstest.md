---

title: "grub-fstest(1)"
name: "grub-fstest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-fstest/"
description: "grub-fstest – debug tool for GRUB filesystem drivers"
---

<p>grub-fstest – debug tool for GRUB filesystem drivers</p> <h2>SYNOPSIS</h2>
<pre><code>grub-fstest [OPTION...] IMAGE_PATH COMMANDS</code></pre><h2>DESCRIPTION</h2>
<p>Debug tool for filesystem driver.</p>
<dl> 
 
<dd>Commands:</dd>
</dl>
<dl> 
<dt>blocklist FILE</dt> 
<dd>Display blocklist of FILE.</dd> 
<dt>cat FILE</dt> 
<dd>Copy FILE to standard output.</dd> 
<dt>cmp FILE LOCAL</dt> 
<dd>Compare FILE with local file LOCAL.</dd> 
<dt>cp FILE LOCAL</dt> 
<dd>Copy FILE to local file LOCAL.</dd> 
<dt>crc FILE</dt> 
<dd>Get crc32 checksum of FILE.</dd> 
<dt>hex FILE</dt> 
<dd>Show contents of FILE in hex.</dd> 
<dt>ls PATH</dt> 
<dd>List files in PATH.</dd> 
<dt>xnu_uuid DEVICE</dt> 
<dd>Compute XNU UUID of the device.</dd> 
<dt>zfs-bootfs ZFS_DATASET</dt> 
<dd>Compute ZFS dataset bootpath.</dd> 
<dt><b>-c</b>, <b>--diskcount</b>=<i>NUM</i></dt> 
<dd>Specify the number of input files.</dd> 
<dt><b>-C</b>, <b>--crypto</b></dt> 
<dd>Mount crypto devices.</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>STRING</i></dt> 
<dd>Set debug environment variable.</dd> 
<dt><b>-K</b>, <b>--zfs-key</b>=<i>FILE</i>|prompt</dt> 
<dd>Load zfs crypto key.</dd> 
<dt><b>-n</b>, <b>--length</b>=<i>NUM</i></dt> 
<dd>Handle N bytes in output file.</dd> 
<dt><b>-r</b>, <b>--root</b>=<i>DEVICE_NAME</i></dt> 
<dd>Set root device.</dd> 
<dt><b>-s</b>, <b>--skip</b>=<i>NUM</i></dt> 
<dd>Skip N bytes from output file.</dd> 
<dt><b>-u</b>, <b>--uncompress</b></dt> 
<dd>Uncompress data.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-probe/">grub-probe</a></b>(8)</p>
<p>The full documentation for <b>grub-fstest</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-fstest</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-fstest</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
