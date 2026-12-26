---
title: "i2cdetect(8)"
name: "i2cdetect"
section: "8"
letter: "i"
url: "/docs/linux/man/8-i2cdetect/"
description: "i2cdetect – detect I2C chips"
---

<p>i2cdetect – detect I2C chips</p>
 <h2>SYNOPSIS</h2>
<pre><code>i2cdetect [-y] [-a] [-q|-r]
    i2cbus [first last]
  
  i2cdetect -F i2cbus
  
  i2cdetect -V
  
  i2cdetect -h
  
  i2cdetect -l</code></pre><h2>DESCRIPTION</h2>
<p>i2cdetect is a userspace program to scan an I2C bus for devices. It outputs a table with the list of detected devices on the specified bus. <i>i2cbus</i> indicates the number or name of the I2C bus to be scanned, and should correspond to one of the busses listed by <i>i2cdetect -l</i>. The optional parameters <i>first</i> and <i>last</i> restrict the scanning range (default: from 0x08 to 0x77).</p>
<p>As there is no standard I2C detection command, i2cdetect uses arbitrary SMBus commands (namely SMBus quick write and SMBus receive byte) to probe for devices. By default, the command used is the one believed to be the safest for each address. See options <i>-q</i> and <i>-r</i> to change this behavior.</p>
<p>i2cdetect can also be used to query the functionalities of an I2C bus (see option <b>-F</b>.)</p>
 <h2>WARNING</h2>
<p>This program can confuse your I2C bus, cause data loss and worse!</p>
 <h2>INTERPRETING THE OUTPUT</h2>
<p>Each cell in the output table will contain one of the following symbols:</p>
<ul> <li>&quot;--&quot;. The address was probed but no chip answered.</li> <li>&quot;UU&quot;. Probing was skipped, because this address is currently in use by a driver. This strongly suggests that there is a chip at this address.</li> <li>An address number in hexadecimal, e.g. &quot;2d&quot; or &quot;4e&quot;. A chip was found at this address.  </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-y</b></dt> 
<dd>Disable interactive mode. By default, i2cdetect will wait for a confirmation from the user before messing with the I2C bus. When this flag is used, it will perform the operation directly. This is mainly meant to be used in scripts.</dd> 
<dt><b>-a</b></dt> 
<dd>Force scanning of non-regular addresses. Not recommended.</dd> 
<dt><b>-q</b></dt> 
<dd>Use SMBus &quot;quick write&quot; command for probing. Not recommended. This is known to corrupt the Atmel AT24RF08 EEPROM found on many IBM Thinkpad laptops.</dd> 
<dt><b>-r</b></dt> 
<dd>Use SMBus &quot;receive byte&quot; command for probing. Not recommended. This is known to lock SMBus on various write-only chips (most notably clock chips at address 0x69).</dd> 
<dt><b>-F</b></dt> 
<dd>Display the list of functionalities implemented by the adapter and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the help and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>Output a list of installed busses.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>List all available I2C busses:</p> <pre># i2cdetect -l</pre> 
<p>Immediately scan the standard addresses on I2C bus 9 (i2c-9), using the default method for each address (no user confirmation):</p> <pre># i2cdetect -y 9</pre> 
<p>Query the functionalities of I2C bus 1 (i2c-1):</p> <pre># i2cdetect -F 1</pre> 
<p>Scan addresses 0x10 to 0x17 on the I2C bus named &quot;SMBus I801 adapter at efa0&quot;, using the &quot;receive byte&quot; method, after user confirmation:</p> <pre># i2cdetect -r &quot;SMBus I801 adapter at efa0&quot; 0x10 0x17</pre> 
 <h2>BUGS</h2>
<p>To report bugs or send fixes, please write to the Linux I2C mailing list &lt;linux-i2c@vger.kernel.org&gt; with Cc to the current maintainer: Jean Delvare &lt;jdelvare@suse.de&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-i2cdump/">i2cdump</a>(8), <a href="/docs/linux/man/8-i2cget/">i2cget</a>(8), <a href="/docs/linux/man/8-i2cset/">i2cset</a>(8), i2ctransfer(8), <a href="/docs/linux/man/8-sensors-detect/">sensors-detect</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Frodo Looijaard, Mark D. Studebaker and Jean Delvare</p>
<p>This manual page was originally written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system.</p>
