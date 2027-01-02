---
title: "superiotool(8)"
name: "superiotool"
section: "8"
letter: "s"
url: "/docs/linux/man/8-superiotool/"
description: "superiotool – Super I/O detection tool"
---

<p>superiotool – Super I/O detection tool</p> <h2>SYNOPSIS</h2>
<pre><code>superiotool [-delVvh]</code></pre><h2>DESCRIPTION</h2>
<p><b>superiotool</b> is a GPL'd user-space utility which can</p>
<p> <br/> * detect which Super I/O chip is soldered onto your mainboard,</p>
<p> <br/> * at which configuration port it's located (usually 0x2e or 0x4e), and</p>
<p> <br/> * dump all register contents of the Super I/O chip, together with the <br/> default values as per datasheet (to make comparing the values easy).</p>
<p>It is mainly used for coreboot development purposes (see coreboot.org for details on coreboot), but it may also be useful for other things.</p>
<p>The list of supported Super I/O chips is available at <b>https://coreboot.org/Superiotool#Supported_devices</b>, but it can also be viewed by running <b>superiotool -l</b>.</p> <h2>OPTIONS</h2>
<p>If no command line option is specified, <b>superiotool</b> merely tries to detect the Super I/O chip. You must use the <b>-d</b> option to dump the Super I/O register contents.</p>
<dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump Super I/O registers (if the Super I/O chip is detected and <b>superiotool</b> supports the <b>--dump</b> option for this chip). The output will look something like this: <p><b>$ superiotool -d</b> <br/> Found SMSC FDC37N769 (id=0x28, rev=0x01) at 0x3f0 <br/> Register dump: <br/> idx 00 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11... <br/> val 20 90 80 f4 00 00 ff 00 00 00 40 00 0e 28 01 00 00 00... <br/> def 28 9c 88 70 00 00 ff 00 00 00 00 00 02 28 NA 00 00 80...</p> <p>The <b>idx</b> fields contain the register numbers/indexes of the Super I/O, the <b>val</b> fields contain the contents of the respective register as read from the Super I/O, and the <b>def</b> fields contain the default values for the respective register, as specified in the datasheet.</p> <p>The numbers in the output are all in hex format, and some special values may also occur: <b>NA</b> stands for <i>not available</i> (i.e., the datasheet doesn't specify a default value for the respective register), <b>RR</b> means <i>reserved</i> (the datasheet explicitly marks this register as reserved), and <b>MM</b> means <i>misc</i>, which can mean several things. It's recommended to consult the datasheet for detailed information about the <b>MM</b> fields.</p> </dd> 
<dt><b>-e, --extra-dump</b></dt> 
<dd>Dump extra secondary register contents too, if available. Only in combination with the <b>--dump</b> option. This option will, for instance, dump the environmental controller (EC) configuration registers for the ITE IT8716F chip. The format is similar to the output of the <b>--dump</b> option.</dd> 
<dt><b>-l, --list-supported</b></dt> 
<dd>List all Super I/O chips recognized by <b>superiotool</b>. The phrase <b>(dump available)</b> following a chip name indicates that <b>superiotool</b> supports the <b>--dump</b> option for this chip.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Enable verbose mode. This option can be used together with the <b>-d</b> option. <p>The verbose output will not only list for which type of Super I/O the tool is scanning, but also at which configuration port it's probing, and which Super I/O initialization sequence is used. If no Super I/O was detected in a probing run, the returned output will be shown, as it may be useful for figuring out which (currently unrecognized) Super I/O chip this may be.</p> </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs on the coreboot mailing list (<b>https://coreboot.org/Mailinglist</b>).</p> <h2>AUTHORS</h2>
<p>Please see the individual source code files and/or the README file.</p> <h2>LICENCE</h2>
<p><b>superiotool</b> is covered by the GNU General Public License (GPL), either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sensors-detect/">sensors-detect</a></b>(8)</p>
