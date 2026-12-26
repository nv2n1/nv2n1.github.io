---
title: "sg_inq(8)"
name: "sg_inq"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_inq/"
description: "sg_inq – issue SCSI INQUIRY command and/or decode its response"
---

<p>sg_inq – issue SCSI INQUIRY command and/or decode its response</p> <h2>SYNOPSIS</h2>
<p>sg_inq [--ata] [--block=0|1] [--cmddt] [--descriptors] [--export] [--extended] [--force] [--help] [--hex] [--id] [--inhex=FN] [--json[=JO]] [--js-file=JFN] [--len=LEN] [--long] [--maxlen=LEN] [--only] [--page=PG] [--quiet] [--raw] [--sinq_inraw=RFN] [--vendor] [--verbose] [--version] [--vpd] DEVICE</p><p>sg_inq [-36] [-a] [-A] [-b] [--B=0|1] [-c] [-cl] [-d] [-e] [-f] [-h] [-H] [-i] [-I=FN] [-j[=JO]] [-l=LEN] [-L] [-m] [-M] [-o] [-p=VPD_PG] [-P] [-q] [-r] [-s] [-u] [-v] [-V] [-x] [-36] [-?] DEVICE</p><h2>DESCRIPTION</h2>
<p>This utility, when <i>DEVICE</i> is given, sends a SCSI INQUIRY command to it then outputs the response. All SCSI devices are meant to respond to a &quot;standard&quot; INQUIRY command with at least a 36 byte response (in SCSI 2 and higher). An INQUIRY is termed as &quot;standard&quot; when both the EVPD and CmdDt (now obsolete) bits are clear. Formally (i.e. as per SPC stardards) the name of a standard INQUIRY response is the &quot;standard INQUIRY data format&quot; but here the &quot;standard INQUIRY response&quot; is used as it is shorter and more descriptive.</p>
<p>Alternatively the <i>--inhex=FN</i> option can be given. In this case <i>FN</i> is assumed to be a file name ('-' for stdin) containing ASCII hexadecimal representing an INQUIRY response.</p>
<p>This utility supports two command line syntaxes. The preferred one is shown first in the synopsis and is described in the main OPTIONS section. A later section titled OLDER COMMAND LINE OPTIONS describes the second group of options.</p>
<p>An important &quot;non-standard&quot; INQUIRY page is the Device Identification Vital Product Data (VPD) page [0x83]. Since SPC-3, support for this page is mandatory. The <i>--id</i> option decodes this page. New VPD page information is no longer being added to this utility. The <a href="/docs/linux/man/8-sg_vpd/">sg_vpd</a>(8) utility is specialized for decoding VPD pages and shares code with this utility for that purpose. The <a href="/docs/linux/man/8-sdparm/">sdparm</a>(8) utility which is in a package of that name also decodes VPD pages although its major purpose is to access and modify SCSI mode pages.</p>
<p>In Linux, if the <i>DEVICE</i> exists and the SCSI INQUIRY fails (e.g. because the SG_IO ioctl is not supported) then an ATA IDENTIFY (PACKET) DEVICE is tried. If it succeeds then device identification strings are output. The <i>--raw</i> and <i>--hex</i> options can be used to manipulate the output. If the <i>--ata</i> option is given then the SCSI INQUIRY is not performed and the <i>DEVICE</i> is assumed to be ATA (or ATAPI). For more information see the ATA DEVICES section below.</p>
<p>In some operating systems a NVMe device (e.g. SSD) may be given as the <i>DEVICE</i>. For more information see the NVME DEVICES section below.</p>
<p>The reference document used for interpreting an INQUIRY is T10/BSR INCITS 566 Revision 6 which is draft SPC-6 dated 22 October 2021. It can be found at https://www.t10.org . Obsolete and reserved items in the standard INQUIRY response output are displayed in square brackets.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl> 
<dt><b>-a</b>, <b>--ata</b></dt> 
<dd>Assume given <i>DEVICE</i> is an ATA or ATAPI device which can receive ATA commands from the host operating system. Skip the SCSI INQUIRY command and use either the ATA IDENTIFY DEVICE command (for non-packet devices) or the ATA IDENTIFY PACKET DEVICE command. To show the response in hex, add a '--verbose' option. This option is only available in Linux.</dd> 
<dt><b>-B</b>, <b>--block</b>=<i>0|1</i></dt> 
<dd>this option controls how the file handle to the <i>DEVICE</i> is opened. If this argument is 0 then the open is non-blocking. If the argument is 1 then the open is blocking. In Unix a non-blocking open is indicated by a O_NONBLOCK flag while a blocking open is indicated by the absence of that flag. The default value depends on the operating system and the type of <i>DEVICE</i> node. For Linux pass-throughs (i.e. the sg and bsg drivers) the default is 0.</dd> 
<dt><b>-c</b>, <b>--cmddt</b></dt> 
<dd>set the Command Support Data (CmdDt) bit (defaults to clear(0)). Used in conjunction with the <i>--page=PG</i> option where <i>PG</i> specifies the SCSI command opcode to query. When used twice (e.g. '-cc') this utility forms a list by looping over all 256 opcodes (0 to 255 inclusive) only outputting a line for commands that are found. The CmdDt bit is now obsolete; it has been replaced by the REPORT SUPPORTED OPERATION CODES command, see the <a href="/docs/linux/man/8-sg_opcodes/">sg_opcodes</a>(8) utility.</dd> 
<dt><b>-d</b>, <b>--descriptors</b></dt> 
<dd>decodes and prints the version descriptors found in a standard INQUIRY response. There are up to 8 of them. Version descriptors indicate which versions of standards and/or drafts the <i>DEVICE</i> complies with. The normal components of a standard INQUIRY are output (typically from the first 36 bytes of the response) followed by the version descriptors if any.</dd> 
<dt><b>-e</b></dt> 
<dd>see entry below for <i>--vpd</i>.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>As a sanity check, the normal action when fetching VPD pages other than page 0x0 (the &quot;Supported VPD pages&quot; VPD page), is to first fetch page 0x0 and only if the requested page is one of the supported pages, to go ahead and fetch the requested page. <br/> When this option is given, skip checking of VPD page 0x0 before accessing the requested VPD page. The prior check of VPD page 0x0 is known to crash certain USB devices, so use with care.</dd> 
<dt><b>-u</b>, <b>--export</b></dt> 
<dd>prints out information obtained from the device. The output can be modified by selecting a VPD page with <i>PG</i> (from <i>--page=PG</i>). If the device identification VPD page 0x83 is given it prints out information in the form: &quot;SCSI_IDENT_&lt;assoc&gt;_&lt;type&gt;=&lt;ident&gt;&quot; to stdout. If the device serial number VPD page 0x80 is given it prints out information in the form: &quot;SCSI_SERIAL=&lt;ident&gt;&quot;. Other VPD pages are not supported. If no VPD page is given it prints out information in the form: &quot;SCSI_VENDOR=&lt;vendor&gt;&quot;, &quot;SCSI_MODEL=&lt;model&gt;&quot;, and &quot;SCSI_REVISION=&lt;rev&gt;&quot;, taken from the standard inquiry. This may be useful for tools like <a href="/docs/linux/man/7-udev/">udev</a>(7) in Linux.</dd> 
<dt><b>-E</b>, <b>-x</b>, <b>--extended</b></dt> 
<dd>prints the extended INQUIRY VPD page [0x86]. It has the same effect as giving the <i>--page=ei</i> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit. When used twice, after the usage message, there is a list of available abbreviations than can be given to the <i>--page=PG</i> option.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>rather than decode a standard INQUIRY response, a VPD page or command support data; print out the response in hex and send the output to stdout. Error messages and warnings are typically output to stderr. When used twice with the ATA Information VPD page [0x89] decodes the start of the response then outputs the ATA IDENTIFY (PACKET) DEVICE response in hexadecimal bytes (not 16 bit words). When used three times with the ATA Information VPD page [0x89] or the <i>--ata</i> option, this utility outputs the ATA IDENTIFY (PACKET) DEVICE response in hexadecimal words suitable for input to 'hdparm --Istdin'. See note below. <br/> To generate output suitable for placing in a file that can be used by a later invocation with the <i>--inhex=FN</i> option, use the '-HHHH' option (e.g. 'sg_inq -p di -HHHH /dev/sg3 &gt; dev_id.hex').</dd> 
<dt><b>-i</b>, <b>--id</b></dt> 
<dd>prints the device identification VPD page [0x83]. It has the same effect as giving the <i>--page=di</i> option.</dd> 
<dt><b>-I</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd><i>FN</i> is expected to be a file name (or '-' for stdin) which contains ASCII hexadecimal or binary representing an INQUIRY (including VPD page) response. This utility will then decode that response. It is preferable to also supply the <i>--page=PG</i> option, if not this utility will attempt to guess which VPD page (or standard INQUIRY) that the response is associated with. The hexadecimal should be arranged as 1 or 2 digits representing a byte each of which is whitespace or comma separated. Anything from and including a hash mark to the end of a line is ignored. If the <i>--raw</i> option is also given then <i>FN</i> is treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-l</b>, <b>--len</b>=<i>LEN</i></dt> 
<dd>the number <i>LEN</i> is the &quot;allocation length&quot; field in the INQUIRY cdb. This is the (maximum) length of the response returned by the device. The default value of <i>LEN</i> is 0 which is interpreted as: first request is for 36 bytes and if necessary execute another INQUIRY if the &quot;additional length&quot; field in the response indicates that more than 36 bytes is available. <br/> If <i>LEN</i> is greater than 0 then only one INQUIRY command is performed. This means that the Serial Number (obtained from the Serial Number VPD pgae (0x80)) is not fetched and therefore not printed. See the NOTES section below about &quot;36 byte INQUIRYs&quot;.</dd> 
<dt><b>-L</b>, <b>--long</b></dt> 
<dd>this option causes more information to be decoded from the Identify command sent to a NVMe <i>DEVICE</i>.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>this option has the same action as the <i>--len=LEN</i> option above. It has been added for compatibility with the sg_vpd, sg_modes and sg_logs utilities.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option on the command line.</dd> 
<dt><b>-o</b>, <b>--only</b></dt> 
<dd>Do not attempt to additionally retrieve the serial number VPD page (0x80) to enhance the output of a standard INQUIRY. So with this option given and no others, this utility will send a standard INQUIRY SCSI command and decode its response. No other SCSI commands will be sent to the <i>DEVICE</i>. Without this option an additional SCSI command is sent: a (non-standard) SCSI INQUIRY to fetch the Serial Number VPD page. However the Serial Number VPD page is not mandatory (while the Device Identification page is mandatory but a billion USB keys ignore that) and may cause nuisance error reports. In most cases if the <i>--maxlen=LEN</i> option is given and <i>LEN</i> is greater than 0 then this option is not needed. <br/> For NVMe devices only the Identify controller is performed, even if the <i>DEVICE</i> includes a namespace identifier. For example in FreeBSD given a <i>DEVICE</i> named /dev/nvme0ns1 then an Identify controller is sent to /dev/nvme0 and nothing is sent to its &quot;ns1&quot; (first namespace).</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PG</i></dt> 
<dd>the <i>PG</i> argument can be either a number of an abbreviation for a VPD page. To enumerate the available abbreviations for VPD pages use '-hh' or a bad abbreviation (e.g, '--page=xxx'). When the <i>--cmddt</i> option is given (once) then <i>PG</i> is interpreted as an opcode number (so VPD page abbreviations make little sense). <br/> If <i>PG</i> is a negative number, then a standard INQUIRY is performed. This can be used to override some guessing logic associated with the <i>--inhex=FN</i> option. <br/> If <i>PG</i> is not found in the 'Supported VPD pages' VPD page (0x0) then EDOM is returned. To bypass this check use the <i>--force</i> option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress the amount of decoding and error output.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>in the absence of <i>--inhex=FN</i> then the output response is in binary. The output should be piped to a file or another utility when this option is used. The binary is sent to stdout, and errors are sent to stderr. <br/> If used with <i>--inhex=FN</i> then the contents of <i>FN</i> is treated as binary.</dd> 
<dt><b>-Q</b>, <b>--sinq_inraw</b>=<i>RFN</i></dt> 
<dd>where <i>RFN</i> is a filename containing binary standard INQUIRY response data that matches either <i>DEVICE</i> or <i>FN</i>. Linux places this standard INQUIRY response in its sysfs pseudo filesystem. A typical location is at /sys/class/scsi_device/&lt;hctl&gt;/device/inquiry where &lt;hctl&gt; is a four part numeric tuple separated by colons. This tuple distinguishes the device from any others on the system. Linux also places some VPD page responses in binary in the same directory with names like &quot;vpd_pg83&quot; where the last two digits form the hexadecimal VPD page number whose binary contents are therein. <br/> Some VPD pages (e.g. the Extended Inquiry VPD page) depend on knowing the settings in the standard INQUIRY response to interpret the fields in that VPD page. This option together with the <i>--all</i>, <i>--examine</i> or <i>--page=PG</i> allows this utility to process both the standard INQUIRY response and VPD pages in the same invocation. <br/> The <i>--raw</i> option has no effect on this option. The <i>DEVICE</i> argument may be given with this option.</dd> 
<dt><b>-s</b>, <b>--vendor</b></dt> 
<dd>output a standard INQUIRY response's vendor specific fields from offset 36 to 55 in ASCII. When used twice (i.e. '-ss') also output the vendor specific field from offset 96 in ASCII. This is only done if the data passes some simple sanity checks.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd> 
<dt><b>-e</b>, <b>--vpd</b></dt> 
<dd>set the Enable Vital Product Data (EVPD) bit (defaults to clear(0)). Used in conjunction with the <i>--page=PG</i> option where <i>PG</i> specifies the VPD page number to query. If the <i>--page=PG</i> is not given then <i>PG</i> defaults to zero which is the &quot;Supported VPD pages&quot; VPD page.</dd>
</dl> <h2>NOTES</h2>
<p>Some devices with weak SCSI command set implementations lock up when they receive commands they don't understand (and some lock up if they receive response lengths that they don't expect). Such devices need to be treated carefully, use the '--len=36' option. Without this option this utility will issue an initial standard INQUIRY requesting 36 bytes of response data. If the device indicates it could have supplied more data then a second INQUIRY is issued to fetch the longer response. That second command may lock up faulty devices.</p>
<p>ATA or ATAPI devices that use a SCSI to ATA Translation layer (see SAT at www.t10.org) may support the SCSI ATA INFORMATION VPD page. This returns the IDENTIFY (PACKET) DEVICE response amongst other things. The ATA Information VPD page can be fetched with '--page=ai'.</p>
<p>In the INQUIRY standard response there is a 'MultiP' flag which is set when the device has 2 or more ports. Some vendors use the preceding vendor specific ('VS') bit to indicate which port is being accessed by the INQUIRY command (0 -&gt; relative port 1 (port &quot;a&quot;), 1 -&gt; relative port 2 (port &quot;b&quot;)). When the 'MultiP' flag is set, the preceding vendor specific bit is shown in parentheses. SPC-3 compliant devices should use the device identification VPD page (0x83) to show which port is being used for access and the SCSI ports VPD page (0x88) to show all available ports on the device.</p>
<p>In the 2.4 series of Linux kernels the <i>DEVICE</i> must be a SCSI generic (sg) device. In the 2.6 series and later block devices (e.g. disks and ATAPI DVDs) can also be specified. For example &quot;sg_inq /dev/sda&quot; will work in the 2.6 series kernels. From lk 2.6.6 other SCSI &quot;char&quot; device names may be used as well (e.g. &quot;/dev/st0m&quot;).</p>
<p>The number of bytes output by <i>--hex</i> and <i>--raw</i> is 36 bytes or the number given to <i>--len=LEN</i> (or <i>--maxlen=LEN</i>). That number is reduced if the &quot;resid&quot; returned by the HBA indicates less bytes were sent back from <i>DEVICE</i>.</p>
<p>The <i>DEVICE</i> is opened with a read-only flag (e.g. in Unix with the O_RDONLY flag).</p> <h2>ATA DEVICES</h2>
<p>There are two major types of ATA devices: non-packet devices (e.g. ATA disks) and packet devices (ATAPI). The majority of ATAPI devices are CD/DVD/BD drives in which the ATAPI transport carries the MMC set (i.e. a SCSI command set). Further, both types of ATA devices can be connected to a host computer via a &quot;SCSI&quot; (or some other) transport. When an ATA disk is controlled via a SCSI (or non-ATA) transport then two approaches are commonly used: tunnelling (e.g. STP in Serial Attached SCSI (SAS)) or by emulating a SCSI device (e.g. with a SCSI to ATA translation layer, see SAT at www.t10.org ). Even when the physical transport to the host computer is ATA (especially in the case of SATA) the operating system may choose to put a SAT layer in the driver &quot;stack&quot; (e.g. libata in Linux).</p>
<p>The main identifying command for any SCSI device is an INQUIRY. The corresponding command for an ATA non-packet device is IDENTIFY DEVICE while for an ATA packet device it is IDENTIFY PACKET DEVICE.</p>
<p>When this utility is invoked for an ATAPI device (e.g. a CD/DVD/BD drive with &quot;sg_inq /dev/hdc&quot;) then a SCSI INQUIRY is sent to the device and if it responds then the response to decoded and output and this utility exits. To see the response for an ATA IDENTIFY PACKET DEVICE command add the <i>--ata</i> option (e.g. &quot;sg_inq --ata /dev/hdc).</p>
<p>This utility doesn't decode the response to an ATA IDENTIFY (PACKET) DEVICE command, hdparm does a good job at that. The '-HHH' option has been added for use with either the '--ata' or '--page=ai' option to produce a format acceptable to &quot;hdparm --Istdin&quot;. An example: 'sg_inq --ata -HHH /dev/hdc | hdparm --Istdin'. See hdparm.</p> <h2>NVME DEVICES</h2>
<p>Currently these device are typically SSDs (Solid State Disks) directly connected to a PCIe connector or via a specialized connector such as a M2 connector. Linux and FreeBSD treat NVMe storage devices as separate from SCSI storage with device names like /dev/nvme0n1 (in Linux) and /dev/nvme0ns1 (in FreeBSD). The NVM Express group has a document titled &quot;NVM Express: SCSI Translation Reference&quot; which defines a partial &quot;SCSI to NVMe Translation Layer&quot; often known by its acronym: SNTL.</p>
<p>On operating systems where it is supported by this package, this utility will detect NVMe storage devices directly connected and send an Identify controller NVMe Admin command and decode its response. A NVMe controller is architecturally similar to a SCSI target device. If the NVMe <i>DEVICE</i> indicates a namespace then an Identify namespace NVMe Admin command is sent to that namespace and its response is decoded. Namespaces are numbered sequentially starting from 1. Namespaces are similar to SCSI Logical Units and their identifiers (nsid_s) can be thought of as SCSI LUNs. In the Linux and FreeBSD example device names above the &quot;n1&quot; and the &quot;ns1&quot; parts indicate nsid 1 . If no namespace is given in the <i>DEVICE</i> then all namespaces found in the controller are sent Identify namespace commands and the responses are decoded.</p>
<p>To get more details in the response use the <i>--long</i> option. To only get the controller's Identify decoded use the <i>--only</i> option.</p>
<p>It is possible that even though the <i>DEVICE</i> presents as a NVMe device, it has a SNTL and accepts SCSI commands. In this case to send a SCSI INQUIRY command (and fetch its VPD pages) use the <a href="/docs/linux/man/8-sg_vpd/">sg_vpd</a>(8) utility.</p> <h2>SG_INQ and SG_VPD</h2>
<p>Both these utilities have much in common since VPD pages are fetched with the SCSI INQUIRY command. As more VPD pages have been added (and existing pages expanded) the newer ones were only decoded with sg_vpd. Recently with the optional JSON output work, it was decided to place all VPD page decoding in a source file called sg_vpd_common.c that is linked in by both sg_inq and sg_vpd.</p>
<p>This means that the VPD page decoding capabilities of both sg_inq and sg_vpd will be the same. Their default actions remain as they were, namely when sg_inq is used without command line options, it decodes the &quot;standard INQUIRY data format&quot; (usually called the &quot;standard INQUIRY response&quot;) response while when sg_vpd is used without options, it decodes the &quot;Supported VPD pages&quot; VPD page.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_inq is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-36</b></dt> 
<dd>only requests 36 bytes of response data for an INQUIRY. Furthermore even if the device indicates in its response it can supply more data, a second (longer) INQUIRY is not performed. This is a paranoid setting. Equivalent to '--len=36' in the OPTIONS section.</dd> 
<dt><b>-a</b></dt> 
<dd>fetch the ATA Information VPD page [0x89]. Equivalent to '--page=ai' in the OPTIONS section. This page is defined in SAT (see at www.t10.org).</dd> 
<dt><b>-A</b></dt> 
<dd>Assume given <i>DEVICE</i> is an ATA or ATAPI device. Equivalent to <i>--ata</i> in the OPTIONS section.</dd> 
<dt><b>-b</b></dt> 
<dd>decodes the Block Limits VPD page [0xb0]. Equivalent to '--page=bl' in the OPTIONS section. This page is defined in SBC-2 (see www.t10.org) and later.</dd> 
<dt><b>-B</b>=<i>0|1</i></dt> 
<dd>equivalent to <i>--block=0|1</i> in OPTIONS section.</dd> 
<dt><b>-c</b></dt> 
<dd>set the Command Support Data (CmdDt) bit (defaults to clear(0)). Used in conjunction with the <i>-p=VPD_PG</i> option to specify the SCSI command opcode to query. Equivalent to <i>--cmddt</i> in the OPTIONS section.</dd> 
<dt><b>-cl</b></dt> 
<dd>lists the command data for all supported commands (followed by the command name) by looping through all 256 opcodes. This option uses the CmdDt bit which is now obsolete. See the <a href="/docs/linux/man/8-sg_opcodes/">sg_opcodes</a>(8) utility. Equivalent to '--cmddt --cmddt' in the OPTIONS section.</dd> 
<dt><b>-d</b></dt> 
<dd>decodes depending on context. If <i>-e</i> option is given, or any option that implies <i>-e</i> (e.g. '-i' or '-p=80'), then this utility attempts to decode the indicated VPD page. Otherwise the version descriptors (if any) are listed following a standard INQUIRY response. In the version descriptors sense, equivalent to <i>--descriptors</i> in the OPTIONS section.</dd> 
<dt><b>-e</b></dt> 
<dd>enable (i.e. sets) the Vital Product Data (EVPD) bit (defaults to clear(0)). Used in conjunction with the <i>-p=VPD_PG</i> option to specify the VPD page to fetch. If <i>-p=VPD_PG</i> is not given then VPD page 0 (list supported VPD pages) is assumed.</dd> 
<dt><b>-f</b></dt> 
<dd>Equivalent to <i>--force</i> in the OPTIONS section.</dd> 
<dt><b>-h</b></dt> 
<dd>outputs INQUIRY response in hex rather than trying to decode it. Equivalent to <i>--hex</i> in the OPTIONS section.</dd> 
<dt><b>-H</b></dt> 
<dd>same action as <i>-h</i>. Equivalent to <i>--hex</i> in the OPTIONS section.</dd> 
<dt><b>-i</b></dt> 
<dd>decodes the Device Identification VPD page [0x83]. Equivalent to <i>--id</i> in the OPTIONS section. This page is made up of several &quot;designation descriptors&quot;. If <i>-h</i> is given then each descriptor header is decoded and the identifier itself is output in hex. To see the whole VPD 0x83 page response in hex use '-p=83 -h'.</dd> 
<dt><b>-I</b>=<i>FN</i></dt> 
<dd>equivalent to <i>--inhex=FN</i> in the OPTIONS section.</dd> 
<dt><b>-j[</b>=<i>JO]</i></dt> 
<dd>equivalent to <i>--json[=JO]</i> in the OPTIONS section.</dd> 
<dt><b>-l</b>=<i>LEN</i></dt> 
<dd>equivalent to <i>--len=LEN</i> in the OPTIONS section.</dd> 
<dt><b>-L</b></dt> 
<dd>equivalent to <i>--long</i> in the OPTIONS section.</dd> 
<dt><b>-m</b></dt> 
<dd>decodes the Management network addresses VPD page [0x85]. Equivalent to '--page=mna' in the OPTIONS section.</dd> 
<dt><b>-M</b></dt> 
<dd>decodes the Mode page policy VPD page [0x87]. Equivalent to '--page=mpp' in the OPTIONS section.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-o</b></dt> 
<dd>equivalent to <i>--only</i> in the OPTIONS section.</dd> 
<dt><b>-p</b>=<i>VPD_PG</i></dt> 
<dd>used in conjunction with the <i>-e</i> or <i>-c</i> option. If neither given then the <i>-e</i> option assumed. When the <i>-e</i> option is also given (or assumed) then the argument to this option is the VPD page number. The argument is interpreted as hexadecimal and is expected to be in the range 0 to ff inclusive. Only VPD page 0 is decoded and it lists supported VPD pages and their names (if known). To decode the mandatory device identification page (0x83) use the <i>-i</i> option. A now obsolete usage is when the <i>-c</i> option is given in which case the argument to this option is assumed to be a command opcode number. Recent SCSI draft standards have moved this facility to a separate command (see <a href="/docs/linux/man/8-sg_opcodes/">sg_opcodes</a>(8)). Defaults to 0 so if <i>-e</i> is given without this option then VPD page 0 is output.</dd> 
<dt><b>-P</b></dt> 
<dd>decodes the Unit Path Report VPD page [0xc0] which is EMC specific. Equivalent to '--page=upr' in the OPTIONS section.</dd> 
<dt><b>-r</b></dt> 
<dd>outputs the response in binary to stdout. Equivalent to <i>--raw</i> in the OPTIONS section. Can be used twice (i.e. '-rr' (and '-HHH' has same effect)) and if used with the <i>-A</i> or <i>-a</i> option yields output with the same format as &quot;cat /proc/ide/hd&lt;x&gt;/identify&quot; so that it can then be piped to &quot;hdparm --Istdin&quot;.</dd> 
<dt><b>-s</b></dt> 
<dd>decodes the SCSI Ports VPD page [0x88]. Equivalent to '--page=sp' in the OPTIONS section.</dd> 
<dt><b>-u</b></dt> 
<dd>equivalent to '--export' in the OPTIONS section.</dd> 
<dt><b>-v</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd> 
<dt><b>-x</b></dt> 
<dd>decodes the Extended INQUIRY data VPD [0x86] page. Equivalent to '--page=ei' in the OPTIONS section.</dd> 
<dt><b>-?</b></dt> 
<dd>output usage message and exit. Ignore all other parameters.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples in this page use Linux device names. For suitable device names in other supported Operating Systems see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>To view the standard inquiry response use without options:</p>
<p> <br/> sg_inq /dev/sda</p>
<p>Some SCSI devices include version descriptors indicating the various SCSI standards and drafts they support. They can be viewed with:</p>
<p> <br/> sg_inq -d /dev/sda</p>
<p>Modern SCSI devices include Vital Product Data (VPD)pages which can be viewed with the SCSI INQUIRY command. To list the supported VPD pages (but not their contents) try:</p>
<p> <br/> sg_inq -e /dev/sda</p>
<p>In Linux, binary images of some important VPD page responses (e.g. 0, 80h and 83h) are cached in files within the sysfs pseudo file system. Since VPD pages hardly ever change their contents, decoding those files will give the same output as probing the device with the added benefit that decoding those files doesn't need root permissions. If /dev/sg3 is a disk at 2:0:0:0 , then these three invocations should result in the same output:</p>
<p> <br/> sg_inq --raw --inhex=/sys/class/scsi_generic/sg3/device/vpd_pg83</p>
<p> <br/> sg_inq -rI /sys/class/scsi_generic/sg3/device/vpd_pg83</p>
<p> <br/> sg_inq -r -I /sys/class/scsi_disk/2:0:0:0/device/vpd_pg83</p>
<p>Without the <i>--raw</i> option, the <i>--inhex=FN</i> option would expect the contents of those files to be hexadecimal. vpd_pg83 contains the response (in binary) to the Device Identification VPD page whose page number is 83h (i.e. hexadecimal).</p>
<p>Some VPD pages can be read with the sg_inq utility but a newer utility called sg_vpd specializes in showing their contents. The sdparm utility can also be used to show the contents of VPD pages.</p>
<p>Further examples of sg_inq together with some typical output can be found on https://sg.danny.cz/sg/sg3_utils.html web page.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2 or the BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sg_opcodes/">sg_opcodes</a>(8), <a href="/docs/linux/man/8-sg_vpd/">sg_vpd</a>(8), <a href="/docs/linux/man/8-sg_logs/">sg_logs</a>(8), <a href="/docs/linux/man/8-sg_modes/">sg_modes</a>(8), <a href="/docs/linux/man/8-sg_decode_sense/">sg_decode_sense</a>(8),</b> <b><a href="/docs/linux/man/8-sdparm/">sdparm</a>(8), <a href="/docs/linux/man/8-hdparm/">hdparm</a>(8),sgdiag(scsirastools)</b></p>
