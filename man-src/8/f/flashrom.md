---
title: "flashrom(8)"
name: "flashrom"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flashrom/"
description: "flashrom – detect, read, write, verify and erase flash chips"
---

<p><b>flashrom</b> - detect, read, write, verify and erase flash chips</p> <h2>SYNOPSIS</h2>
<pre><code>flashrom [-h|-R|-L|
-p &lt;programmername&gt;[:&lt;parameters&gt;] [-c &lt;chipname&gt;]
(--flash-name|--flash-size|
[-E|-x|-r [&lt;file&gt;]|-w [&lt;file&gt;]|-v [&lt;file&gt;]]
[(-l &lt;file&gt;|--ifd|--fmap|--fmap-file &lt;file&gt;)
[-i &lt;include&gt;[:&lt;file&gt;]]]
[--wp-status] [--wp-list] [--wp-enable|--wp-disable]
[--wp-range &lt;start&gt;,&lt;length&gt;|--wp-region &lt;region&gt;]
[-n] [-N] [-f]
[--rpmc-root-key &lt;keyfile&gt;] [--key-data &lt;value&gt;]
[--counter-address &lt;address&gt;]
[--get-rpmc-status] [--write-root-key] [--update-hmac-key]
[--increment-counter &lt;current&gt;] [--get-counter])]
[-V[V[V]]] [-o &lt;logfile&gt;] [--progress] [--sacrifice-ratio &lt;ratio&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>flashrom</b> is a utility for detecting, reading, writing, verifying and erasing flash chips. It's often used to flash BIOS/EFI/coreboot/firmware images in-system using a supported mainboard. However, it also supports various external PCI/USB/parallel-port/serial-port based devices which can program flash chips, including some network cards (NICs), SATA/IDE controller cards, graphics cards, the Bus Pirate device, various FTDI FT2232/FT4232H/FT4233H/FT232H based USB devices, and more.</p>
<p>It supports a wide range of DIP32, PLCC32, DIP8, SO8/SOIC8, TSOP32, TSOP40, TSOP48, and BGA chips, which use various protocols such as LPC, FWH, parallel flash, or SPI.</p> <h2>OPTIONS</h2>
<p>You can specify one of <b>-h</b>, <b>-R</b>, <b>-L</b>, <b>-E</b>, <b>-r</b>, <b>-w</b>, <b>-v</b>, a RPMC command or no operation. If no operation is specified, <b>flashrom</b> will only probe for flash chips. It is recommended that if you try <b>flashrom</b> the first time on a system, you run it in probe-only mode and check the output. Also you are advised to make a backup of your current ROM contents with <b>-r</b> before you try to write a new image. All operations involving any chip access (probe/read/write/...) require the <b>-p/--programmer</b> option to be used (please see below).</p> <dl> 
<dt><b>-r, --read [&lt;file&gt;]</b></dt> 
<dd>Read flash ROM contents and save them into the given <b>&lt;file&gt;</b>. If the file already exists, it will be overwritten. <p>The <b>&lt;file&gt;</b> parameter is required here unless reading is restricted to one or more flash regions via the <b>-i/--include</b> parameter and the file is specified there. See the <b>--include</b> section below for examples.</p> </dd> 
<dt><b>-w, --write (&lt;file&gt;|-)</b></dt> 
<dd>Write <b>&lt;file&gt;</b> into flash ROM. If <b>-</b> is provided instead, contents will be read from stdin. This will first automatically erase the chip, then write to it. <p>In the process the chip is also read several times. First an in-memory backup is made for disaster recovery and to be able to skip regions that are already equal to the image file. This copy is updated along with the write operation. In case of erase errors it is even re-read completely. After writing has finished and if verification is enabled, the whole flash chip is read out and compared with the input image.</p> <p>The <b>&lt;file&gt;</b> parameter is required here unless writing is restricted to one or more flash regions via the <b>-i/--include</b> parameter and the file is specified there. See the <b>--include</b> section below for examples.</p> </dd> 
<dt><b>-n, --noverify</b></dt> 
<dd>Skip the automatic verification of flash ROM contents after writing. Using this option is <b>not</b> recommended, you should only use it if you know what you are doing and if you feel that the time for verification takes too long. <p>Typical usage is:</p> </dd>
</dl> 
<pre>flashrom -p prog -n -w &lt;file&gt;
</pre>
<p>This option is only useful in combination with <b>--write</b>.</p>
<dl> 
<dt><b>-N, --noverify-all</b></dt> 
<dd>Skip not included regions during automatic verification after writing (cf. <b>-l</b> and <b>-i</b>). You should only use this option if you are sure that communication with the flash chip is reliable (e.g. when using the <b>internal</b> programmer). Even if <b>flashrom</b> is instructed not to touch parts of the flash chip, their contents could be damaged (e.g. due to misunderstood erase commands). <p>This option is required to flash an Intel system with locked ME flash region using the <b>internal</b> programmer. It may be enabled by default in this case in the future.</p> </dd> 
<dt><b>-v, --verify (&lt;file&gt;|-)</b></dt> 
<dd>Verify the flash ROM contents against the given <b>&lt;file&gt;</b>. If <b>-</b> is provided instead, contents will be written to the stdout. <p>The <b>&lt;file&gt;</b> parameter is required here unless verification is restricted to one or more flash regions via the <b>-i/--include</b> parameter and the file is specified there. See the <b>--include</b> section below for examples.</p> </dd> 
<dt><b>-E, --erase</b></dt> 
<dd>Erase the flash ROM chip.</dd> 
<dt><b>-x, --extract</b></dt> 
<dd>Extract every region defined on the layout from flash ROM chip to a file with the same name as the extracted region (replacing spaces with underscores).</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>More verbose output. This option can be supplied multiple times (max. 3 times, i.e. <b>-VVV</b> ) for even more debug output.</dd> 
<dt><b>-c, --chip &lt;chipname&gt;</b></dt> 
<dd>Probe only for the specified flash ROM chip. This option takes the chip name as printed by <b>flashrom -L</b> without the vendor name as parameter. Please note that the chip name is case sensitive.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force one or more of the following actions:</dd>
</dl> <ul> <li>Force chip read and pretend the chip is there.</li> <li>Force chip access even if the chip is bigger than the maximum supported size for the flash bus.</li> <li>Force erase even if erase is known bad.</li> <li>Force write even if write is known bad.</li>
</ul>
<dl> 
<dt><b>-l, --layout &lt;file&gt;</b></dt> 
<dd>Read ROM layout from <b>&lt;file&gt;</b>. <p><b>flashrom</b> supports ROM layouts. This allows you to flash certain parts of the flash chip only. A ROM layout file contains multiple lines with the following syntax:</p> </dd>
</dl> 
<pre>startaddr:endaddr imagename
</pre>
<p><b>startaddr</b> and <b>endaddr</b> are hexadecimal addresses within the ROM file and do not refer to any physical address. Please note that using a 0x prefix for those hexadecimal numbers is not necessary, but you can't specify decimal/octal numbers. <b>imagename</b> is an arbitrary name for the region/image from <b>startaddr</b> to <b>endaddr</b> (both addresses included).</p>
<p>Example:</p> 
<pre>00000000:00008fff gfxrom
00009000:0003ffff normal
00040000:0007ffff fallback
</pre>
<p>If you only want to update the image named <b>normal</b> in a ROM based on the layout above, run:</p> 
<pre>flashrom -p prog --layout rom.layout --image normal -w some.rom
</pre>
<p>To update only the images named <b>normal</b> and <b>fallback</b>, run:</p> 
<pre>flashrom -p prog -l rom.layout -i normal -i fallback -w some.rom
</pre>
<p>Overlapping sections are not supported.</p>
<dl> 
<dt><b>--fmap</b></dt> 
<dd>Read layout from fmap in flash chip. <p><b>flashrom</b> supports the fmap binary format which is commonly used by coreboot for partitioning a flash chip. The on-chip fmap will be read and used to generate the layout.</p> <p>If you only want to update the <b>COREBOOT</b> region defined in the fmap, run:</p> </dd>
</dl> 
<pre>flashrom -p prog --fmap --image COREBOOT -w some.rom
</pre>
<dl> 
<dt><b>--fmap-file &lt;file&gt;</b></dt> 
<dd>Read layout from a <b>&lt;file&gt;</b> containing binary fmap (e.g. coreboot roms). <p><b>flashrom</b> supports the fmap binary format which is commonly used by coreboot for partitioning a flash chip. The fmap in the specified file will be read and used to generate the layout.</p> <p>If you only want to update the <b>COREBOOT</b> region defined in the binary fmap file, run:</p> </dd>
</dl> 
<pre>flashrom -p prog --fmap-file some.rom --image COREBOOT -w some.rom
</pre>
<dl> 
<dt><b>--ifd</b></dt> 
<dd>Read ROM layout from Intel Firmware Descriptor. <p><b>flashrom</b> supports ROM layouts given by an Intel Firmware Descriptor (IFD). The on-chip descriptor will be read and used to generate the layout. If you need to change the layout, you have to update the IFD only first.</p> <p>The following ROM images may be present in an IFD:</p> </dd>
</dl> <pre><b>fd</b>    - the IFD itself
<b>bios</b>  - the host firmware aka. BIOS
<b>me</b>    - Intel Management Engine firmware
<b>gbe</b>   - gigabit ethernet firmware
<b>pd</b>    - platform specific data</pre>

<dl> 
<dt><b>-i, --include &lt;region&gt;[:&lt;file&gt;]</b></dt> 
<dd>Read, write, or verify only <b>&lt;region&gt;</b> to or from ROM. The <b>-i</b> option may be used multiple times if the user wishes to read, write, or verify multiple regions using a single command. <p>The user may optionally specify a corresponding <b>&lt;file&gt;</b> for any region they wish to read or write. A read operation will read the corresponding regions from ROM and write individual files for each one. A write option will read file(s) and write to the corresponding region(s) in ROM.</p> <p>For all read/write/verify operations, the <b>&lt;file&gt;</b> parameter following those operations becomes optional and will be ignored if present whenever the &lt;file&gt; is specified following the region.</p> <p>Common rules for -r/-w/-v syntax parsing:</p> </dd>
</dl> <ul> <li>If no filename is specified at all, quit.</li> <li>If a file is specified for -r/-w/-v and no files are specified with -i args (or -i is not used), then that file will be used for reading/ writing/verifying the entire ROM.</li> <li>If no filename is specified for -r/-w/-v, but files are specified for -i, then the number of file arguments for -i options must be equal to the total number of -i options.</li>
</ul>
<p>Rules for reading:</p> <ul> <li>If files are specified for -i args but not -r, do partial reads for each -i arg, creating a new file for each region. Each -i option must specify a filename.</li> <li>If filenames are specified for -r and -i args, then:</li>
</ul> <ul> <li>Do partial read for each -i arg, creating a new file for each region where a filename is provided (-i region:filename).</li> <li>Create a ROM-sized file with partially filled content. For each -i arg, fill the corresponding offset with content from ROM.</li>
</ul>
<p>Rules for writing and verifying:</p> <ul> <li>If files are specified for both -w/-v and -i args, -i files take priority (files specified for -w/-v are unused).</li> <li>If files are specified for -i args but not -w, do partial writes for each -i arg. Likewise for -v and -i args. All -i args must supply a filename. Any omission is considered ambiguous.</li> <li>Regions with a filename associated must not overlap. This is also considered ambiguous. Note: This is checked later since it requires processing the layout/fmap first.</li>
</ul>

<dl> 
<dt><b>Examples:</b></dt> 
<dd>To read regions named <b>foo</b> and <b>bar</b> in layout file <b>&lt;layout&gt;</b> into region-sized files <b>foo.bin</b> and <b>bar.bin</b>, run:</dd>
</dl> 
<pre>flashrom -p prog -r -l &lt;layout&gt; -i foo:foo.bin -i bar:bar.bin
</pre>
<p>To write files <b>foo.bin</b> and <b>bar.bin</b> into regions named <b>foo</b> and <b>bar</b> in layout file <b>&lt;layout&gt;</b> to the ROM, run:</p> 
<pre>flashrom -p prog -w -l &lt;layout&gt; -i foo:foo.bin -i bar:bar.bin
</pre>
<p>To verify regions named <b>foo</b> and <b>bar</b> using layout file <b>&lt;layout&gt;</b> and files <b>foo.bin</b> and <b>bar.bin</b>, run:</p> 
<pre>flashrom -p prog -v -l &lt;layout&gt; -i foo:foo.bin -i bar:bar.bin
</pre>
<dl> 
<dt><b>--wp-status</b></dt> 
<dd>Prints the flash's current status register protection mode and write protection range.</dd> 
<dt><b>--wp-list</b></dt> 
<dd>Prints a list of all protection ranges that the flash supports.</dd> 
<dt><b>--wp-enable</b></dt> 
<dd>Enables hardware status register protection (SRP) if the flash supports it. Once SRP is enabled, operations that change the flash's status registers (including <b>--wp-disable</b> and <b>--wp-range</b>) can only be performed if the flash's #WP pin is at an inactive logic level.</dd> 
<dt><b>--wp-disable</b></dt> 
<dd>Disables status register protection if the flash allows it.</dd> 
<dt><b>--wp-range &lt;start&gt;,&lt;length&gt;</b></dt> 
<dd>Configures the flash to protect a range of addresses from &lt;start&gt; to (&lt;start&gt; + &lt;length&gt; - 1), bounds inclusive. The range must be supported by the flash, see <b>--wp-list</b>.</dd> 
<dt><b>--wp-region &lt;region&gt;</b></dt> 
<dd>Same as <b>--wp-range</b> but protects the range occupied by an image region. This option requires a image layout to be specified, see <b>--layout</b>. The region must be supported by the flash, see <b>--wp-list</b>.</dd> 
<dt><b>--flash-name</b></dt> 
<dd>Prints out the detected flash chip's name.</dd> 
<dt><b>--flash-size</b></dt> 
<dd>Prints out the detected flash chip's size.</dd> 
<dt><b>--flash-contents &lt;ref-file&gt;</b></dt> 
<dd>The file contents of <b>&lt;ref-file&gt;</b> will be used to decide which parts of the flash need to be written. Providing this saves an initial read of the full flash chip. Be careful, if the provided data doesn't actually match the flash contents, results are undefined.</dd> 
<dt><b>-L, --list-supported</b></dt> 
<dd>List the flash chips, chipsets, mainboards, and external programmers (including PCI, USB, parallel port, and serial port based devices) supported by <b>flashrom</b>. <p>There are many unlisted boards which will work out of the box, without special support in <b>flashrom</b>. Please let us know if you can verify that other boards work or do not work out of the box.</p> <p><b>IMPORTANT</b>: For verification you have to test an ERASE and/or WRITE operation, so make sure you only do that if you have proper means to recover from failure!</p> </dd> 
<dt><b>-p, --programmer &lt;name&gt;[:parameter[,parameter[,parameter]]]</b></dt> 
<dd>Specify the programmer device. This is mandatory for all operations involving any chip access (probe/read/write/...). Currently supported are:</dd>
</dl> <ul> <li><b>internal</b> (for in-system flashing in the mainboard)</li> <li><b>dummy</b> (virtual programmer for testing <b>flashrom</b>)</li> <li><b>nic3com</b> (for flash ROMs on 3COM network cards)</li> <li><b>nicrealtek</b> (for flash ROMs on Realtek and SMC 1211 network cards)</li> <li><b>nicnatsemi</b> (for flash ROMs on National Semiconductor DP838* network cards)</li> <li><b>nicintel</b> (for parallel flash ROMs on Intel 10/100Mbit network cards)</li> <li><b>gfxnvidia</b> (for flash ROMs on NVIDIA graphics cards)</li> <li><b>drkaiser</b> (for flash ROMs on Dr. Kaiser PC-Waechter PCI cards)</li> <li><b>satasii</b> (for flash ROMs on Silicon Image SATA/IDE controllers)</li> <li><b>satamv</b> (for flash ROMs on Marvell SATA controllers)</li> <li><b>atahpt</b> (for flash ROMs on Highpoint ATA/RAID controllers)</li> <li><b>atavia</b> (for flash ROMs on VIA VT6421A SATA controllers)</li> <li><b>atapromise</b> (for flash ROMs on Promise PDC2026x ATA/RAID controllers)</li> <li><b>it8212</b> (for flash ROMs on ITE IT8212F ATA/RAID controller)</li> <li><b>ft2232_spi</b> (for SPI flash ROMs attached to an FT2232/FT4232H/FT232H family based USB SPI programmer)</li> <li><b>serprog</b> (for flash ROMs attached to a programmer speaking serprog, including some Arduino-based devices)</li> <li><b>buspirate_spi</b> (for SPI flash ROMs attached to a Bus Pirate)</li> <li><b>dediprog</b> (for SPI flash ROMs attached to a Dediprog SF100)</li> <li><b>rayer_spi</b> (for SPI flash ROMs attached to a parallel port by one of various cable types)</li> <li><b>raiden_debug_spi</b> (For Chrome EC based debug tools - SuzyQable, Servo V4, C2D2 &amp; uServo)</li> <li><b>pony_spi</b> (for SPI flash ROMs attached to a SI-Prog serial port bitbanging adapter)</li> <li><b>nicintel_spi</b> (for SPI flash ROMs on Intel Gigabit network cards)</li> <li><b>ogp_spi</b> (for SPI flash ROMs on Open Graphics Project graphics card)</li> <li><b>linux_mtd</b> (for SPI flash ROMs accessible via /dev/mtdX on Linux)</li> <li><b>linux_spi</b> (for SPI flash ROMs accessible via /dev/spidevX.Y on Linux)</li> <li><b>usbblaster_spi</b> (for SPI flash ROMs attached to an Altera USB-Blaster compatible cable)</li> <li><b>nicintel_eeprom</b> (for SPI EEPROMs on Intel Gigabit network cards)</li> <li><b>mstarddc_spi</b> (for SPI flash ROMs accessible through DDC in MSTAR-equipped displays)</li> <li><b>pickit2_spi</b> (for SPI flash ROMs accessible via Microchip PICkit2)</li> <li><b>ch341a_spi</b> (for SPI flash ROMs attached to WCH CH341A)</li> <li><b>ch347_api</b> (for SPI flash ROMs attached to WHC CH347)</li> <li><b>digilent_spi</b> (for SPI flash ROMs attached to iCEblink40 development boards)</li> <li><b>jlink_spi</b> (for SPI flash ROMs attached to SEGGER J-Link and compatible devices)</li> <li><b>ni845x_spi</b> (for SPI flash ROMs attached to National Instruments USB-8451 or USB-8452)</li> <li><b>stlinkv3_spi</b> (for SPI flash ROMs attached to STMicroelectronics STLINK V3 devices)</li> <li><b>realtek_mst_i2c_spi</b> (for SPI flash ROMs attached to Realtek DisplayPort hubs accessible through I2C)</li> <li><b>parade_lspcon</b> (for SPI flash ROMs attached to Parade Technologies LSPCONs (PS175))</li> <li><b>mediatek_i2c_spi</b> (for SPI flash ROMs attached to some Mediatek display devices accessible over I2C)</li> <li><b>dirtyjtag_spi</b> (for SPI flash ROMs attached to DirtyJTAG-compatible devices)</li> <li><b>asm106x</b> (for SPI flash ROMs attached to asm106x PCI SATA controllers)</li> <li><b>spidriver</b> (for SPI flash ROMs attached to an Excamera Labs SPIDriver)</li>
</ul>
<p>Some programmers have optional or mandatory parameters which are described in detail in the <b>PROGRAMMER-SPECIFIC INFORMATION</b> section. Support for some programmers can be disabled at compile time. <b>flashrom -h</b> lists all supported programmers.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-o, --output &lt;logfile&gt;</b></dt> 
<dd>Save the full debug log to <b>&lt;logfile&gt;</b>. If the file already exists, it will be overwritten. This is the recommended way to gather logs from <b>flashrom</b> because they will be verbose even if the on-screen messages are not verbose and don't require output redirection.</dd> 
<dt><b>--progress</b></dt> 
<dd>Show progress percentage of operations on the standard output.</dd> 
<dt><b>--sacrifice-ratio &lt;ratio&gt;</b></dt> 
<dd>Fraction (as a percentage, 0-50) of an erase block that may be erased even if unmodified. Larger values may complete programming faster, but may also hurt chip longevity by erasing cells unnecessarily. <p>Default is 0, S+1 size block only selected if all the S size blocks inside it need to be erased in full. 50 means that if more than a half of the area needs to be erased, a S+1 size block can be selected to cover all the area with one erase. The tradeoff is the speed of programming operation VS the longevity of the chip. Default is longevity.</p> <p>DANGEROUS! It wears your chip faster!</p> </dd> 
<dt><b>-R, --version</b></dt> 
<dd>Show version information and exit.</dd>
</dl><h3>RPMC commands</h3>
<p>This section describes the commands added in JESD260. They are only supported on specific chip models. If the chip is detected correctly but you still get <b>Error: RPMC commands are not supported on this device</b>, try using <b>-c &quot;SFDP-capable chip&quot;</b> for automatic feature detection.</p> <dl> 
<dt><b>--get-rpmc-status</b></dt> 
<dd>Read the extended RPMC status by issuing a OP2 command <p>Example:</p> </dd>
</dl> 
<pre>flashrom -p prog --get-rpmc-status
</pre>
<dl> 
<dt><b>--write-root-key</b></dt> 
<dd>Write new root key from <b>--rpmc-root-key</b> file for <b>--counter-address</b>. <p>Example:</p> </dd>
</dl> 
<pre>flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --write-root-key
</pre>
<dl> 
<dt><b>--update-hmac-key</b></dt> 
<dd>Update the hmac key register for <b>--counter-address</b> with the provided <b>--key-data</b>. Requires valid <b>--rpmc-root-key</b>. <p>Example:</p> </dd>
</dl> 
<pre>flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --key-data &lt;value&gt; --update-hmac-key
</pre>
<dl> 
<dt><b>--increment-counter &lt;current&gt;</b></dt> 
<dd>Increments the counter at <b>--counter-address</b> by one above the <b>&lt;current&gt;</b>. Requires previously updated <b>--key-data</b> and valid <b>--rpmc-root-key</b>. <p>Examples:</p> </dd>
</dl> 
<pre>flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --key-data &lt;value&gt; --increment-counter 12
flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --key-data &lt;value&gt; -w rom.bin --update-hmac-key --increment-counter 25
</pre>
<dl> 
<dt><b>--get-counter</b></dt> 
<dd>Get the current counter value for <b>--counter-address</b>. Requires previously updated <b>--key-data</b> and valid <b>--rpmc-root-key</b>. <p>Examples:</p> </dd>
</dl> 
<pre>flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --key-data &lt;value&gt; --get-counter
flashrom -p prog --rpmc-root-key &lt;keyfile&gt; --counter-address &lt;address&gt; --key-data &lt;value&gt; --update-hmac-key --get-counter
</pre>
<h3>RPMC options</h3> <dl> 
<dt><b>--counter-address &lt;address&gt;</b></dt> 
<dd>Target the counter at <b>&lt;address&gt;</b> for any RPMC operations. Addressing starts at 0. Defaults to 0. <p>Example:</p> </dd>
</dl> 
<pre>flashrom --counter-address 2
</pre>
<dl> 
<dt><b>--rpmc-root-key &lt;keyfile&gt;</b></dt> 
<dd>Use <b>&lt;keyfile&gt;</b> as location of 32-byte root key. <p>Example:</p> </dd>
</dl> 
<pre>flashrom --rpmc-root-key /home/user/some_key.bin
</pre>
<dl> 
<dt><b>--key-data &lt;value&gt;</b></dt> 
<dd>Hexadecimal <b>&lt;value&gt;</b> will be used as 4-byte key data in RPMC operations. Defaults to 0. <p>Example:</p> </dd>
</dl> 
<pre>flashrom --key-data 12abc
</pre>
<h2>PROGRAMMER-SPECIFIC INFORMATION</h2>
<p>Some programmer drivers accept further parameters to set programmer-specific parameters. These parameters are separated from the programmer name by a colon. While some programmers take arguments atfixed positions, other programmers use a key/value interface in which the key and value is separated by an equal sign and different pairs are separated by a comma or a colon.</p> <h3>internal programmer</h3> <dl> 
<dt><b>Board Enables</b></dt> 
<dd>Some mainboards require to run mainboard specific code to enable flash erase and write support (and probe support on old systems with parallel flash). The mainboard brand and model (if it requires specific code) is usually autodetected using one of the following mechanisms: If your system is running coreboot, the mainboard type is determined from the coreboot table. Otherwise, the mainboard is detected by examining the onboard PCI devices and possibly DMI info. If PCI and DMI do not contain information to uniquely identify the mainboard (which is the exception), or if you want to override the detected mainboard model, you can specify the mainboard using the:</dd>
</dl> 
<pre>flashrom -p internal:mainboard=&lt;vendor&gt;:&lt;board&gt;
</pre>
<p>syntax.</p>
<p>See the <b>Known boards</b> or <b>Known laptops</b> section in the output of <b>flashrom -L</b> for a list of boards which require the specification of the board name, if no coreboot table is found.</p>
<p>Some of these board-specific flash enabling functions (called <b>board enables</b> ) in <b>flashrom</b> have not yet been tested. If your mainboard is detected needing an untested board enable function, a warning message is printed and the board enableis not executed, because a wrong board enable function might cause the system to behave erratically, as board enable functions touch the low-level internals of a mainboard. Not executing a board enable function (if one is needed) might cause detection or erasing failure. If your board protects only part of the flash (commonly the top end, called boot block), <b>flashrom</b> might encounter an error only after erasing the unprotected part, so running without the board-enable function might be dangerous for erase and write (which includes erase).</p>
<p>The suggested procedure for a mainboard with untested board specific code is to first try to probe the ROM (just invoke <b>flashrom</b> and check that it detects your flash chip type) without running the board enable code (i.e. without any parameters). If it finds your chip, fine. Otherwise, retry probing your chip with the board-enable code running, using:</p> 
<pre>flashrom -p internal:boardenable=force
</pre>
<p>If your chip is still not detected, the board enable code seems to be broken or the flash chip unsupported. Otherwise, make a backup of your current ROM contents (using <b>-r</b>) and store it to a medium outside of your computer, like a USB drive or a network share. If you needed to run the board enable code already for probing, use it for reading too. If reading succeeds and the contents of the read file look legit you can try to write the new image. You should enable the board enable code in any case now, as it has been written because it is known that writing/erasing without the board enable is going to fail. In any case (success or failure), please report to the <b>flashrom</b> mailing list, see below.</p>
<dl> 
<dt><b>Coreboot</b></dt> 
<dd>On systems running coreboot, <b>flashrom</b> checks whether the desired image matches your mainboard. This needs some special board ID to be present in the image. If <b>flashrom</b> detects that the image you want to write and the current board do not match, it will refuse to write the image unless you specify:</dd>
</dl> 
<pre>flashrom -p internal:boardmismatch=force
</pre>
<dl> 
<dt><b>ITE IT87 Super I/O</b></dt> 
<dd>If your mainboard is manufactured by GIGABYTE and supports DualBIOS it is very likely that it uses an ITE IT87 series Super I/O to switch between the two flash chips. Only one of them can be accessed at a time and you can manually select which one to use with the:</dd>
</dl> 
<pre>flashrom -p internal:dualbiosindex=chip
</pre>
<p>syntax where <b>chip</b> is the index of the chip to use (0 = main, 1 = backup). You can check which one is currently selected by leaving out the <b>chip</b> parameter.</p>
<p>If your mainboard uses an ITE IT87 series Super I/O for LPC&lt;-&gt;SPI flash bus translation, <b>flashrom</b> should autodetect that configuration. If you want to set the I/O base port of the IT87 series SPI controller manually instead of using the value provided by the BIOS, use the:</p> 
<pre>flashrom -p internal:it87spiport=portnum
</pre>
<p>syntax where <b>portnum</b> is the I/O port number (must be a multiple of 8). In the unlikely case <b>flashrom</b> doesn't detect an active IT87 LPC&lt;-&gt;SPI bridge, please send a bug report so we can diagnose the problem.</p>
<dl> 
<dt><b>AMD chipsets</b></dt> 
<dd>Beginning with the SB700 chipset there is an integrated microcontroller (IMC) based on the 8051 embedded in every AMD southbridge. Its firmware resides in the same flash chip as the host's which makes writing to the flash risky if the IMC is active. Flashrom tries to temporarily disable the IMC but even then changing the contents of the flash can have unwanted effects: when the IMC continues (at the latest after a reboot) it will continue executing code from the flash. If the code was removed or changed in an unfortunate way it is unpredictable what the IMC will do. Therefore, if <b>flashrom</b> detects an active IMC it will disable write support unless the user forces it with the:</dd>
</dl> 
<pre>flashrom -p internal:amd_imc_force=yes
</pre>
<p>syntax. The user is responsible for supplying a suitable image or leaving out the IMC region with the help of a layout file. This limitation might be removed in the future when we understand the details better and have received enough feedback from users. Please report the outcome if you had to use this option to write a chip.</p>
<p>An optional <b>spispeed</b> parameter specifies the frequency of the SPI bus where applicable (i.e.SB600 or later with an SPI flash chip directly attached to the chipset). Syntax is:</p> 
<pre>flashrom -p internal:spispeed=frequency
</pre>
<p>where <b>frequency</b> can be <b>'16.5 MHz'</b>, <b>'22 MHz'</b>, <b>'33 MHz'</b>, <b>'66 MHz'</b>, <b>'100 MHZ'</b>, or <b>'800 kHz'</b>. Support of individual frequencies depends on the generation of the chipset:</p> <ul> <li>SB6xx, SB7xx, SP5xxx: from 16.5 MHz up to and including 33 MHz. The default is to use 16.5 MHz and disable Fast Reads.</li> <li>SB8xx, SB9xx, Hudson: from 16.5 MHz up to and including 66 MHz. The default is to use 16.5 MHz and disable Fast Reads.</li> <li>Yangtze (with SPI 100 engine as found in Kabini and Tamesh): all of them. The default is to use the frequency that is currently configured.</li>
</ul>
<p>An optional <b>spireadmode</b> parameter specifies the read mode of the SPI bus where applicable (Bolton or later). Syntax is:</p> 
<pre>flashrom -p internal:spireadmode=mode
</pre>
<p>where <b>mode</b> can be <b>'Normal (up to 33 MHz)'</b>, <b>'Normal (up to 66 MHz)'</b>, <b>'Dual IO (1-1-2)'</b>, <b>'Quad IO (1-1-4)'</b>, <b>'Dual IO (1-2-2)'</b>, <b>'Quad IO (1-4-4)'</b>, or <b>'Fast Read'</b>.</p>
<p>The default is to use the read mode that is currently configured.</p>
<dl> 
<dt><b>Intel chipsets</b></dt> 
<dd>If you have an Intel chipset with an ICH8 or later southbridge with SPI flash attached, and if a valid descriptor was written to it (e.g. by the vendor), the chipset provides an alternative way to access the flash chip(s) named <b>Hardware Sequencing</b>. It is much simpler than the normal access method (called <b>Software Sequencing</b>), but does not allow the software to choose the SPI commands to be sent. You can use the:</dd>
</dl> 
<pre>flashrom -p internal:ich_spi_mode=value
</pre>
<p>syntax where <b>value</b> can be <b>auto</b>, <b>swseq</b> or <b>hwseq</b>. By default (or when setting <b>ich_spi_mode=auto</b>) the module tries to use swseq and only activates hwseq if need be (e.g. if important opcodes are inaccessible due to lockdown; or if more than one flash chip is attached). The other options (swseq, hwseq) select the respective mode (if possible).</p>
<p>ICH8 and later southbridges may also have locked address ranges of different kinds if a valid descriptor was written to it. The flash address space is then partitioned in multiple so called &quot;Flash Regions&quot; containing the host firmware, the ME firmware and so on respectively. The flash descriptor can also specify up to 5 so called <b>Protected Regions</b>, which are freely chosen address ranges independent from the aforementioned <b>Flash Regions</b>. All of them can be write and/or read protected individually.</p>
<p>If you have an Intel chipset with an ICH2 or later southbridge and if you want to set specific IDSEL values for a non-default flash chip or an embedded controller (EC), you can use the:</p> 
<pre>flashrom -p internal:fwh_idsel=value
</pre>
<p>syntax where <b>value</b> is the 48-bit hexadecimal raw value to be written in the IDSEL registers of the Intel southbridge. The upper 32 bits use one hex digit each per 512 kB range between 0xffc00000 and 0xffffffff, and the lower 16 bits use one hex digit each per 1024 kB range between 0xff400000 and 0xff7fffff. The rightmost hex digit corresponds with the lowest address range. All address ranges have a corresponding sister range 4 MB below with identical IDSEL settings. The default value for ICH7 is given in the example below.</p>
<p>Example:</p> 
<pre>flashrom -p internal:fwh_idsel=0x001122334567
</pre>
<dl> 
<dt><b>Laptops</b></dt> 
<dd>Using <b>flashrom</b> on older laptops that don't boot from the SPI bus is dangerous and may easily make your hardware unusable (see also the <b>BUGS</b> section). The embedded controller (EC) in some machines may interact badly with flashing. More information is at Info on laptops and EC. Problems occur when the flash chip is shared between BIOS and EC firmware, and the latter does not expect <b>flashrom</b> to access the chip. While <b>flashrom</b> tries to change the contents of that memory the EC might need to fetch new instructions or data from it and could stop working correctly. Probing for and reading from the chip may also irritate your EC and cause fan failure, backlight failure, sudden poweroff, and other nasty effects. <b>flashrom</b> will attempt to detect if it is running on such a laptop and limit probing to SPI buses. If you want to probe the LPC bus anyway at your own risk, use:</dd>
</dl> 
<pre>flashrom -p internal:laptop=force_I_want_a_brick
</pre>
<p>We will not help you if you force flashing on a laptop because this is a really dumb idea.</p>
<p>You have been warned.</p>
<p>Currently we rely on the chassis type encoded in the DMI/SMBIOS data to detect laptops. Some vendors did not implement those bits correctly or set them to generic and/or dummy values. <b>flashrom</b> will then issue a warning and restrict buses like above. In this case you can use:</p> 
<pre>flashrom -p internal:laptop=this_is_not_a_laptop
</pre>
<p>to tell <b>flashrom</b> (at your own risk) that it is not running on a laptop.</p><h3>dummy programmer</h3>
<p>The dummy programmer operates on a buffer in memory only. It provides a safe and fast way to test various aspects of <b>flashrom</b> and is mainly used in development and while debugging. It is able to emulate some chips to a certain degree (basic identify/read/erase/write operations work).</p>
<p>An optional parameter specifies the bus types it should support. For that you have to use the:</p> 
<pre>flashrom -p dummy:bus=[type[+type[+type]]]
</pre>
<p>syntax where <b>type</b> can be <b>parallel</b>, <b>lpc</b>, <b>fwh</b>, <b>spi</b> in any order. If you specify bus without type, all buses will be disabled. If you do not specify bus, all buses will be enabled.</p>
<p>Example:</p> 
<pre>flashrom -p dummy:bus=lpc+fwh
</pre>
<p>The dummy programmer supports flash chip emulation for automated self-tests without hardware access. If you want to emulate a flash chip, use the:</p> 
<pre>flashrom -p dummy:emulate=chip
</pre>
<p>syntax where <b>chip</b> is one of the following chips (please specify only the chip name, not the vendor):</p> <ul> <li>ST <b>M25P10.RES</b> SPI flash chip (128 kB, RES, page write)</li> <li>SST <b>SST25VF040.REMS</b> SPI flash chip (512 kB, REMS, byte write)</li> <li>SST <b>SST25VF032B</b> SPI flash chip (4096 kB, RDID, AAI write)</li> <li>Macronix <b>MX25L6436</b> SPI flash chip (8192 kB, RDID, SFDP)</li> <li>Winbond <b>W25Q128FV</b> SPI flash chip (16384 kB, RDID)</li> <li>Spansion <b>S25FL128L</b> SPI flash chip (16384 kB, RDID)</li> <li>Dummy vendor <b>VARIABLE_SIZE</b> SPI flash chip (configurable size, page write)</li>
</ul><p>Example:</p> 
<pre>flashrom -p dummy:emulate=SST25VF040.REMS
</pre>
<p>To use <b>VARIABLE_SIZE</b> chip, <b>size</b> must be specified to configure the size of the flash chip as a power of two.</p>
<p>Example:</p> 
<pre>flashrom -p dummy:emulate=VARIABLE_SIZE,size=16777216,image=dummy.bin
</pre>
<dl> 
<dt><b>Persistent images</b></dt> 
<dd>If you use flash chip emulation, flash image persistence is available as well by using the:</dd>
</dl> 
<pre>flashrom -p dummy:emulate=chip,image=image.rom
</pre>
<p>syntax where <b>image.rom</b> is the file where the simulated chip contents are read on <b>flashrom</b> startup and where the chip contents on <b>flashrom</b> shutdown are written to.</p>
<p>Example:</p> 
<pre>flashrom -p dummy:emulate=M25P10.RES,image=dummy.bin
</pre>
<dl> 
<dt><b>SPI write chunk size</b></dt> 
<dd>If you use SPI flash chip emulation for a chip which supports SPI page write with the default opcode, you can set the maximum allowed write chunk size with the:</dd>
</dl> 
<pre>flashrom -p dummy:emulate=chip,spi_write_256_chunksize=size
</pre>
<p>syntax where <b>size</b> is the number of bytes (min.&amp; 1, max.&amp; 256). Example:</p> 
<pre>flashrom -p dummy:emulate=M25P10.RES,spi_write_256_chunksize=5
</pre>
<dl> 
<dt><b>SPI blacklist</b></dt> 
<dd>To simulate a programmer which refuses to send certain SPI commands to the flash chip, you can specify a blacklist of SPI commands with the:</dd>
</dl> 
<pre>flashrom -p dummy:spi_blacklist=commandlist
</pre>
<p>syntax where <b>ommandlist</b> is a list of two-digit hexadecimal representations of SPI commands. If commandlist is e.g. 0302, <b>flashrom</b> will behave as if the SPI controller refuses to run command 0x03 (READ) and command 0x02 (WRITE). commandlist may be up to 512 characters (256 commands) long. Implementation note: <b>flashrom</b> will detect an error during command execution.</p>
<dl> 
<dt><b>SPI ignorelist</b></dt> 
<dd>To simulate a flash chip which ignores (doesn't support) certain SPI commands, you can specify an ignorelist of SPI commands with the:</dd>
</dl> 
<pre>flashrom -p dummy:spi_ignorelist=commandlist
</pre>
<p>syntax where <b>commandlist</b> is a list of two-digit hexadecimal representations of SPI commands. If commandlist is e.g. 0302, the emulated flash chip will ignore command 0x03 (READ) and command 0x02 (WRITE). <b>commandlist</b> may be up to 512 characters (256 commands) long. Implementation note: <b>flashrom</b> won't detect an error during command execution.</p>
<dl> 
<dt><b>SPI status register</b></dt> 
<dd>You can specify the initial content of the chip's status register with the:</dd>
</dl> 
<pre>flashrom -p dummy:spi_status=content&quot;
</pre>
<p>syntax where <b>content</b> is a hexadecimal value of up to 24 bits. For example, <b>0x332211</b> assigns 0x11 to SR1, 0x22 to SR2 and 0x33 to SR3. Shorter value is padded to 24 bits with zeroes on the left. See datasheet for chosen chip for details about the registers content.</p>
<dl> 
<dt><b>Write protection</b></dt> 
<dd>Chips with emulated WP: <b>W25Q128FV</b>, <b>S25FL128L</b>. <p>You can simulate state of hardware protection pin (WP) with the:</p> </dd>
</dl> 
<pre>flashrom -p dummy:hwwp=state
</pre>
<p>syntax where <b>state</b> is <b>yes</b> or <b>no</b> (default value). <b>yes</b> means active state of the pin implies that chip is write-protected (on real hardware the pin is usually negated, but not here).</p>
<dl> 
<dt><b>Frequency</b></dt> 
<dd>Frequency can be specified in <b>Hz</b> (default), <b>KHz</b>, or <b>MHz</b> (not case sensitive). If <b>freq</b> parameter is passed in from command line, commands will delay for certain time before returning, so that to emulate the requested frequency. <p>Valid range is [1Hz, 8000Mhz] and there is no delay by default.</p> <p>The delay of an SPI command is proportional to the number of bits send over SPI bus in both directions and is calculated based on the assumption that we transfer at 1 bit/Hz:</p> </dd>
</dl> 
<pre>flashrom -p dummy:emulate=W25Q128FV,freq=64mhz
</pre>
<h3>nic3com, nicrealtek, nicnatsemi, nicintel, nicintel_eeprom, nicintel_spi, gfxnvidia, ogp_spi, drkaiser, satasii, satamv, atahpt, atavia, atapromise, it8212 programmers</h3>
<p>These programmers have an option to specify the PCI address of the card your want to use, which must be specified if more than one card supported by the selected programmer is installed in your system. The syntax is:</p> 
<pre>flashrom -p xxxx:pci=bb:dd.f
</pre>
<p>where <b>xxxx</b> is the name of the programmer, <b>bb</b> is the PCI bus number, <b>dd</b> is the PCI device number, and <b>b</b> is the PCI function number of the desired device. Example:</p> 
<pre>flashrom -p nic3com:pci=05:04.0
</pre>
<p>Some of these programmers have more info below.</p> <h3>atavia programmer</h3>
<p>The VT6421A is a PATA/SATA PCI controller that can be found on various cheap PCI cards. Currently there is a datasheet &lt;http://spacehopper.org/mirrors/ftp.vtbridge.org/Docs/Storage/DS_VT6421A_100_CCPL.PDF&gt;.</p>
<p>There exists a patch for flashrom that makes it possible to access the attached flash chip, but it has problems with some cards. They seem to need an offset added to the chip address for unknown reasons.</p>
<p>Due to the mysterious address handling of the VIA VT6421A controller the user can specify an offset with the:</p> 
<pre>flashrom -p atavia:offset=addr
</pre>
<p>syntax where <b>addr</b> will be interpreted as usual (leading 0x (0) for hexadecimal (octal) values, or else decimal).</p>
<p>Cards found in the wild:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Vendor</td> <td style="border-right-style: solid;">Model</td> <td style="border-right-style: solid;">rev.</td> <td style="border-right-style: solid;">country</td> <td style="border-right-style: solid;">lot code</td> <td style="border-right-style: solid;">Chip</td> <td style="border-right-style: solid;">Size [B]</td> <td style="border-right-style: solid;">Offset</td> <td>lspci</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">W39V040BPZ</td> <td style="border-right-style: solid;">512k</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Eminent</td> <td style="border-right-style: solid;">EM2001</td> <td style="border-right-style: solid;">0910CD</td> <td style="border-right-style: solid;">Taiwan</td> <td style="border-right-style: solid;">2IA0022481</td> <td style="border-right-style: solid;">SST49LF020A</td> <td style="border-right-style: solid;">256k</td> <td style="border-right-style: solid;">0xfff00000</td> <td>[2]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">&quot;SATA CONNECT&quot;</td> <td style="border-right-style: solid;">&quot;High speed 2/4-port Serial ATA card&quot;</td> <td style="border-right-style: solid;">0901CD</td> <td style="border-right-style: solid;">Taiwan</td> <td style="border-right-style: solid;">2IA0022471</td> <td style="border-right-style: solid;">Pm49FL004</td> <td style="border-right-style: solid;">512k</td> <td style="border-right-style: solid;">0xfff80000 = 0xffffffff - size + 1 (aka phys_addr)</td> <td>[3]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Gembird</td> <td style="border-right-style: solid;">SATA-3</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">W39V040C</td> <td style="border-right-style: solid;">512k</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">HZ-006</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Pm39LV512</td> <td style="border-right-style: solid;">64k</td> <td style="border-right-style: solid;"></td> <td>[4]</td> </tr>
</table> <ul> <li>[2] &lt;http://paste.flashrom.org/view.php?id=1369&gt;</li> <li>[3] &lt;http://www.flashrom.org/pipermail/flashrom/2012-September/009992.html&gt;</li> <li>[4] &lt;http://www.flashrom.org/pipermail/flashrom/2012-December/010318.html&gt;</li>
</ul><p>The revision consists of two characters that are printed below the &quot;VT6421A&quot; string on the chip prefixed by 4 numbers that encode the production year and week. The country is noted right of the revision.</p> <h3>atapromise programmer</h3>
<p>This programmer is currently limited to 32 kB, regardless of the actual size of the flash chip. This stems from the fact that, on the tested device (a Promise Ultra100), not all of the chip's address lines were actually connected. You may use this programmer to flash firmware updates, since these are only 16 kB in size (padding to 32 kB is required).</p> <h3>nic3com programmer</h3>
<p>flashrom supports some 3Com network cards to reflash the (parallel) flash attached to these cards, but it is also possible to use these cards to reflash other chips which fit in there electrically. Please note that the small number of address lines connected to the chip may make accessing large chips impossible. The maximum supported chip size is 128KB.</p> <h3>nicintel_spi programmer</h3>
<p>Programmer for SPI flash ROMs on Intel Gigabit network cards. Tested on 32-bit hardware/PCI only.</p> <h3>nicintel_eeprom programmer</h3>
<p>This is the first programmer module in <b>flashrom</b> that does not provide access to NOR flash chips but EEPROMs mounted on gigabit Ethernet cards based on Intel's 82580 NIC. Because EEPROMs normally do not announce their size nor allow themselves to be identified, the controller relies on correct size values written to predefined addresses within the chip. <b>Flashrom</b> follows this scheme but assumes the minimum size of 16 kB (128 kb) if an unprogrammed EEPROM/card is detected. Intel specifies following EEPROMs to be compatible: Atmel AT25128, AT25256, Micron (ST) M95128, M95256 and OnSemi (Catalyst) CAT25CS128.</p> <h3>gfxnvidia programmer</h3>
<p>Flashrom supports some Nvidia graphic cards to reflash the (parallel) flash attached to these cards, but it is also possible to use these cards to reflash other chips which fit in there electrically.</p> <h3>satasii programmer</h3>
<p>Flashrom supports some SiI ATA/SATA controllers to reflash the flash attached to these controller cards, but it is also possible to use these cards to reflash other chips which fit in there electrically. Please note that the small number of address lines connected to the chip may make accessing large chips impossible.</p> <h3>ft2232_spi programmer</h3>
<p>This module supports various programmers based on FTDI FT2232/FT4232H/FT232H chips including the DLP Design DLP-USB1232H, openbiosprog-spi, Amontec JTAGkey/JTAGkey-tiny/JTAGkey-2, Dangerous Prototypes Bus Blaster, Olimex ARM-USB-TINY/-H, Olimex ARM-USB-OCD/-H, OpenMoko Neo1973 Debug board (V2+), TIAO/DIYGADGET USB Multi-Protocol Adapter (TUMPA), TUMPA Lite, GOEPEL PicoTAP, Google Servo v1/v2, Tin Can Tools Flyswatter/Flyswatter 2 and Kristech KT-LINK.</p>
<p>An optional parameter specifies the controller type, channel/interface/port it should support. For that you have to use the:</p> 
<pre>flashrom \-p ft2232_spi:type=model,port=interface
</pre>
<p>syntax where <b>model</b> can be <b>2232H</b>, <b>4232H</b>, <b>232H</b>, <b>jtagkey</b>, <b>busblaster</b>, <b>openmoko</b>, <b>arm-usb-tiny</b>, <b>arm-usb-tiny-h</b>, <b>arm-usb-ocd</b>, <b>arm-usb-ocd-h</b>, <b>tumpa</b>, <b>tumpalite</b>, <b>picotap</b>, <b>google-servo,</b> <b>``google-servo-v2</b>, <b>google-servo-v2-legacy</b> or <b>kt-link</b>. <b>interface</b> can be <b>A</b>, <b>B</b>, <b>C</b>, or <b>D</b>. The default model is <b>4232H</b>, the default interface is <b>A</b> and GPIO is not used by default.</p>
<p>If there is more than one ft2232_spi-compatible device connected, you can select which one should be used by specifying its serial number with the:</p> 
<pre>flashrom -p ft2232_spi:serial=number
</pre>
<p>syntax where <b>number</b> is the serial number of the device (which can be found for example in the output of lsusb -v).</p>
<p>All models supported by the <b>ft2232_spi</b> driver can configure the SPI clock rate by setting a divisor. The expressible divisors are all <b>even</b> numbers between 2 and 2^17 (=131072) resulting in SPI clock frequencies of 6 MHz down to about 92 Hz for 12 MHz inputs (non-H chips) and 30 MHz down to about 458 Hz for 60 MHz inputs ('H' chips). The default divisor is set to 2, but you can use another one by specifying the optional <b>divisor</b> parameter with the:</p> 
<pre>flashrom -p ft2232_spi:divisor=div
</pre>
<p>syntax. Using the parameter <b>csgpiol</b> (DEPRECATED - use <b>gpiol</b> instead) an additional CS# pin can be chosen, where the value can be a number between 0 and 3, denoting GPIOL0-GPIOL3 correspondingly. Example:</p> 
<pre>flashrom -p ft2232_spi:csgpiol=3
</pre>
<p>The parameter <b>gpiolX=[HLC]</b> allows use of the GPIOL pins either as generic gpios with a fixed value during flashing or as additional CS# signal, where <b>X</b> can be a number between 0 and 3, denoting GPIOL0-GPIOL3 correspondingly. The parameter may be specified multiple times, one time per GPIOL pin. Valid values are <b>H</b>, <b>L</b> and <b>C</b>:</p> <ul> <li><b>H</b> - Set GPIOL output high</li> <li><b>L</b> - Set GPIOL output low</li> <li><b>C</b> - Use GPIOL as additional CS# output</li>
</ul><p>Example:</p> 
<pre>flashrom -p ft2232_spi:gpiol0=H
</pre>
<p><b>Note</b> that not all GPIOL pins are freely usable with all programmers as some have special functionality.</p> <h3>serprog programmer</h3>
<p>This module supports all programmers speaking the serprog protocol. This includes some Arduino-based devices as well as various programmers by Urja Rannikko, Juhana Helovuo, Stefan Tauner, Chi Zhang and many others.</p>
<p>A mandatory parameter specifies either a serial device (and baud rate) or an IP/port combination for communicating with the programmer. The device/baud combination has to start with <b>dev=</b> and separate the optional baud rate with a colon. For example:</p> 
<pre>flashrom -p serprog:dev=/dev/ttyS0:115200
</pre>
<p>If no baud rate is given the default values by the operating system/hardware will be used. For IP connections you have to use the:</p> 
<pre>flashrom -p serprog:ip=ipaddr:port
</pre>
<p>syntax. In case the device supports it, you can set the SPI clock frequency with the optional <b>spispeed</b> parameter. The frequency is parsed as hertz, unless an <b>M</b>, or <b>k</b> suffix is given, then megahertz or kilohertz are used respectively. Example that sets the frequency to 2 MHz:</p> 
<pre>flashrom -p serprog:dev=/dev/device:baud,spispeed=2M
</pre>
<p>Optional <b>cs</b> parameter can be used to switch which chip select number is used. This allows connecting multiple chips at once and selecting which one to flash by software means (rather than rewiring):</p> 
<pre>flashrom -p serprog:dev=/dev/device:baud,cs=0
</pre>
<p>The particular programmer implementation needs to support this feature, for it to work. If the requested chip select isn't available, flashrom will fail safely.</p>
<p>More information about serprog is available in this document: Serial Flasher Protocol Specification.</p> <h3>buspirate_spi programmer</h3>
<p>A required <b>dev</b> parameter specifies the Bus Pirate device node and an optional <b>spispeed</b> parameter specifies the frequency of the SPI bus. The parameter delimiter is a comma. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:dev=/dev/device,spispeed=frequency
</pre>
<p>where <b>frequency</b> can be <b>30k</b>, <b>125k</b>, <b>250k</b>, <b>1M</b>, <b>2M</b>, <b>2.6M</b>, <b>4M</b> or <b>8M</b> (in Hz). The default is the maximum frequency of 8 MHz.</p>
<p>The baud rate for communication between the host and the Bus Pirate can be specified with the optional <b>serialspeed</b> parameter. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:serialspeed=baud
</pre>
<p>where <b>baud</b> can be <b>115200</b>, <b>230400</b>, <b>250000</b> or <b>2000000</b> (<b>2M</b>). The default is <b>2M</b> baud for Bus Pirate hardware version 3.0 and greater, and 115200 otherwise.</p>
<p>An optional pullups parameter specifies the use of the Bus Pirate internal pull-up resistors. This may be needed if you are working with a flash ROM chip that you have physically removed from the board. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:pullups=state
</pre>
<p>where <b>state</b> can be <b>on</b> or <b>off</b>. More information about the Bus Pirate pull-up resistors and their purpose is available in a guide by dangerousprototypes &lt;http://dangerousprototypes.com/docs/Practical_guide_to_Bus_Pirate_pull-up_resistors&gt;.</p>
<p>When working with low-voltage chips, the internal 10k pull-ups of the Bus Pirate might be too high. In such cases, it's necessary to create an external pull-up using lower-value resistors.</p>
<p>For this, you can use the <b>hiz</b> parameter. This way, the Bus Pirate will operate as an open drain. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:hiz=state
</pre>
<p>where <b>state</b> can be <b>on</b> or <b>off</b>.</p>
<p>The state of the Bus Pirate power supply pins is controllable through an optional <b>psus</b> parameter. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:psus=state
</pre>
<p>where <b>state</b> can be <b>on</b> or <b>off</b>. This allows the bus pirate to power the ROM chip directly. This may also be used to provide the required pullup voltage (when using the <b>pullups</b> option), by connecting the Bus Pirate's Vpu input to the appropriate Vcc pin.</p>
<p>An optional aux parameter specifies the state of the Bus Pirate auxiliary pin. This may be used to drive the auxiliary pin high or low before a transfer. Syntax is:</p> 
<pre>flashrom -p buspirate_spi:aux=state
</pre>
<p>where <b>state</b> can be <b>high</b> or <b>low</b>. The default <b>state</b> is <b>high</b>.</p> <h3>pickit2_spi programmer</h3>
<p>An optional <b>voltage</b> parameter specifies the voltage the PICkit2 should use. The default unit is Volt if no unit is specified. You can use <b>mV</b>, <b>millivolt</b>, <b>V</b> or <b>Volt</b> as unit specifier. Syntax is:</p> 
<pre>flashrom \-p pickit2_spi:voltage=value
</pre>
<p>where <b>value</b> can be <b>0V</b>, <b>1.8V</b>, <b>2.5V</b>, <b>3.5V</b> or the equivalent in mV.</p>
<p>An optional <b>spispeed</b> parameter specifies the frequency of the SPI bus. Syntax is:</p> 
<pre>flashrom -p pickit2_spi:spispeed=frequency
</pre>
<p>where <b>frequency</b> can be <b>250k</b>, <b>333k</b>, <b>500k</b> or <b>1M</b> (in Hz). The default is a frequency of 1 MHz.</p> <h3>dediprog programmer</h3>
<p>An optional <b>voltage</b> parameter specifies the voltage the Dediprog should use. The default unit is Volt if no unit is specified. You can use <b>mV</b>, <b>milliVolt</b>, <b>V</b> or <b>Volt</b> as unit specifier. Syntax is:</p> 
<pre>flashrom -p dediprog:voltage=value
</pre>
<p>where <b>value</b> can be <b>0V</b>, <b>1.8V</b>, <b>2.5V</b>, <b>3.5V</b> or the equivalent in mV.</p>
<p>An optional <b>device</b> parameter specifies which of multiple connected Dediprog devices should be used. Please be aware that the order depends on libusb's usb_get_busses() function and that the numbering starts at 0. Usage example to select the second device:</p> 
<pre>flashrom -p dediprog:device=1
</pre>
<p>An optional <b>spispeed</b> parameter specifies the frequency of the SPI bus. The firmware on the device needs to be 5.0.0 or newer. Syntax is:</p> 
<pre>flashrom -p dediprog:spispeed=frequency
</pre>
<p>where <b>frequency</b> can be <b>375k</b>, <b>750k</b>, <b>1.5M</b>, <b>2.18M</b>, <b>3M</b>, <b>8M</b>, <b>12M</b> or <b>24M</b> (in Hz). The default is a frequency of 12 MHz.</p>
<p>An optional <b>target</b> parameter specifies which target chip should be used. Syntax is:</p> 
<pre>flashrom -p dediprog:target=value
</pre>
<p>where <b>value</b> can be <b>1</b> or <b>2</b> to select target chip 1 or 2 respectively. The default is target chip 1.</p> <h3>rayer_spi programmer</h3>
<p>The default I/O base address used for the parallel port is 0x378 and you can use the optional <b>iobase</b> parameter to specify an alternate base I/O address with the:</p> 
<pre>flashrom -p rayer_spi:iobase=baseaddr
</pre>
<p>syntax where <b>baseaddr</b> is base I/O port address of the parallel port, which must be a multiple of four. Make sure to not forget the &quot;0x&quot; prefix for hexadecimal port addresses.</p>
<p>The default cable type is the RayeR cable. You can use the optional <b>type</b> parameter to specify the cable type with the:</p> 
<pre>flashrom -p rayer_spi:type=model
</pre>
<p>syntax where <b>model</b> can be <b>rayer</b> for the RayeR cable, <b>byteblastermv</b> for the Altera ByteBlasterMV, <b>stk200</b> for the Atmel, <b>STK200/300</b>, <b>wiggler</b> for the Macraigor Wiggler, <b>xilinx</b> for the Xilinx Parallel Cable III (DLC 5), or <b>spi_tt</b> for SPI Tiny Tools-compatible hardware.</p>
<p>More information about the RayeR hardware is available at RayeR's website &lt;http://rayer.g6.cz/elektro/spipgm.htm&gt;. The Altera ByteBlasterMV datasheet can be obtained from Altera &lt;http://www.altera.co.jp/literature/ds/dsbytemv.pdf&gt;. For more information about the Macraigor Wiggler see their company homepage &lt;http://www.macraigor.com/wiggler.htm&gt;. The schematic of the Xilinx DLC 5 was published in a Xilinx guide &lt;http://www.xilinx.com/support/documentation/user_guides/xtp029.pdf&gt;.</p> <h3>raiden_debug_spi programmer</h3>
<p>Some devices such as the GSC knows how it is wired to AP and EC flash chips, and can be told which specific device to talk to using the <b>target</b> parameter:</p> 
<pre>flashrom -p raiden_debug_spi:target={ap,ec}
</pre>
<p>Other devices such as Servo Micro and HyperDebug are generic, and do not know how they are wired, the caller is responsible for first configure the appropriate MUXes or buffers, and then tell the debugger which port to use (Servo Micro has just one SPI port, HyperDebug is the first of this kind to have multiple):</p> 
<pre>flashrom -p raiden_debug_spi:target=N
</pre>
<p>where <b>N</b> is an non-negative integer (default <b>0</b>).</p>
<p>The default is to use the first available servo. You can use the optional <b>serial</b> parameter to specify the servo USB device serial number to use specifically with:</p> 
<pre>flashrom -p raiden_debug_spi:serial=XXX
</pre>
<p>The servo device serial number can be found via <b>lsusb</b>. Raiden will poll the <b>ap</b> target waiting for the system power to settle on the AP and EC flash devices.</p>
<p>The optional <b>custom_rst=true</b> parameter alters the behavior of the reset process:</p> 
<pre>flashrom -p raiden_debug_spi:custom_rst=&lt;true|false&gt;
</pre>
<p>syntax, where:</p>
<p><b>custom_rst=false</b> is the implicit default timeout of 3ms</p>
<p>and <b>custom_rst=true</b> set <b>RAIDEN_DEBUG_SPI_REQ_ENABLE_AP_CUSTOM</b> instead of <b>RAIDEN_DEBUG_SPI_REQ_ENABLE_AP</b>. This custom reset will modify the timeout from 3ms to 10ms and will not set <b>EC_RST_L</b>, meaning neither the EC nor the AP will be reset. With this setting, it's the user's responsibility to manage the reset signal manually or by configuring the GPIO. Failure to handle the reset signal appropriately will likely result in flashing errors.</p>
<p>More information about the ChromiumOS servo hardware is available at servos website &lt;https://chromium.googlesource.com/chromiumos/third_party/hdctools/+/HEAD/docs/servo_v4.md&gt;.</p> <h3>pony_spi programmer</h3>
<p>The serial port (like /dev/ttyS0, /dev/ttyUSB0 on Linux or COM3 on windows) is specified using the mandatory <b>dev</b> parameter. The adapter type is selectable between SI-Prog (used for SPI devices with PonyProg 2000) or a custom made serial bitbanging programmer named &quot;serbang&quot;. The optional <b>type</b> parameter accepts the values <b>si_prog</b> (default) or <b>serbang</b>.</p>
<p>Information about the SI-Prog adapter can be found at its website &lt;http://www.lancos.com/siprogsch.html&gt;.</p>
<p>An example call to <b>flashrom</b> is:</p> 
<pre>flashrom -p pony_spi:dev=/dev/ttyS0,type=serbang
</pre>
<p>Please note that while USB-to-serial adapters work under certain circumstances, this slows down operation considerably.</p> <h3>ogp_spi programmer</h3>
<p>The flash ROM chip to access must be specified with the <b>rom</b> parameter:</p> 
<pre>flashrom -p ogp_spi:rom=name
</pre>
<p>Where <b>name</b> is either <b>cprom</b> or <b>s3</b> for the configuration ROM and <b>bprom</b> or <b>bios</b> for the BIOS ROM. If more than one card supported by the <b>ogp_spi</b> programmer is installed in your system, you have to specify the PCI address of the card you want to use with the <b>pci=</b> parameter as explained in the <b>nic3com</b> et al. section above.</p> <h3>linux_mtd programmer</h3>
<p>You may specify the MTD device to use with the:</p> 
<pre>flashrom -p linux_mtd:dev=/dev/mtdX
</pre>
<p>syntax where <b>/dev/mtdX</b> is the Linux device node for your MTD device. If left unspecified the first MTD device found (e.g. /dev/mtd0) will be used by default.</p>
<p>Please note that the linux_mtd driver only works on Linux.</p> <h3>linux_spi programmer</h3>
<p>You have to specify the SPI controller to use with the:</p> 
<pre>flashrom -p linux_spi:dev=/dev/spidevX.Y
</pre>
<p>syntax where <b>/dev/spidevX.Y</b> is the Linux device node for your SPI controller.</p>
<p>In case the device supports it, you can set the SPI clock frequency with the optional <b>spispeed</b> parameter. The frequency is parsed as kilohertz. Example that sets the frequency to 8 MHz:</p> 
<pre>flashrom -p linux_spi:dev=/dev/spidevX.Y,spispeed=8000
</pre>
<p>Please note that the linux_spi driver only works on Linux.</p> <h3>mstarddc_spi programmer</h3>
<p>The Display Data Channel (DDC) is an I2C bus present on VGA and DVI connectors, that allows exchanging information between a computer and attached displays. Its most common uses are getting display capabilities through EDID (at I2C address 0x50) and sending commands to the display using the DDC/CI protocol (at address 0x37). On displays driven by MSTAR SoCs, it is also possible to access the SoC firmware flash (connected to the Soc through another SPI bus) using an In-System Programming (ISP) port, usually at address 0x49. This <b>flashrom</b> module allows the latter via Linux's I2C driver.</p>
<p><b>IMPORTANT:</b> Before using this programmer, the display <b>MUST</b> be in standby mode, and only connected to the computer that will run <b>flashrom</b> using a VGA cable, to an inactive VGA output. It absolutely <b>MUST NOT</b> be used as a display during the procedure!</p>
<p>You have to specify the DDC/I2C controller and I2C address to use with the:</p> 
<pre>flashrom -p mstarddc_spi:dev=/dev/i2c-X:YY
</pre>
<p>syntax where <b>/dev/i2c-X</b> is the Linux device node for your I2C controller connected to the display's DDC channel, and <b>YY</b> is the (hexadecimal) address of the MSTAR ISP port (address 0x49 is usually used). Example that uses I2C controller /dev/i2c-1 and address 0x49:</p> 
<pre>flashrom -p mstarddc_spi:dev=/dev/i2c-1:49
</pre>
<p>It is also possible to inhibit the reset command that is normally sent to the display once the <b>flashrom</b> operation is completed using the optional <b>noreset</b> parameter. A value of 1 prevents <b>flashrom</b> from sending the reset command. Example that does not reset the display at the end of the operation:</p> 
<pre>flashrom -p mstarddc_spi:dev=/dev/i2c-1:49,noreset=1
</pre>
<p>Please note that sending the reset command is also inhibited if an error occurred during the operation. To send the reset command afterwards, you can simply run <b>flashrom</b> once more, in chip probe mode (not specifying an operation), without the <b>noreset</b> parameter, once the flash read/write operation you intended to perform has completed successfully.</p>
<p>Please also note that the mstarddc_spi driver only works on Linux.</p> <h3>ch341a_spi programmer</h3>
<p>The WCH CH341A programmer does not support any parameters currently. SPI frequency is fixed at 2 MHz, and CS0 is used as per the device.</p> <h3>ch347_spi programmer</h3>
<p>An optional <b>spispeed</b> parameter could be used to specify the SPI speed. This parameter is available for the CH347T and CH347F device. The default SPI speed is 15MHz if no value is specified. Syntax is:</p> 
<pre>flashrom -p ch347_spi:spispeed=value
</pre>
<p>where <b>value</b> can be <b>60M</b>, <b>30M</b>, <b>15M</b>, <b>7.5M</b>, <b>3.75M</b>, <b>1.875M</b>, <b>937.5K</b>, <b>468.75K</b>.</p> <h3>ni845x_spi programmer</h3>
<p>An optional <b>voltage</b> parameter could be used to specify the IO voltage. This parameter is available for the NI USB-8452 device. The default unit is Volt if no unit is specified. You can use <b>mV</b>, <b>milliVolt</b>, <b>V</b> or <b>Volt</b> as unit specifier. Syntax is:</p> 
<pre>flashrom -p ni845x_spi:voltage=value
</pre>
<p>where <b>value</b> can be <b>1.2V</b>, <b>1.5V</b>, <b>1.8V</b>, <b>2.5V</b>, <b>3.3V</b> or the equivalent in mV.</p>
<p>In the case if none of the programmer's supported IO voltage is within the supported voltage range of the detected flash chip the <b>flashrom</b> will abort the operation (to prevent damaging the flash chip). You can override this behaviour by passing <b>yes</b> to the <b>ignore_io_voltage_limits</b> parameter (for e.g. if you are using an external voltage translator circuit). Syntax is:</p> 
<pre>flashrom -p ni845x_spi:ignore_io_voltage_limits=yes
</pre>
<p>You can use the <b>serial</b> parameter to explicitly specify which connected NI USB-845x device should be used. You should use your device's 7 digit hexadecimal serial number. Usage example to select the device with 1230A12 serial number:</p> 
<pre>flashrom -p ni845x_spi:serial=1230A12
</pre>
<p>An optional <b>spispeed</b> parameter specifies the frequency of the SPI bus. Syntax is:</p> 
<pre>flashrom -p ni845x_spi:spispeed=frequency
</pre>
<p>where <b>frequency</b> should a number corresponding to the desired frequency in kHz. The maximum <b>frequency</b> is 12 MHz (12000 kHz) for the USB-8451 and 50 MHz (50000 kHz) for the USB-8452. The default is a frequency of 1 MHz (1000 kHz).</p>
<p>An optional <b>cs</b> parameter specifies which target chip select line should be used. Syntax is:</p> 
<pre>flashrom -p ni845x_spi:csnumber=value
</pre>
<p>where <b>value</b> should be between <b>0</b> and <b>7</b>. By default the CS0 is used.</p> <h3>digilent_spi programmer</h3>
<p>An optional <b>spispeed</b> parameter specifies the frequency of the SPI bus. Syntax is:</p> 
<pre>flashrom -p digilent_spi:spispeed=frequency
</pre>
<p>where <b>frequency</b> can be <b>62.5k</b>, <b>125k</b>, <b>250k</b>, <b>500k</b>, <b>1M</b>, <b>2M</b> or <b>4M</b> (in Hz). The default is a frequency of 4 MHz.</p> <h3>dirtyjtag_spi programmer</h3>
<p>An optional <b>freq</b> parameter specifies the frequency of the SPI bus. Syntax is:</p> 
<pre>flashrom -p dirtyjtag_spi:spispeed=frequency
</pre>
<p>where <b>spispeed</b> can be any value in hertz, kilohertz or megahertz supported by the programmer. The default is a frequency of 100 KHz.</p> <h3>jlink_spi programmer</h3>
<p>This module supports SEGGER J-Link and compatible devices.</p>
<p>The <b>MOSI</b> signal of the flash chip must be attached to <b>TDI</b> pin of the programmer, <b>MISO</b> to <b>TDO</b> and <b>SCK</b> to <b>TCK</b>. The chip select (<b>CS</b>) signal of the flash chip can be attached to different pins of the programmer which can be selected with the:</p> 
<pre>flashrom -p jlink_spi:cs=pin
</pre>
<p>syntax where <b>pin</b> can be either <b>TRST</b>, <b>RESET</b> or <b>TMS</b>. The default pin for chip select is <b>RESET</b>. Note that, when using <b>RESET</b>, it is normal that the indicator LED blinks orange or red.</p>
<p>Additionally, the <b>Tref</b> pin of the programmer must be attached to the logic level of the flash chip. The programmer measures the voltage on this pin and generates the reference voltage for its input comparators and adapts its output voltages to it.</p>
<p>Pinout for devices with 20-pin JTAG connector:</p> 
<pre>  +-------+
  |  1  2 |     1: VTref     2:
  |  3  4 |     3: TRST      4: GND
  |  5  6 |     5: TDI       6: GND
+-+  7  8 |     7: TMS       8: GND
|    9 10 |     9: TCK      10: GND
|   11 12 |    11:          12: GND
+-+ 13 14 |    13: TDO      14:
  | 15 16 |    15: RESET    16:
  | 17 18 |    17:          18:
  | 19 20 |    19: PWR_5V   20:
  +-------+
</pre>
<p>If there is more than one compatible device connected, you can select which one should be used by specifying its serial number with the:</p> 
<pre>flashrom -p jlink_spi:serial=number
</pre>
<p>syntax where <b>number</b> is the serial number of the device (which can be found for example in the output of <b>lsusb -v</b>).</p>
<p>The SPI speed can be selected by using the:</p> 
<pre>flashrom -p jlink_spi:spispeed=frequency
</pre>
<p>syntax where <b>frequency</b> is the SPI clock frequency in kHz. The maximum speed depends on the device in use.</p>
<p>The <b>power=on</b> option can be used to activate the 5 V power supply (PWR_5V) of the J-Link during a flash operation.</p> <h3>stlinkv3_spi programmer</h3>
<p>This module supports SPI flash programming through the STMicroelectronics STLINK V3 programmer/debugger's SPI bridge interface:</p> 
<pre>flashrom -p stlinkv3_spi
</pre>
<p>If there is more than one compatible device connected, you can select which one should be used by specifying its serial number with the:</p> 
<pre>flashrom -p stlinkv3_spi:serial=number
</pre>
<p>syntax where <b>number</b> is the serial number of the device (which can be found for example in the output of <b>lsusb -v</b>).</p>
<p>The SPI speed can be selected by using the:</p> 
<pre>flashrom -p stlinkv3_spi:spispeed=frequency
</pre>
<p>syntax where <b>frequency</b> is the SPI clock frequency in kHz. If the passed frequency is not supported by the adapter the nearest lower supported frequency will be used.</p> <h3>realtek_mst_i2c_spi, parade_lspcon and mediatek_i2c_spi programmers</h3>
<p>These programmers tunnel SPI commands through I2C-connected devices. The I2C bus over which communication occurs must be specified either by device path with the <b>devpath</b> option:</p> 
<pre>flashrom -p realtek_mst_i2c_spi:devpath=/dev/i2c-8
</pre>
<p>or by a bus number with the <b>bus</b> option, which implies a device path like <b>/dev/i2c-N</b> where <b>N</b> is the specified bus number:</p> 
<pre>flashrom -p parade_lspcon:bus=8
</pre>
<h3>realtek_mst_i2c_spi programmer</h3>
<p>This programmer supports SPI flash programming for chips attached to Realtek DisplayPort MST hubs, themselves accessed through I2C (tunneling SPI flash commands through the MST hub's I2C connection with the host).</p> <h3>In-system programming (ISP) mode</h3>
<p>The <b>reset_mcu</b> and <b>enter_isp</b> options provide control over device mode changes, where each can be set to <b>0</b> or <b>1</b> to enable or disable the corresponding mode transition.</p>
<p><b>enter_isp</b> defaults to <b>1</b>, and if enabled will issue commands to the MST hub when beginning operation to put it into ISP mode.</p>
<p><b>reset_mcu</b> defaults to <b>0</b>, and if enabled will issue a reset command to the MST hub on programming completion, causing it to exit ISP mode and to reload its own firmware from flash.</p>
<p><b>allow_brick</b> defaults to <b>no</b>, however must be set explicitly to <b>yes</b> to allow the driver to run if you are sure you have a MST chip.</p>
<p>The hub must be in ISP mode for SPI flash access to be possible, so it is usually only useful to disable <b>enter_isp</b> if an earlier invocation avoided resetting it on completion. For instance, to erase the flash and rewrite it with the contents of a file without resetting in between (which could render it nonfunctional if attempting to load firmware from a blank flash):</p> 
<pre>flashrom -p realtek_mst_i2c_spi:bus=0,enter_isp=1,reset_mcu=0 -E
flashrom -p realtek_mst_i2c_spi:bus=0,enter_isp=0,reset_mcu=1 -w new.bin
</pre>
<h3>parade_lspcon programmer</h3>
<p>This programmer supports SPI flash programming for chips attached to Parade Technologies DisplayPort-to-HDMI level shifter/protocol converters (LSPCONs), e.g. the PS175. Communication to the SPI flash is tunneled through the LSPCON over I2C.</p> <h3>mediatek_i2c_spi programmer</h3>
<p>This programmer supports SPI flash programming for chips attached to some Mediatek display controllers, themselves accessed through I2C (tunneling SPI flash commands through an I2C connection with the host).</p>
<p>The programmer is designed to support the TSUMOP82JUQ integrated display driver and scaler as used in the Google Meet Series One Desk 27 (which runs a version of ChromeOS and uses <b>flashrom</b> in its <b>tsum-scaler-updater</b> scripts that ship with the OS). Other chips may use compatible protocols but have not been tested with this programmer, and external chip IOs may need to be controlled through other non- <b>flashrom</b> means to configure the chip in order for it to operate as expected.</p>
<p><b>devpath</b> and <b>bus</b> options select the I2C bus to use, as described previously. <b>allow_brick</b> defaults to <b>no</b>, and must explicitly be set to <b>yes</b> in order for the programmer to operate. This is required because there is no mechanism in the driver to positively identify that a given I2C bus is actually connected to a supported device.</p> <h3>spidriver programmer</h3>
<p>This is a SPI hardware interface with a display (&lt;https://spidriver.com/&gt;), connected as an FT230X USB serial device at a fixed baud rate of 460800.</p>
<p>Firmware: &lt;https://github.com/jamesbowman/spidriver&gt;</p>
<p>A required <b>dev</b> parameter specifies the Excamera Labs SPIDriver device node and an optional <b>mode</b> parameter specifies the mode of the SPI bus. The parameter delimiter is a comma. Syntax is:</p> 
<pre>flashrom -p spidriver:dev=/dev/device,mode=0
</pre>
<p>where <b>mode</b> can be <b>0</b>, <b>1</b>, <b>2</b> or <b>3</b>. The default is mode 0. Setting the SPI mode requires version 2 of the device firmware.</p>
<p>An optional A and/or B parameter specifies the state of the SPIDriver A and B pins. This may be used to drive the A or B pins high or low before a transfer. Syntax is:</p> 
<pre>flashrom -p spidriver:a=state,b=state
</pre>
<p>where <b>state</b> can be <b>high</b> or <b>low</b>. The default <b>state</b> is <b>high</b>.</p> <h2>EXAMPLES</h2>
<p>To back up and update your BIOS, run:</p> 
<pre>flashrom -p internal -r backup.rom -o backuplog.txt
flashrom -p internal -w newbios.rom -o writelog.txt
</pre>
<p>Please make sure to copy backup.rom to some external media before you try to write. That makes offline recovery easier.</p>
<p>If writing fails and <b>flashrom</b> complains about the chip being in an unknown state, you can try to restore the backup by running:</p> 
<pre>flashrom -p internal -w backup.rom -o restorelog.txt
</pre>
<p>If you encounter any problems, please contact us and supply backuplog.txt, writelog.txt and restorelog.txt. See section <b>BUGS</b> for contact info.</p> <h2>EXIT STATUS</h2>
<p><b>flashrom</b> exits with 0 on success, 1 on most failures but with 3 if a call to mmap() fails.</p> <h2>REQUIREMENTS</h2>
<p><b>flashrom</b> needs different access permissions for different programmers.</p> <dl> 
<dt>•</dt> 
<dd>internal</dd>
</dl> <ul> <li>needs raw memory access</li> <li>PCI configuration space access</li> <li>raw I/O port access (x86)</li> <li>MSR access (x86)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>atavia</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs PCI configuration space access</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>nic3com, nicrealtek, nicnatsemi</dd>
</dl> <ul> <li>need PCI configuration space read access</li> <li>raw I/O port access</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>atahpt</dd>
</dl> <ul> <li>needs PCI configuration space access</li> <li>raw I/O port access</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>gfxnvidia, drkaiser, it8212</dd>
</dl> <ul> <li>need PCI configuration space access</li> <li>raw memory access</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>rayer_spi</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs raw I/O port access</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>raiden_debug_spi</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs access to the respective USB device via libusb API version 1.0</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>satasii, nicintel, nicintel_eeprom, nicintel_spi</dd>
</dl> <ul> <li>need PCI configuration space read access</li> <li>raw memory access</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>satamv, atapromise</dd>
</dl> <ul> <li>need PCI configuration space read access</li> <li>raw I/O port access</li> <li>raw memory access</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>serprog</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs TCP access to the network or userspace access to a serial port</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>buspirate_spi, spidriver</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs userspace access to a serial port</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>ft2232_spi, usbblaster_spi, pickit2_spi</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>need access to the respective USB device via libusb API version 1.0</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>ch341a_spi, dediprog</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>need access to the respective USB device via libusb API version 1.0</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>dummy</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs no access permissions at all</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>internal, nic3com, nicrealtek, nicnatsemi, gfxnvidia, drkaiser, satasii, satamv, atahpt, atavia, atapromise, asm106x</dd>
</dl> <ul> <li>have to be run as superuser/root</li> <li>need raw access permission</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>serprog, buspirate_spi, dediprog, usbblaster_spi, ft2232_spi, pickit2_spi, ch341a_spi, digilent_spi, dirtyjtag_spi, spidriver</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>can be run as normal user on most operating systems if appropriate device permissions are set</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>ogp</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>needs PCI configuration space read access and raw memory access</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>realtek_mst_i2c_spi, parade_lspcon</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>need userspace access to the selected I2C bus</dd>
</dl>
<p>On OpenBSD, you can obtain raw access permission by setting:</p> 
<pre>securelevel=-1
</pre>
<p>in <b>/etc/rc.securelevel</b> and rebooting, or rebooting into single user mode.</p> <h2>BUGS</h2>
<p>You can report bugs, ask us questions or send success reports via our communication channels listed here: Contact &lt;https://www.flashrom.org/Contact&gt;</p>
<p>Also, we provide a pastebin service &lt;https://paste.flashrom.org&gt; that is very useful to share logs without spamming the communication channels.</p> <h2>LAPTOPS</h2>
<p>Using <b>flashrom</b> on older laptops is dangerous and may easily make your hardware unusable. <b>flashrom</b> will attempt to detect if it is running on a susceptible laptop and restrict flash-chip probing for safety reasons. Please see the detailed discussion of this topic and associated <b>flashrom</b> options in the <b>Laptops</b> paragraph in the <b>internal programmer</b> subsection of the <b>PROGRAMMER-SPECIFIC INFORMATION</b> section and the information at Info on laptops and EC.</p>
<p>One-time programmable (OTP) memory and unique IDs</p>
<p>Some flash chips contain OTP memory often denoted as <b>security registers</b>. They usually have a capacity in the range of some bytes to a few hundred bytes and can be used to give devices unique IDs etc. <b>flashrom</b> is not able to read or write these memories and may therefore not be able to duplicate a chip completely. For chip types known to include OTP memories a warning is printed when they are detected.</p>
<p>Similar to OTP memories are unique, factory programmed, unforgeable IDs. They are not modifiable by the user at all.</p> <h2>LICENSE</h2>
<p><b>flashrom</b> is covered by the GNU General Public License (GPL), version 2. Some files are additionally available under any later version of the GPL.</p> <h2>COPYRIGHT</h2>
<p>Please see the individual files.</p> <h2>AUTHORS</h2>
<p>More than 350 authors have contributed to Flashrom over its life. Each individual is credited in the hall of fame &lt;https://flashrom.org/about_flashrom/hall_of_fame.html&gt;, or author metadata can be found in the git history.</p>
<p>All still active authors can be reached via the mailing list &lt;mailto:flashrom@flashrom.org&gt;.</p>
<p>This manual page was written by Uwe Hermann &lt;mailto:uwe@hermann-uwe.de&gt;, Carl-Daniel Hailfinger, Stefan Tauner and others. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
