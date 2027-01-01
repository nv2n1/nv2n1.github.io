---
title: "daxio(1)"
name: "daxio"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxio/"
description: "daxio – Perform I/O on Device DAX devices or zero a Device DAX device"
---

<p><b>daxio</b> - Perform I/O on Device DAX devices or zero a Device DAX device</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ daxio [&lt;options&gt;]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The daxio utility performs I/O on Device DAX devices or zero a Device DAX device. Since the standard I/O APIs (read/write) cannot be used with Device DAX, data transfer is performed on a memory-mapped device. The <b>daxio</b> may be used to dump Device DAX data to a file, restore data from a backup copy, move/copy data to another device or to erase data from a device.</p>
<p>There must be at least one Device DAX device involved either as the input or output. If input or output is not specified, it will default to stdin or stdout respectively.</p>
<p>No length specified will default to input file/device length or to the output file/device length, if input is a special char file or stdin.</p>
<p>For a Device DAX device, <b>daxio</b> will attempt to clear bad blocks within the range of writes before performing the I/O (it can be turned off using the `–clear-bad-blocks=no' option).</p> <h2>OPTIONS</h2>
<p>-i, --input Input device or file to read from.</p>
<p>-o, --output Output device or file to write to.</p>
<p>-z, --zero Zero the output device for <i>len</i> size, or the entire device if no length was provided. The output device must be a Device DAX device.</p>
<p>-b, --clear-bad-blocks=&lt;yes|no&gt; Clear bad blocks within the range of writes before performing the I/O (default: yes).</p>
<p>-l, --len The length in bytes to perform the I/O. To make passing in size easier for kibi, mebi, gibi, and tebi bytes, <i>len</i> may include unit suffix. The <i>len</i> format must be compliant with the format specified in IEC 80000-13, IEEE 1541 or the Metric Interchange Format. These standards accept SI units with obligatory B - kB, MB, GB, ... (multiplier by 1000) suffixes, and IEC units with optional “iB” - KiB, MiB, GiB, ..., K, M, G, ... (multiplier by 1024) suffixes.</p>
<p>-s, --seek The number of bytes to skip over on the output before performing a write. The same suffixes are accepted as for <i>len</i>.</p>
<p>-k, --skip The number of bytes to skip over on the input before performing a read. The same suffixes are accepted as for <i>len</i>.</p>
<p>-V, --version</p>
<p>Prints the version of <b>daxio</b>.</p>
<p>-h, --help</p>
<p>Prints synopsis and list of options.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre># daxio --zero /dev/dax1.0
# daxio --input=/dev/dax1.0 --output=/home/myfile --len=2M --seek=4096
# cat /dev/zero | daxio --output=/dev/dax1.0
# daxio --input=/dev/zero --output=/dev/dax1.0 --skip=4096
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>daxctl</b>(1), <b><a href="/docs/linux/man/1-ndctl/">ndctl</a></b>(1) and <b>&lt;https://pmem.io&gt;</b></p>
