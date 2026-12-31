---

title: "mkimage(1)"
name: "mkimage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkimage/"
description: "mkimage – generate images for U-Boot"
---

<p>mkimage – generate images for U-Boot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkimage</code></td> <td>[<b>-T</b> <i>type</i>] <b>-l </b><i>image-file-name</i></td> </tr>
</table><table> <tr> <td><code>mkimage</code></td> <td>[<i>option </i>...] [<b>-T</b> <i>type</i>] <i>image-file-name</i></td> </tr>
</table><table> <tr> <td><code>mkimage</code></td> <td>[<i>option </i>...] <b>-f </b><i>image-tree-source-file</i>|<b>auto</b>|<b>auto-conf</b> <i>image-file-name</i></td> </tr>
</table><table> <tr> <td><code>mkimage</code></td> <td>[<i>option </i>...] <b>-F </b><i>image-file-name</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>mkimage</b> command is used to create images for use with the U-Boot boot loader. These images can contain the Linux kernel, device tree blob, root file system image, firmware images etc., either separate or combined.</p>
<p><b>mkimage</b> supports many image formats. Some of these formats may be used by embedded boot firmware to load U-Boot. Others may be used by U-Boot to load Linux (or some other kernel):</p>
<p>The legacy image format concatenates the individual parts (for example, kernel image, device tree blob and ramdisk image) and adds a 64 byte header containing information about the target architecture, operating system, image type, compression method, entry points, time stamp, checksums, etc.</p>
<p>The new <i>FIT</i> (Flattened Image Tree) format allows for more flexibility in handling images of various types and also enhances integrity protection of images with stronger checksums. It also supports verified boot.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--list</b></dt> 
<dd><b>mkimage</b> lists the information contained in the header of an existing U-Boot image.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--no-copy</b></dt> 
<dd>Don't copy in the image data. Depending on the image type, this may create just the header, everything but the image data, or nothing at all.</dd> 
<dt><b>-T</b><i> image-type</i></dt> 
 
<dt><b>--type</b><i> image-type</i></dt> 
<dd>Parse image file as <i>image-type</i>. Pass <b>list</b> as <i>image-type</i> to see the list of supported image types. If this option is absent, then it defaults to <b>kernel</b> (legacy image). If this option is absent when <b>-l</b> is passed, then <b>mkimage</b> will attempt to automatically detect the image type. Not all image types support automatic detection, so it may be necessary to pass <b>-T</b> explicitly.</dd>
<dd>When creating a FIT image with <b>-f</b>, the image type is always set to <b>flat_dt</b>. In this case, <b>-T</b> specifies the image node's ‘type’ property. If <b>-T</b> is absent, then the ‘type’ property will default to <b>kernel</b>.</dd></dl>
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Quiet. Don't print the image header.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose. Print file names as they are added to the image.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h3>General image-creation options</h3>
<dl> 
<dt><b>-A</b><i> architecture</i></dt> 
 
<dt><b>--architecture</b><i> architecture</i></dt> 
<dd>Set the architecture. Pass <b>-h</b> as the architecture to see the list of supported architectures. If <b>-A</b> is absent, it defaults to <b>ppc</b>.</dd> 
<dt><b>-O</b><i> os</i></dt> 
 
<dt><b>--os</b><i> os</i></dt> 
<dd>Set the operating system. The U-Boot <i>bootm</i> command changes boot method based on the OS type. Pass <b>-h</b> as the <i>os</i> to see the list of supported OSs. If <b>-O</b> is absent, it defaults to <b>linux</b>.</dd> 
<dt><b>-C</b><i> compression-type</i></dt> 
 
<dt><b>--compression</b><i> compression-type</i></dt> 
<dd>Set the compression type. The image data should have already been compressed using this compression type. <b>mkimage</b> will not automatically compress image data. Pass <b>-h</b> as the <i>compression-type</i> to see the list of supported compression types. If <b>-C</b> is absent, it defaults to <b>gzip</b>.</dd> 
<dt><b>-a</b><i> load-address</i></dt> 
 
<dt><b>--load-address</b><i> load-address</i></dt> 
<dd>Set the absolute address to load the image data to. <i>load-address</i> will be interpreted as a hexadecimal number.</dd> 
<dt><b>-e</b><i> entry-point</i></dt> 
 
<dt><b>--entry-point</b><i> entry-point</i></dt> 
<dd>Set the absolute address of the image entry point. The U-Boot <i>bootm</i> command will jump to this address after loading the image. <i>entry-point</i> will be interpreted as a hexadecimal number.</dd> 
<dt><b>-n</b><i> primary-configuration</i></dt> 
 
<dt><b>--config</b><i> primary-configuration</i></dt> 
<dd>Images may require additional configuration not specified with other options, often in a image-type-specific format. The image types which support this option and the format of their configuration are listed in <b>CONFIGURATION</b>.</dd> 
<dt><b>-R</b><i> secondary-configuration</i></dt> 
 
<dt><b>--secondary-config</b><i> secondary-configuration</i></dt> 
<dd>Some image types support a second set of configuration data. The image types which support secondary configuration and the formap of their configuration are listed in <b>CONFIGURATION</b>.</dd> 
<dt><b>-d</b><i> image-data-file</i></dt> 
 
<dt><b>--image</b><i> image-data-file</i></dt> 
<dd>Use image data from <i>image-data-file</i>. If the <i>image-type</i> is <b>multi</b>, then multiple images may be specified, separated by colons:</dd>
<dd><i>image-data-file</i>[<b>:</b><i>image-data-file</i>...]</dd></dl> <dl> 
<dt><b>-x</b></dt> 
 
<dt><b>--xip</b></dt> 
<dd>Set the <i>XIP</i> (execute in place) flag. The U-Boot <i>bootm</i> command will not load the image data, and instead will assume it is already accessible at the load address (such as via memory-mapped flash).</dd>
</dl> <h3>Options for creating FIT images</h3>
<dl> 
<dt><b>-b</b><i> device-tree-file</i></dt> 
 
<dt><b>--device-tree</b><i> device-tree-file</i></dt> 
<dd>Appends the device tree binary file (.dtb) to the FIT.</dd> 
<dt><b>-c</b><i> comment</i></dt> 
 
<dt><b>--comment</b><i> comment</i></dt> 
<dd>Specifies a comment to be added when signing. This is typically a message which describes how the image was signed or some other useful information.</dd> 
<dt><b>-D</b><i> dtc-options</i></dt> 
 
<dt><b>--dtcopts</b><i> dtc-options</i></dt> 
<dd>Provide additional options to the device tree compiler when creating the image. See <b>dtc</b>(1) for documentation of possible options. If <b>-D</b> is absent, it defaults to <b>-I dts -O dtb -p 500</b>.</dd> 
<dt><b>-E</b></dt> 
 
<dt><b>--external</b></dt> 
<dd>After processing, move the image data outside the FIT and store a data offset in the FIT. Images will be placed one after the other immediately after the FIT, with each one aligned to a 4-byte boundary. The existing ‘data’ property in each image will be replaced with ‘data-offset’ and ‘data-size’ properties. A ‘data-offset’ of 0 indicates that it starts in the first (4-byte-aligned) byte after the FIT.</dd> 
<dt><b>-B</b><i> alignment</i></dt> 
 
<dt><b>--alignment</b><i> alignment</i></dt> 
<dd>The alignment, in hexadecimal, that external data will be aligned to. This option only has an effect when -E is specified.</dd> 
<dt><b>-p</b><i> external-position</i></dt> 
 
<dt><b>--position</b><i> external-position</i></dt> 
<dd>Place external data at a static external position. Instead of writing a ‘data-offset’ property defining the offset from the end of the FIT, <b>-p</b> will use ‘data-position’ as the absolute position from the base of the FIT. See <b>-E</b> for details on using external data.</dd> 
<dt><b>-f </b><i>image-tree-source-file</i> | <b>auto</b> | <b>auto-conf</b></dt> 
 
<dt><b>--fit </b><i>image-tree-source-file</i> | <b>auto</b> | <b>auto-conf</b></dt> 
<dd>Image tree source file that describes the structure and contents of the FIT image.</dd>
<dd>In some simple cases, the image tree source can be generated automatically. To use this feature, pass <b>-f auto</b>. The <b>-d</b>, <b>-A</b>, <b>-O</b>, <b>-T</b>, <b>-C</b>, <b>-a</b>, and <b>-e</b> options may be used to specify the image to include in the FIT and its attributes. No <i>image-tree-source-file</i> is required. The <b>-g</b>, <b>-o</b>, and <b>-k</b> or <b>-G</b> options may be used to get ‘images’ signed subnodes in the generated auto FIT. Instead, to get ‘configurations’ signed subnodes and ‘images’ hashed subnodes, pass <b>-f auto-conf</b>. In this case <b>-g</b>, <b>-o</b>, and <b>-k</b> or <b>-G</b> are mandatory options.</dd></dl>
<dl> 
<dt><b>-F</b></dt> 
 
<dt><b>--update</b></dt> 
<dd>Indicates that an existing FIT image should be modified. No dtc compilation will be performed and <b>-f</b> should not be passed. This can be used to sign images with additional keys after initial image creation.</dd> 
<dt><b>-i</b><i> ramdisk-file</i></dt> 
 
<dt><b>--initramfs</b><i> ramdisk-file</i></dt> 
<dd>Append a ramdisk or initramfs file to the image.</dd> 
<dt><b>-k</b><i> key-directory</i></dt> 
 
<dt><b>--key-dir</b><i> key-directory</i></dt> 
<dd>Specifies the directory containing keys to use for signing. This directory should contain a private key file <i>name</i>.key for use with signing, and a certificate <i>name</i>.crt (containing the public key) for use with verification. The public key is only necessary when embedding it into another device tree using <b>-K</b>. <i>name</i> is the value of the signature node's ‘key-name-hint’ property.</dd> 
<dt><b>-G</b><i> key-file</i></dt> 
 
<dt><b>--key-file</b><i> key-file</i></dt> 
<dd>Specifies the private key file to use when signing. This option may be used instead of -k. Useful when the private key file basename does not match ‘key-name-hint’ value. But note that it may lead to unexpected results when used together with -K and/or -k options.</dd> 
<dt><b>-K</b><i> key-destination</i></dt> 
 
<dt><b>--key-dest</b><i> key-destination</i></dt> 
<dd>Specifies a compiled device tree binary file (typically .dtb) to write public key information into. When a private key is used to sign an image, the corresponding public key is written into this file for for run-time verification. Typically the file here is the device tree binary used by CONFIG_OF_CONTROL in U-Boot.</dd> 
<dt><b>-g</b><i> key-name-hint</i></dt> 
 
<dt><b>--key-name-hint</b><i> key-name-hint</i></dt> 
<dd>Specifies the value of signature node ‘key-name-hint’ property for an automatically generated FIT image. It makes sense only when used with <b>-f auto</b> or <b>-f auto-conf</b>. This option also indicates that the images or configurations included in the FIT should be signed. If this option is specified, then <b>-o</b> must be specified as well.</dd> 
<dt><b>-o</b><i> checksum</i><b>,</b><i>crypto</i></dt> 
 
<dt><b>--algo</b><i> checksum</i><b>,</b><i>crypto</i></dt> 
<dd>Specifies the algorithm to be used for signing a FIT image, overriding value taken from the signature node ‘algo’ property in the <i>image-tree-source-file</i>. It is mandatory for automatically generated FIT.</dd>
<dd>The valid values for <i>checksum</i> are:</dd><dd> <table> <tr> <td><b>sha1</b></td> </tr> <tr> <td><b>sha256</b></td> </tr> <tr> <td><b>sha384</b></td> </tr> <tr> <td><b>sha512</b></td> </tr> </table> </dd>
<dd>The valid values for <i>crypto</i> are:</dd><dd> <table> <tr> <td><b>rsa2048</b></td> </tr> <tr> <td><b>rsa3072</b></td> </tr> <tr> <td><b>rsa4096</b></td> </tr> <tr> <td><b>ecdsa256</b></td> </tr> </table> </dd></dl> <dl> 
<dt><b>-r</b></dt> 
 
<dt><b>--key-required</b></dt> 
<dd>Specifies that keys used to sign the FIT are required. This means that images or configurations signatures must be verified before using them (i.e. to boot). Without this option, the verification will be optional (useful for testing but not for release). It makes sense only when used with <b>-K.</b> When both, images and configurations, are signed, ‘required’ property value will be &quot;conf&quot;.</dd> 
<dt><b>-N</b><i> engine</i></dt> 
 
<dt><b>--engine</b><i> engine</i></dt> 
<dd>The openssl engine to use when signing and verifying the image. For a complete list of available engines, refer to <b>engine</b>(1).</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--touch</b></dt> 
<dd>Update the timestamp in the FIT.</dd>
<dd>Normally the FIT timestamp is created the first time mkimage runs, when converting the source .its to the binary .fit file. This corresponds to using <b>-f</b>. But if the original input to mkimage is a binary file (already compiled), then the timestamp is assumed to have been set previously.</dd></dl> <h2>CONFIGURATION</h2>
<p>This section documents the formats of the primary and secondary configuration options for each image type which supports them.</p> <h3>aisimage</h3>
<p>The primary configuration is a file containing a series of <i>AIS</i> (Application Image Script) commands, one per line. Each command has the form</p> <p><i>command argument </i>...</p> <p>See <a href="https://www.ti.com/lit/pdf/spraag0">TI application report SPRAAG0E</a> for details.</p> <h3>atmelimage</h3>
<p>The primary configuration is a comma-separated list of NAND Flash parameters of the form</p> <p><i>parameter</i><b>=</b><i>value</i>[<b>,</b><i>parameter</i><b>=</b><i>value</i>...]</p> <p>Valid <i>parameter</i>s are</p> 
<table> <tr> <td><b>usePmecc</b></td> </tr> <tr> <td><b>nbSectorPerPage</b></td> </tr> <tr> <td><b>spareSize</b></td> </tr> <tr> <td><b>eccBitReq</b></td> </tr> <tr> <td><b>sectorSize</b></td> </tr> <tr> <td><b>eccOffset</b></td> </tr>
</table> <p>and valid <i>value</i>s are decimal numbers. See section 11.4.4.1 of the SAMA5D3 Series Data Sheet for valid values for each parameter.</p> <h3>imximage</h3>
<p>The primary configuration is a file containing configuration commands, as documented in doc/imx/mkimage/imximage.txt of the U-Boot source.</p> <h3>imx8image and imx8mimage</h3>
<p>The primary configuration is a file containing configuration commands, as documented in doc/imx/mkimage/imx8image.txt of the U-Boot source.</p> <h3>kwbimage</h3>
<p>The primary configuration is a file containing configuration commands, as documented in doc/imx/mkimage/kwbimage.txt of the U-Boot source.</p> <h3>mtk_image</h3>
<p>The primary configuration is a semicolon-separated list of header options of the form</p> <p><i>key</i><b>=</b><i>value</i>[<b>;</b><i>key</i><b>=</b><i>value</i>...]</p> <p>where the valid keys are:</p> 
<table> <tr style="border-bottom-style: solid;"> <td><b>Key</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>lk</b></td> <td>If <b>1</b>, then an <i>LK</i> (legacy) image header is used. Otherwise, a <i>BootROM</i> image header is used.</td> </tr> <tr> <td><b>lkname</b></td> <td>The name of the LK image header. The maximum length is 32 ASCII characters. If not specified, the default value is <b>U-Boot</b>.</td> </tr> <tr> <td><b>media</b></td> <td>The boot device. See below for valid values.</td> </tr> <tr> <td><b>nandinfo</b></td> <td>The desired NAND device type. See below for valid values.</td> </tr> <tr> <td><b>arm64</b></td> <td>If <b>1</b>, then this denotes an AArch64 image.</td> </tr> <tr> <td><b>hdroffset</b></td> <td>Increase the reported size of the BRLYT header by this amount.</td> </tr>
</table> <p>Valid values for <b>media</b> are:</p> 
<table> <tr style="border-bottom-style: solid;"> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>nand</b></td> <td>Parallel NAND flash</td> </tr> <tr> <td><b>snand</b></td> <td>Serial NAND flash</td> </tr> <tr> <td><b>nor</b></td> <td>Serial NOR flash</td> </tr> <tr> <td><b>emmc</b></td> <td><i>eMMC</i> (Embedded Multi-Media Card)</td> </tr> <tr> <td><b>sdmmc</b></td> <td><i>SD</i> (Secure Digital) card</td> </tr>
</table> <p>Valid values for <b>nandinfo</b> are:</p> 
<table> <tr style="border-bottom-style: solid;"> <td><b>Value</b></td> <td><b>NAND type</b></td> <td><b>Page size</b></td> <td><b>OOB size</b></td> <td><b>Total size</b></td> </tr> <tr> <td><b>2k+64</b></td> <td>Serial</td> <td>2KiB</td> <td>64B</td> </tr> <tr> <td><b>2k+120</b></td> <td>Serial</td> <td>2KiB</td> <td>120B</td> </tr> <tr> <td><b>2k+128</b></td> <td>Serial</td> <td>2KiB</td> <td>128B</td> </tr> <tr> <td><b>4k+256</b></td> <td>Serial</td> <td>4KiB</td> <td>256B</td> </tr> <tr> <td><b>1g:2k+64</b></td> <td>Parallel</td> <td>2KiB</td> <td>64B</td> <td>1Gbit</td> </tr> <tr> <td><b>2g:2k+64</b></td> <td>Parallel</td> <td>2KiB</td> <td>64B</td> <td>2Gbit</td> </tr> <tr> <td><b>4g:2k+64</b></td> <td>Parallel</td> <td>2KiB</td> <td>64B</td> <td>4Gbit</td> </tr> <tr> <td><b>2g:2k+128</b></td> <td>Parallel</td> <td>2KiB</td> <td>128B</td> <td>2Gbit</td> </tr> <tr> <td><b>4g:2k+128</b></td> <td>Parallel</td> <td>2KiB</td> <td>128B</td> <td>4Gbit</td> </tr>
</table> <h3>mxsimage</h3>
<p>The primary configuration is a file containing configuration commands, as documented in doc/imx/mkimage/mxsimage.txt of the U-Boot source.</p> <h3>omapimage</h3>
<p>The primary configuration is the optional value <b>byteswap</b>. If present, each 32-bit word of the image will have its bytes swapped (converting from little-endian to big-endian, or vice versa).</p> <h3>pblimage</h3>
<p>The primary configuration is a file containing the <i>PBI</i> (Pre-Boot Image) header. Each line of the configuration has the format</p> <p><i>value</i>[ <i>value</i>...]</p> <p>Where <i>value</i> is a 32-bit hexadecimal integer. Each <i>value</i> will, after being converted to raw bytes, be literally prepended to the PBI.</p>
<p>The secondary configuration is a file with the same format as the primary configuration file. It will be inserted into the image after the primary configuration data and before the image data.</p>
<p>It is traditional to use the primary configuration file for the <i>RCW</i> (Reset Configuration Word), and the secondary configuration file for any additional PBI commands. However, it is also possible to convert an existing PBI to the above format and “chain” additional data onto the end of the image. This may be especially useful for creating secure boot images.</p> <h3>rkimage</h3>
<p>The primary configuration is the name of the processor to generate the image for. Valid values are:</p> 
<table> <tr> <td><b>px30</b></td> </tr> <tr> <td><b>rk3036</b></td> </tr> <tr> <td><b>rk3066</b></td> </tr> <tr> <td><b>rk3128</b></td> </tr> <tr> <td><b>rk3188</b></td> </tr> <tr> <td><b>rk322x</b></td> </tr> <tr> <td><b>rk3288</b></td> </tr> <tr> <td><b>rk3308</b></td> </tr> <tr> <td><b>rk3328</b></td> </tr> <tr> <td><b>rk3368</b></td> </tr> <tr> <td><b>rk3399</b></td> </tr> <tr> <td><b>rv1108</b></td> </tr> <tr> <td><b>rk3568</b></td> </tr>
</table> <h3>spkgimage</h3>
<p>The primary configuration file consists of lines containing key/value pairs delimited by whitespace. An example follows.</p>
 <pre># Comments and blank lines may be used
<i>key1 value1</i>
<i>key2 value2</i>
</pre> <p>The supported <i>key</i> types are as follows.</p>
<dl> 
<dt><b>VERSION</b></dt> 
 
<dt><b>NAND_ECC_BLOCK_SIZE</b></dt> 
 
<dt><b>NAND_ECC_ENABLE</b></dt> 
 
<dt><b>NAND_ECC_SCHEME</b></dt> 
 
<dt><b>NAND_BYTES_PER_ECC_BLOCK</b></dt> 
<dd>These all take a positive integer value as their argument. The value will be copied directly into the respective field of the SPKG header structure. For details on these values, refer to Section 7.4 of the Renesas RZ/N1 User's Manual.</dd> 
<dt><b>ADD_DUMMY_BLP</b></dt> 
<dd>Takes a numeric argument, which is treated as a boolean. Any nonzero value will cause a fake BLp security header to be included in the SPKG output.</dd> 
<dt><b>PADDING</b></dt> 
<dd>Takes a positive integer value, with an optional <b>K</b> or <b>M</b> suffix, indicating KiB / MiB respectively. The output SPKG file will be padded to a multiple of this value.</dd>
</dl> <h3>sunxi_egon</h3>
<p>The primary configuration is the name to use for the device tree.</p> <h3>ublimage</h3>
<p>The primary configuration is a file containing configuration commands, as documented in doc/README.ublimage of the U-Boot source.</p> <h3>zynqimage and zynqmpimage</h3>
<p>For <b>zynqmpimage</b>, the primary configuration is a file containing the <i>PMUFW</i> (Power Management Unit Firmware). <b>zynqimage</b> does not use the primary configuration.</p>
<p>For both image types, the secondary configuration is a file containinig initialization parameters, one per line. Each parameter has the form</p> <p><i>address data</i></p> <p>where <i>address</i> and <i>data</i> are hexadecimal integers. The boot ROM will write each <i>data</i> to <i>address</i> when loading the image. At most 256 parameters may be specified in this manner.</p> <h2>BUGS</h2>
<p>Please report bugs to the <a href="https://source.denx.de/u-boot/u-boot/issues">U-Boot bug tracker</a>.</p> <h2>EXAMPLES</h2>
<p>List image information:</p> 
<pre><b>mkimage -l uImage</b>
</pre> <p>Create legacy image with compressed PowerPC Linux kernel:</p> 
<pre><b>mkimage -A powerpc -O linux -T kernel -C gzip \</b>
<b>	-a 0 -e 0 -n Linux -d vmlinux.gz uImage</b>
</pre> <p>Create FIT image with compressed PowerPC Linux kernel:</p> 
<pre><b>mkimage -f kernel.its kernel.itb</b>
</pre> <p>Create FIT image with compressed kernel and sign it with keys in the /public/signing-keys directory. Add corresponding public keys into u-boot.dtb, skipping those for which keys cannot be found. Also add a comment.</p> 
<pre><b>mkimage -f kernel.its -k /public/signing-keys -K u-boot.dtb \</b>
<b>	-c &quot;Kernel 3.8 image for production devices&quot; kernel.itb</b>
</pre> <p>Add public key to u-boot.dtb without needing a FIT to sign. This will also create a FIT containing an images node with no data named unused.itb.</p> 
<pre><b>mkimage -f auto -d /dev/null -k /public/signing-keys -g dev \</b>
<b>	-o sha256,rsa2048 -K u-boot.dtb unused.itb</b>
</pre> <p>Add public key with required = &quot;conf&quot; property to u-boot.dtb without needing a FIT to sign. This will also create a useless FIT named unused.itb.</p> 
<pre><b>mkimage -f auto-conf -d /dev/null -k /public/signing-keys -g dev \</b>
<b>	-o sha256,rsa2048 -K u-boot.dtb -r unused.itb</b>
</pre> <p>Update an existing FIT image, signing it with additional keys. Add corresponding public keys into u-boot.dtb. This will resign all images with keys that are available in the new directory. Images that request signing with unavailable keys are skipped.</p> 
<pre><b>mkimage -F -k /secret/signing-keys -K u-boot.dtb \</b>
<b>	-c &quot;Kernel 3.8 image for production devices&quot; kernel.itb</b>
</pre> <p>Create a FIT image containing a kernel, using automatic mode. No .its file is required.</p> 
<pre><b>mkimage -f auto -A arm -O linux -T kernel -C none -a 43e00000 -e 0 \</b>
<b>	-c &quot;Kernel 4.4 image for production devices&quot; -d vmlinuz kernel.itb</b>
</pre> <p>Create a FIT image containing a kernel and some device tree files, using automatic mode. No .its file is required.</p> 
<pre><b>mkimage -f auto -A arm -O linux -T kernel -C none -a 43e00000 -e 0 \</b>
<b>	-c &quot;Kernel 4.4 image for production devices&quot; -d vmlinuz \</b>
<b>	-b /path/to/rk3288-firefly.dtb -b /path/to/rk3288-jerry.dtb kernel.itb</b>
</pre> <p>Create a FIT image containing a signed kernel, using automatic mode. No .its file is required.</p> 
<pre><b>mkimage -f auto -A arm -O linux -T kernel -C none -a 43e00000 -e 0 \</b>
<b>	-d vmlinuz -k /secret/signing-keys -g dev -o sha256,rsa2048 kernel.itb</b>
</pre> <p>Create a FIT image containing a kernel and some device tree files, signing each configuration, using automatic mode. Moreover, the public key needed to verify signatures is added to u-boot.dtb with required = &quot;conf&quot; property.</p> 
<pre><b>mkimage -f auto-conf -A arm -O linux -T kernel -C none -a 43e00000 \</b>
<b>	-e 0 -d vmlinuz -b /path/to/file-1.dtb -b /path/to/file-2.dtb \</b>
<b>	-k /folder/with/signing-keys -g dev -o sha256,rsa2048 \</b>
<b>	-K u-boot.dtb -r kernel.itb</b>
</pre> <p>Convert an existing FIT image from any of the three types of data storage (internal, external data-offset or external data-position) to another type of data storage.</p> 
<pre><b>// convert FIT from internal data to data-position</b>
<b></b><b>mkimage -p 0x20000 -F internal_data.itb</b>
</pre>
<pre><b>// convert FIT from data-position to data-offset</b>
<b></b><b>mkimage -E -F external_data-position.itb</b>
</pre>
<pre><b>// convert FIT from data-offset to internal data</b>
<b></b><b>mkimage -F external_data-offset.itb</b>
</pre> <h2>SEE ALSO</h2>
<p><b>dtc</b>(1), <b>dumpimage</b>(1), <b>openssl</b>(1), the  <a href="https://u-boot.readthedocs.io/en/latest/index.html">U-Boot documentation</a></p>
