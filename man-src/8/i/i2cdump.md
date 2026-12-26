---
title: "i2cdump(8)"
name: "i2cdump"
section: "8"
letter: "i"
url: "/docs/linux/man/8-i2cdump/"
description: "i2cdump – examine I2C registers"
---

<p>i2cdump – examine I2C registers</p>
 <h2>SYNOPSIS</h2>
<pre><code>i2cdump [-f] [-r first-last] [-y]
    [-a] i2cbus address [mode [bank
    [bankreg]]]
  
  i2cdump -V
  
  i2cdump -h</code></pre><h2>DESCRIPTION</h2>
<p>i2cdump is a small helper program to examine registers visible through the I2C bus.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Display the version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the help and exit.</dd> 
<dt><b>-f</b></dt> 
<dd>Force access to the device even if it is already busy. By default, i2cdump will refuse to access a device which is already under the control of a kernel driver. Using this flag is dangerous, it can seriously confuse the kernel driver in question. It can also cause i2cdump to return invalid results. So use at your own risk and only if you know what you're doing.</dd> 
<dt><b>-r first-last</b></dt> 
<dd>Limit the range of registers being accessed. This option is not available with mode <b>s</b>. For mode <b>W</b>, <b>first</b> must be even and <b>last</b> must be odd.</dd> 
<dt><b>-y</b></dt> 
<dd>Disable interactive mode. By default, i2cdump will wait for a confirmation from the user before messing with the I2C bus. When this flag is used, it will perform the operation directly. This is mainly meant to be used in scripts.</dd> 
<dt><b>-a</b></dt> 
<dd>Allow using addresses between 0x00 - 0x07 and 0x78 - 0x7f. Not recommended.</dd>
</dl>
<p>At least two options must be provided to i2cdump. <i>i2cbus</i> indicates the number or name of the I2C bus to be scanned. This number should correspond to one of the busses listed by <i>i2cdetect -l</i>. <i>address</i> indicates the address to be scanned on that bus, and is an integer between 0x08 and 0x77.</p>
<p>The <i>mode</i> parameter, if specified, is one of the letters <b>b</b>, <b>w</b>, or <b>i</b>, corresponding to a read size of a single byte, a 16-bit word, an I2C block, respectively. The <b>c</b> mode is a little different, it reads all bytes consecutively, and is useful for chips that have an address auto-increment feature, such as EEPROMs. The <b>W</b> mode is also special, it is similar to <b>w</b> except that a read command will only be issued on even register addresses; this is again mainly useful for EEPROMs.</p>
<p>A <b>p</b> can also be appended to the <i>mode</i> parameter (except for <b>i</b> and <b>W</b>) to enable PEC. If the <i>mode</i> parameter is omitted, i2cdump defaults to byte access without PEC.</p>
<p>The <i>bank</i> and <i>bankreg</i> parameters are useful on the W83781D and similar chips (at the time of writing, all Winbond and Asus chips). <i>bank</i> is an integer between 0 and 7, and <i>bankreg</i> is an integer between 0x00 and 0xFF (default value: 0x4E). The W83781D data sheet has more information on bank selection.</p>
 <h2>WARNING</h2>
<p>i2cdump can be dangerous if used improperly. Most notably, the <b>c</b> mode starts with WRITING a byte to the chip. On most chips it will be stored in the address pointer register, which is OK, but some chips with a single register or no (visible) register at all will most likely see this as a real WRITE, resulting in possible misbehavior or corruption. Do not use i2cdump on random addresses. Anyway, it is of little use unless you have good knowledge of the chip you're working with and an idea of what you are looking for.</p>
 <h2>EXAMPLES</h2>
<p>Dump the whole contents of I2C device at 7-bit address 0x50 on bus 9 (i2c-9), using the default read method (byte mode), after user confirmation:</p> <pre># i2cdump 9 0x50</pre> 
<p>Immediately dump the whole contents of I2C device at 7-bit address 0x50 on bus 9 (i2c-9), using I2C block read transactions (no user confirmation):</p> <pre># i2cdump -y 9 0x50 i</pre> 
<p>If the device is an EEPROM, the output would typically be the same as output of the previous example.</p>
<p>Dump registers 0x00 to 0x3f of the I2C device at 7-bit address 0x2d on bus 1 (i2c-1), using the default read method (byte mode), after user confirmation:</p> <pre># i2cdump -r 0x00-0x3f 1 0x2d</pre> 
 <h2>BUGS</h2>
<p>To report bugs or send fixes, please write to the Linux I2C mailing list &lt;linux-i2c@vger.kernel.org&gt; with Cc to the current maintainer: Jean Delvare &lt;jdelvare@suse.de&gt;.</p>
<p>SMBus block mode used to be supported by this tool. Please use <i>i2cget</i> instead.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-i2cdetect/">i2cdetect</a>(8), <a href="/docs/linux/man/8-i2cget/">i2cget</a>(8), <a href="/docs/linux/man/8-i2cset/">i2cset</a>(8), i2ctransfer(8), <a href="/docs/linux/man/8-isadump/">isadump</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Frodo Looijaard, Mark D. Studebaker and Jean Delvare</p>
<p>This manual page was originally written by David Z Maze &lt;dmaze@debian.org&gt; for the Debian GNU/Linux system.</p>
