---
title: "lsscsi(8)"
name: "lsscsi"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsscsi/"
description: "lsscsi – list SCSI devices (or hosts) and their attributes"
---

<p>lsscsi &#8211; list SCSI devices (or hosts) and their attributes</p>
<h2>Synopsis</h2>
<p><code>lsscsi</code> [<i>--classic</i>] [<i>--device</i>] [<i>--generic</i>] [<i>--help</i>] [<i>--hosts</i>] [<i>--kname</i>] [<i>--list</i>] [<i>--lunhex</i>] [<i>--long</i>] [<i>--protection</i>] [<i>--protmode</i>] [<i>--scsi_id</i>] [<i>--size</i>] [<i>--sysfsroot=PATH</i>] [<i>--transport</i>] [<i>--unit</i>] [<i>--verbose</i>] [<i>--version</i>] [<i>--wwn</i>] [<i>H:C:T:L</i>]</p>
<h2>Description</h2>
<p>Uses information in sysfs (Linux kernel series 2.6 and later) to list SCSI devices (or hosts) currently attached to the system. Options can be used to control the amount and form of information provided for each device. </p>
<p> If a <i>H:C:T:L</i> argument is given then it acts as a filter and only devices that match it are listed. The colons don&#8217;t have to be present, and &#8216;-&#8216;, &#8216;*&#8217;, &#8216;?&#8217; or missing arguments at the end are interpreted as wildcards. The default is &#8216;*:*:*:*&#8217; which means to match devices (i.e. Logical Units). Any filter string using &#8216;*&#8217; of &#8216;?&#8217; should be surrounded by single or double quotes to stop shell expansions. If &#8216;-&#8216; is used as a wildcard then the whole filter argument should be prefixed by &#8216;&#8211; &#8216; to tell this utility there are no more options on the command line to be interpreted. A leading &#8216;[&#8216; and trailing &#8216;]&#8217; are permitted (e.g. &#8216;[1:0:0]&#8217; matches all LUNs on 1:0:0). May also be used to filter <i>--hosts</i> in which case only the <i>H</i> is active and may be either a number or in the form &quot;host&lt;n&gt;&quot; where &lt;n&gt; is a host number. </p>
<p> By default in this utility device node names (e.g. &quot;/dev/sda&quot; or &quot;/dev/root_disk&quot;) are obtained by noting the major and minor numbers for the listed device obtained from sysfs (e.g. the contents of &quot;/sys/block/sda/dev&quot;) and then looking for a match in the &quot;/dev&quot; directory. This &quot;match by major and minor&quot; will allow devices that have been given a different name by udev (for example) to be correctly reported by this utility. </p>
<p> In some situations it may be useful to see the device node name that Linux would produce by default, so the <i>--kname</i> option is provided. An example of where this may be useful is kernel error logs which tend to report disk error messages using the disk&#8217;s default kernel name.</p>
<h2>Options</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl>
<dt><code>-c</code>, <code>--classic</code></dt>
<dd>The output is similar to that obtained from &#8216;cat /proc/scsi/scsi&#8217;</dd>
<dt><code>-d</code>, <code>--device</code></dt>
<dd>After outputting the (probable) SCSI device name the device node major and minor numbers are shown in brackets (e.g. &quot;/dev/sda[8:0]&quot;).</dd>
<dt><code>-g</code>, <code>--generic</code></dt>
<dd>Output the SCSI generic device file name. Note that if the sg driver is a module it may need to be loaded otherwise &#8216;-&#8216; may appear.</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd>Output the usage message and exit.</dd>
<dt><code>-H</code>, <code>--hosts</code></dt>
<dd>List the SCSI hosts currently attached to the system. If this option is not given then SCSI devices are listed.</dd>
<dt><code>-k</code>, <code>--kname</code></dt>
<dd>Use Linux default algorithm for naming devices (e.g. block major 8, minor 0 is &quot;/dev/sda&quot;) rather than the &quot;match by major and minor&quot; in the &quot;/dev&quot; directory as discussed above.</dd>
<dt><code>-L</code>, <code>--list</code></dt>
<dd>Output additional information in &lt;attribute_name&gt;=&lt;value&gt; pairs, one pair per line preceded by two spaces. This option has the same effect as &#8216;-lll&#8217;.</dd>
<dt><code>-l</code>, <code>--long</code></dt>
<dd>Output additional information for each SCSI device (host). Can be used multiple times for more output in which case the shorter option form is more convenient (e.g. &#8216;-lll&#8217;). When used three times (i.e. &#8216;-lll&#8217;) outputs SCSI device (host) attributes one per line; preceded by two spaces; in the form &quot;&lt;attribute_name&gt;=&lt;value&gt;&quot;.</dd>
<dt><code>-x</code>, <code>--lunhex</code></dt>
<dd>when this option is used once the LUN in the tuple (at the start of each device line) is shown in &quot;T10&quot; format which is up to 16 hexadecimal digits. It is prefixed by &quot;0x&quot; to distinguish the LUN from the decimal value shown in the absence of this option. Also hierarchal LUNs are shown with a &quot;_&quot; character separating the levels. For example the two level LUN: 0x0355006600000000 will appear as 0x0355_0066. If this option is given twice (e.g. using the short form: &#8216;-xx&#8217;) then the full 16 hexadecimal digits are shown for each LUN, prefixed by &quot;0x&quot;.</dd>
<dt><code>-p</code>, <code>--protection</code></dt>
<dd>Output target (DIF) and initiator (DIX) protection types.</dd>
<dt><code>-P</code>, <code>--protmode</code></dt>
<dd>Output effective protection information mode for each disk device.</dd>
<dt><code>-i</code>, <code>--scsi_id</code></dt>
<dd>outputs the udev derived matching id found in /dev/disk/by-id/scsi* . This is only for disk (and disk like) devices. If no match is found then &quot;dm-uuid-mpath*&quot; and &quot;usb*&quot; are searched in the same directory. If there is still no match then the /sys/class/block/&lt;disk&gt;/holders directory is searched. The matching id is printed following the device name (e.g. /dev/sdc) and if there is no match &quot;-&quot; is output.</dd>
<dt><code>-s</code>, <code>--size</code></dt>
<dd>Print disk capacity in human readable form.</dd>
<dt><code>-t</code>, <code>--transport</code></dt>
<dd>Output transport information. This will be a target related information or, if <i>--hosts</i> is given, initiator related information. When used without <i>--list</i>, a name or identifier (or both) are output on a single line, usually prefixed by the type of transport. For devices this information replaces the normal vendor, product and revision strings. When the <i>--list</i> option is also given then additionally multiple lines of attribute_name=value pairs are output, each indented by two spaces. See the section on transports below.</dd>
<dt><code>-u</code>, <code>--unit</code></dt>
<dd>Output logical unit name, if available. If this option is given once or twice, then the 30 character field where the vendor, product and revision strings are usually placed is expanded to 32 characters and replaced by the logical unit name. The first found of the NAA, EUI-64 or SCSI name string is output unless a SCSI name string is found and the associated target port indicates the iSCSI protocol, in which case the SCSI name string is preferred.<br/>
 If the name cannot fit in the 32 character field then it is truncated to the right and a trailing &#8216;_&#8217; character is used to alert the reader to the truncation. The 32 character width is chosen since that is large enough to hold 16 byte NAA or EUI-64 identifiers. However SCSI name strings as used by iSCSI can be larger than that.<br/>
 If this option is used twice then this field is also 32 character wide. If the logical unit name cannot fit then it will be truncated to the left and a leading &#8216;_&#8217; character is used to alert the reader to the truncation.<br/>
 If this option is used three times the whole logical unit name is output, and any remaining output on that line is skipped.<br/>
 In order for this option to work, it needs a Linux kernel from and including 3.15 . It accesses the sysfs vpd_pg83 file for the device in question. Old SCSI and ATA (SATA) equipment may not provide this information. If it is provided by ATA (SATA) then it will be the WWN.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd>outputs directory names where information is found. Use multiple times for more output.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd>outputs version information then exits.</dd>
<dt><code>-w</code>, <code>--wwn</code></dt>
<dd>outputs the WWN for disks instead of manufacturer, model and revision (or instead of transport information). The World Wide Name (WWN) is typically 64 bits long (16 hex digits) but could be up to 128 bits long. To indicate the WWN is hexadecimal, it is prefixed by &quot;0x&quot;.</dd>
<dt><code>-y</code>, <code>--sysfsroot</code>=<i>PATH</i></dt>
<dd>assumes sysfs is mounted at PATH instead of the default &#8216;/sys&#8217; . If this option is given PATH should be an absolute path (i.e. start with &#8216;/&#8217;).</dd></dl>
<h2>Transports</h2>
<p>This utility lists SCSI devices which are known as logical units (LU) in the SCSI Architecture Model (ref: SAM-4 at <a rel="nofollow" href="http://www.t10.org)">http://www.t10.org)</a> or hosts when the <i>--hosts</i> option is given. A host is called an initiator in SAM-4. A SCSI command travels out via an initiator, across some transport to a target and then onwards to a logical unit. A target device may contain several logical units. A target device has one or more ports that can be viewed as transport end points. Each FC and SAS disk is a single target that has two ports and contains one logical unit. If both target ports on a FC or SAS disk are connected and visible to a machine, then lsscsi will show two entries. Initiators (i.e. hosts) also have one or more ports and some HBAs in Linux have a host entry per initiator port while others have a host entry per initiator device. </p>
<p> When the <i>--transport</i> option is given for devices (i.e. <i>--hosts</i> not given) then most of the information produced by lsscsi is associated with the target, or more precisely: the target port, through which SCSI commands pass that access a logical unit. </p>
<p> Typically this utility provides one line of output per &quot;device&quot; or host. Significantly more information can be obtained by adding the <i>--list</i> option. When used together with the <i>--transport</i> option, after the summary line, multiple lines of transport specific information in the form &quot;&lt;attribute_name&gt;=&lt;value&gt;&quot; are output, each indented by two spaces. Using a filter argument will reduce the volume of output if a lot of devices or hosts are present. </p>
<p> The transports that are currently recognized are: IEEE 1394, ATA, FC, iSCSI, SAS, SATA, SPI, SRP and USB. </p>
<p> For IEEE 1394 (a.k.a. Firewire and &quot;SBP&quot; when storage is involved), the EUI-64 based target port name is output when <i>--transport</i> is given, in the absence of the <i>--hosts</i> option. When the <i>--hosts</i> option is given then the EUI-64 initiator port name is output. Output on the summary line specific to the IEEE 1394 transport is prefixed by &quot;sbp:&quot;. </p>
<p> To detect ATA and SATA devices a crude check is performed on the driver name (after the checks for other transports are exhausted). Based on the driver name either the ATA or SATA transport type is chosen. Output on the summary line is either &quot;ata:&quot; or &quot;sata:&quot;. A search is made for an associated vpd_pg83 file in sysfs, if found it may contain the device&#8217;s WWN which is output if present. The WWN will not appear in Linux kernels before 3.15 and with old PATA and SATA devices. Most device and hosts flagged as &quot;ata:&quot; will use the parallel ATA transport (PATA). For SATA devices that are attached via a SAS expander, see the SAS paragraph below. </p>
<p> For Fibre Channel (FC) the port name and port identifier are output when <i>--transport</i> is given. In the absence of the <i>--hosts</i> option these ids will be for the target port associated with the device (logical unit) being listed. When the <i>--hosts</i> option is given then the ids are for the initiator port used by the host. Output on the summary line specific to the FC transport is prefixed by &quot;fc:&quot;. If FCoE (over Ethernet) is detected the prefix is changed to &quot;fcoe:&quot;. </p>
<p> For iSCSI the target port name is output when <i>--transport</i> is given, in the absence of the <i>--hosts</i> option. This is made up of the iSCSI name and the target portal group tag. Since the iSCSI name starts with &quot;iqn&quot; no further prefix is used. When the <i>--hosts</i> option is given then only &quot;iscsi:&quot; is output on the summary line. </p>
<p> For Serial Attached SCSI the SAS address of the target port (or initiator port if <i>--hosts</i> option is also given) is output. This will be a naa-5 address. For SAS HBAs and SAS targets (such as SAS disks and tape drives) the SAS address will be world wide unique. For SATA disks attached to a SAS expander, the expander provides the SAS address by adding a non zero value to its (i.e. the expander&#8217;s) SAS address (e.g. expander_sas_address + phy_id + 1). SATA disks directly attached to SAS HBAs seem to have an indeterminate SAS address. Output on the summary line specific to the SAS transport is prefixed by &quot;sas:&quot;. </p>
<p> For SATA devices, see the paragraph above on ATA devices. As noted in the previous paragraph, SATA devices attached to SAS expanders will display a manufactured SAS transport address (manufactured by the expander) rather than the SATA device&#8217;s WWN. </p>
<p> For the SCSI Parallel Interface (SPI) the target port identifier (usually a number between 0 and 15 inclusive) is output when <i>--transport</i> is given, in the absence of the <i>--hosts</i> option. When the <i>--hosts</i> option is given then only &quot;spi:&quot; is output on the summary line. </p>
<p> For the SCSI RDMA Protocol (SRP) the IB (InfiniBand) port&#8217;s GUID is given. As an example, it has a form like this: 0002:c903:00fa:abcd . </p>
<p> When a USB transport is detected, the summary line will contain &quot;usb:&quot; followed by a USB device name. The USB device name has the form &quot;&lt;b&gt;-&lt;p1&gt;[.&lt;p2&gt;[.&lt;p3&gt;]]:&lt;c&gt;.&lt;i&gt;&quot; where &lt;b&gt; is the USB bus number, &lt;p1&gt; is the port on the host. &lt;p2&gt; is a port on a host connected hub, if present. If needed &lt;p3&gt; is a USB hub port closer to the USB storage device. &lt;c&gt; refers to the configuration number while &lt;i&gt; is the interface number. There is a separate SCSI host for each USB (SCSI) target. A USB SCSI target may contain multiple logical units. Thus the same &quot;usb: &lt;device_name&gt;&quot; string appears for a USB SCSI host and all logical units that belong to the USB SCSI target associated with that USB SCSI host.</p>
<h2>Luns</h2>
<p>For historical reasons and as used by several other Unix based Operating Systems, Linux uses a tuple of integers to describe (a path to) a SCSI device (also know as a Logical Unit (LU)). The last element of that tuple is the so-called Logical Unit Number (LUN). And originally in SCSI a LUN was an integer, at first 3 bits long, then 8 then 16 bits. SCSI LUNs today (SAM-5 section 4.7) are 64 bits but SCSI standards now consider a LUN to be an array of 8 bytes. </p>
<p> Up until 2013, Linux mapped SCSI LUNs to a 32 bit integer by taking the first 4 bytes of the SCSI LUN and ignoring the last 4 bytes. Linux treated the first two bytes of the SCSI LUN as a unit (a word) and it became the least significant 16 bits in the Linux LUN integer. The next two bytes of the SCSI LUN became the upper 16 bits in the Linux LUN integer. The rationale for this was to keep commonly used LUNs small Linux LUN integers. The most common LUN (by far) in SCSI LUN (hex) notation is 00 00 00 00 00 00 00 00 and this becomes the Linux LUN integer 0. The next most common LUN is 00 01 00 00 00 00 00 00 and this becomes the Linux LUN integer 1. </p>
<p> In 2013 it is proposed to increase Linux LUNs to a 64 bit integer by extending the mapping outlined above. In this case all information that is possible to represent in a SCSI LUN is mapped a Linux LUN (64 bit) integer. And the mapping can be reversed without losing information. </p>
<p> This version of the utility supports both 32 and 64 bit Linux LUN integers. By default the LUN shown at the end of the tuple commencing each line is a Linux LUN as a decimal integer. When the <i>--lunhex</i> option is given then the LUN is in SCSI LUN format with the 8 bytes run together, with the output in hexadecimal and prefixed by &#8216;0x&#8217;. The LUN is decoded according to SAM-5&#8217;s description and trailing zeros (i.e. digits to the right) are not shown. So LUN 0 (i.e. 00 00 00 00 00 00 00 00) is shown as 0x0000 and LUN 65 (i.e. 00 41 00 00 00 00 00 00) is shown as 0x0041. If the <i>--lunhex</i> option is given twice then the full 64 bits (i.e. 16 hexadecimal digits) are shown. </p>
<p> If the <i>--lunhex</i> option is not given on the command line then the environment variable LSSCSI_LUNHEX_OPT is checked. If LSSCSI_LUNHEX_OPT is present then its associated value becomes the number of times the <i>--lunhex</i> is set internally. So, for example, &#8216;LSSCSI_LUNHEX_OPT=2 lsscsi&#8217; and &#8216;lsscsi -xx&#8217; are equivalent.</p>
<h2>Examples</h2>
<p>Information about this utility including examples can also be found at: <a rel="nofollow" href="http://sg.danny.cz/scsi/lsscsi.html">http://sg.danny.cz/scsi/lsscsi.html</a> .</p>
<h2>Notes</h2>
<p>Information for this command is derived from the sysfs file system, which is assumed to be mounted at /sys unless specified otherwise by the user. SCSI (pseudo) devices that have been detected by the SCSI mid level will be listed even if the required upper level drivers (i.e. sd, sr, st, osst or ch) have not been loaded. If the appropriate upper level driver has not been loaded then the device file name will appear as &#8216;-&#8216; rather than something like &#8216;/dev/st0&#8217;. Note that some devices (e.g. scanners and medium changers) do not have a primary upper level driver and can only be accessed via a SCSI generic (sg) device name. </p>
<p> Generic SCSI devices can also be accessed via the bsg driver in Linux. By default, the bsg driver&#8217;s device node names are of the form &#8216;/dev/bsg/<i>H:C:T:L</i>&#8216;. So, for example, the SCSI device shown by this utility on a line starting with the tuple &#8216;6:0:1:2&#8217; could be accessed via the bsg driver with the &#8216;/dev/bsg/6:0:1:2&#8217; device node name. </p>
<p> lsscsi version 0.21 or later is required to correctly display SCSI devices in Linux kernel 2.6.26 (and possibly later) when the CONFIG_SYSFS_DEPRECATED_V2 kernel option is not defined.</p>
<h2>Author</h2>
<p>Written by Doug Gilbert</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p>
<h2>Copyright</h2>
<p>Copyright &#169; 2003-2014 Douglas Gilbert<br/>
 This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>See Also</h2>
<p><code>lspci</code> <code>lsusb</code> </p>
