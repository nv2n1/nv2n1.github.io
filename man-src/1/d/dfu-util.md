---
title: "dfu-util(1)"
name: "dfu-util"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfu-util/"
description: "dfu-util – Device firmware update (DFU) USB programmer"
---

<p>dfu-util – Device firmware update (DFU) USB programmer</p> <h2>SYNOPSIS</h2>
<p>dfu-util -l [-v] [-d vid:pid[,vid:pid]] [-p path] [-c configuration] [-i interface] [-a alt-intf] [-S serial[,serial]]</p><p>dfu-util [-v] [-d vid:pid[,vid:pid]] [-p path] [-c configuration] [-i interface] [-a alt-intf] [-S serial[,serial]] [-t size] [-Z size] [-w] [-s address] [-R] [-D|-U file]</p><p>dfu-util [-hV]</p><h2>DESCRIPTION</h2>
<p><b>dfu-util</b> is a program that implements the host (computer) side of the USB DFU (Universal Serial Bus Device Firmware Upgrade) protocol.</p>
<p>dfu-util communicates with devices that implement the device side of the USB DFU protocol, and is often used to upgrade the firmware of such devices.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --list</b></dt> 
<dd>List the currently attached DFU capable USB devices.</dd> 
<dt><b>-d, --device</b> [<i>Run-Time VENDOR</i>]:[<i>Run-Time PRODUCT</i>][,[<i>DFU Mode VENDOR</i>]:[<i>DFU Mode PRODUCT</i>]]</dt> 

</dl>
<p>Specify run-time and/or DFU mode vendor and/or product IDs of the DFU device to work with. <b>VENDOR</b> and <b>PRODUCT</b> are hexadecimal numbers (no prefix needed), &quot;*&quot; (match any), or &quot;-&quot; (match nothing). By default, any DFU capable device in either run-time or DFU mode will be considered.</p><p>If you only have one standards-compliant DFU device attached to your computer, this parameter is optional. However, as soon as you have multiple DFU devices connected, dfu-util will detect this and abort, asking you to specify which device to use.</p>
<p>If only run-time IDs are specified (e.g. &quot;<b>--device 1457:51ab</b>&quot;), then in addition to the specified run-time IDs, any DFU mode devices will also be considered. This is beneficial to allow a DFU capable device to be found again after a switch to DFU mode, since the vendor and/or product ID of a device usually changes in DFU mode.</p>
<p>If only DFU mode IDs are specified (e.g. &quot;<b>--device ,951:26</b>&quot;), then all run-time devices will be ignored, making it easy to target a specific device in DFU mode.</p>
<p>If both run-time and DFU mode IDs are specified (e.g. &quot;<b>--device</b> <b>1457:51ab,:2bc</b>&quot;), then unspecified DFU mode components will use the run-time value specified.</p>
<p>Examples:</p>
<dl> 
<dt><b>--device 1457:51ab,951:26</b></dt> 
<dd>Work with a device in run-time mode with vendor ID 0x1457 and product ID 0x51ab, or in DFU mode with vendor ID 0x0951 and product ID 0x0026  </dd> 
<dt><b>--device 1457:51ab,:2bc</b></dt> 
<dd>Work with a device in run-time mode with vendor ID 0x1457 and product ID 0x51ab, or in DFU mode with vendor ID 0x1457 and product ID 0x02bc  </dd> 
<dt><b>--device 1457:51ab</b></dt> 
<dd>Work with a device in run-time mode with vendor ID 0x1457 and product ID 0x51ab, or in DFU mode with any vendor and product ID  </dd> 
<dt><b>--device ,951:26</b></dt> 
<dd>Work with a device in DFU mode with vendor ID 0x0951 and product ID 0x0026  </dd> 
<dt><b>--device *,-</b></dt> 
<dd>Work with any device in run-time mode, and ignore any device in DFU mode  </dd> 
<dt><b>--device ,</b></dt> 
<dd>Ignore any device in run-time mode, and Work with any device in DFU mode</dd>
</dl> <dl> 
<dt><b>-p, --path</b> BUS-PORT. ... .PORT</dt> 
<dd>Specify the path to the DFU device.</dd> 
<dt><b>-c, --cfg</b> CONFIG-NR</dt> 
<dd>Specify the configuration of the DFU device. Note that this is only used for matching, the configuration is not set by dfu-util.</dd> 
<dt><b>-i, --intf</b> INTF-NR</dt> 
<dd>Specify the DFU interface number.</dd> 
<dt><b>-a, --alt</b> ALT</dt> 
<dd>Specify the altsetting of the DFU interface by name or by number.</dd> 
<dt><b>-S, --serial</b> [<i>Run-Time SERIAL</i>][,[<i>DFU Mode SERIAL</i>]]</dt> 

</dl>
<p>Specify the run-time and DFU mode serial numbers used to further restrict device matches. If multiple, identical DFU devices are simultaneously connected to a system then vendor and product ID will be insufficient for targeting a single device. In this situation, it may be possible to use this parameter to specify a serial number which also must match.</p><p>If only a single serial number is specified, then the same serial number is used in both run-time and DFU mode. An empty serial number will match any serial number in the corresponding mode.</p> <dl> 
<dt><b>-t, --transfer-size</b> SIZE</dt> 
<dd>Specify the number of bytes per USB transfer. The optimal value is usually determined automatically so this option is rarely useful. If you need to use this option for a device, please report it as a bug.</dd> 
<dt><b>-Z, --upload-size</b> SIZE</dt> 
<dd>Specify the expected upload size, in bytes. Note that the value is only used for scaling the progress bar, the actual upload size is determined by the device.</dd> 
<dt><b>-U, --upload</b> FILE</dt> 
<dd>Read firmware from device into <b>FILE</b>.</dd> 
<dt><b>-D, --download</b> FILE</dt> 
<dd>Write firmware from <b>FILE</b> into device. When <b>FILE</b> is -, the firmware is read from stdin.</dd> 
<dt><b>-R, --reset</b></dt> 
<dd>Issue USB reset signalling after upload or download has finished.</dd> 
<dt><b>-e, --detach</b></dt> 
<dd>Request that the device re-enumerate out of run-time mode and into DFU mode as when uploading or downloading, but exit immediately after sending the request.</dd> 
<dt><b>-E, --detach-delay</b> SECONDS</dt> 
<dd>When uploading or downloading, wait <b>SECONDS</b> seconds for the device to re-enumerate after sending the detach request before giving up. Defaults to 5 seconds. This option has no effect with <b>-e</b>, since that causes dfu-util to immediately exit after sending the detach request.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Wait until matching device appears on the USB bus.</dd> 
<dt><b>-s, --dfuse-address</b> [<i>ADDRESS</i>][:<i>LENGTH</i>][:<i>MODIFIERS</i>]</dt> 
<dd>Specify target address for raw binary download/upload on DfuSe devices. Do <b>not</b> use this option for downloading DfuSe (.dfu) files. A length can be specified for uploads. Modifiers can be added after the address, separated by a colon, to perform special DfuSE commands such as &quot;leave&quot; DFU mode, &quot;unprotect&quot; and &quot;mass-erase&quot; flash memory. If the device can be expected to reset itself after the operation, &quot;will-reset&quot; should be added. The &quot;force&quot; modifier will override some sanity checks, and is also needed for the &quot;unprotect&quot; and &quot;mass-erase&quot; operations.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print more information about dfu-util's operation. A second <b>-v</b> adds more details. A third <b>-v</b> activates verbose logging of USB requests (libusb debug output).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version information and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Using dfu-util in the OpenMoko project</h3>
<p>(with the Neo1973 hardware)</p>
<p>Flashing the rootfs: <br/> <b> $ dfu-util -a rootfs -R -D /path/to/openmoko-devel-image.jffs2</b></p>
<p>Flashing the kernel: <br/> <b> $ dfu-util -a kernel -R -D /path/to/uImage</b></p>
<p>Flashing the bootloader: <br/> <b> $ dfu-util -a u-boot -R -D /path/to/u-boot.bin</b></p>
<p>Copying a kernel into RAM: <br/> <b> $ dfu-util -a 0 -R -D /path/to/uImage</b></p>
<p>Once this has finished, the kernel will be available at the default load address of 0x32000000 in Neo1973 RAM. <b>Note:</b> You cannot transfer more than 2MB of data into RAM using this method.</p>
 <h3>Using dfu-util with a DfuSe device</h3>
<p>Flashing a <b>.dfu</b> (special DfuSe format) file to the device: <br/> <b> $ dfu-util -D /path/to/dfuse-image.dfu</b></p>
<p>Reading out 1 KB of flash starting at address 0x8000000: <br/> <b> $ dfu-util -a 0 -s 0x08000000:1024 -U newfile.bin</b></p>
<p>Flashing a binary file to address 0x8004000 of device memory and ask the device to leave DFU mode: <br/> <b> $ dfu-util -a 0 -s 0x08004000:leave -D /path/to/image.bin</b></p> <h2>BUGS</h2>
<p>Please report any bugs to the dfu-util bug tracker at <b>http://sourceforge.net/p/dfu-util/tickets/</b>. Please use the <i>--verbose</i> option (repeated as necessary) to provide more information in your bug report.</p> <h2>SEE ALSO</h2>
<p>The dfu-util home page is <b>http://dfu-util.sourceforge.net/</b></p> <h2>HISTORY</h2>
<p>dfu-util was originally written for the OpenMoko project by Weston Schmidt &lt;weston_schmidt@yahoo.com&gt; and Harald Welte &lt;hwelte@hmw-consulting.de&gt;. Over time, nearly complete support of DFU 1.0, DFU 1.1 and DfuSe (&quot;1.1a&quot;) has been added.</p> <h2>LICENCE</h2>
<p><b>dfu-util</b> is covered by the GNU General Public License (GPL), version 2 or later.</p> <h2>COPYRIGHT</h2>
<p>This manual page was originally written by Uwe Hermann &lt;uwe@hermann-uwe.de&gt;, and is now part of the dfu-util project.</p>
