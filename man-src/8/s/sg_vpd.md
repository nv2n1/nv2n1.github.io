---
title: "sg_vpd(8)"
name: "sg_vpd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_vpd/"
description: "sg_vpd – fetch SCSI VPD page and/or decode its response"
---

<p>sg_vpd – fetch SCSI VPD page and/or decode its response</p> <h2>SYNOPSIS</h2>
<pre><code>sg_vpd [--all] [--enumerate]
    [--examine] [--force] [--help] [--hex]
    [--ident] [--inhex=FN] [--json[=JO]]
    [--js-file=JFN] [--long] [--maxlen=LEN]
    [--page=PG] [--quiet] [--raw] [--sinq_inraw=RFN]
    [--vendor=VP] [--verbose] [--version]
  [DEVICE]</code></pre><h2>DESCRIPTION</h2>
<p>This utility, when <i>DEVICE</i> is given, fetches a Vital Product Data (VPD) page and decodes it or outputs it in ASCII hexadecimal or binary. VPD pages are fetched with a SCSI INQUIRY command.</p>
<p>Alternatively the <i>--inhex=FN</i> option can be given. In this case <i>FN</i> is assumed to be a file name ('-' for stdin) containing ASCII hexadecimal representing a VPD page response. If the <i>--raw</i> option is also given then binary input is assumed (rather than ASCII hexadecimal).</p>
<p>Probably the most important page is the Device Identification VPD page (page number: 0x83). Since SPC-3, support for this page has been flagged as mandatory. This page can be fetched by using the <i>--ident</i> option.</p>
<p>The reference document used for interpreting VPD pages (and the INQUIRY standard response) is T10/BSR INCITS 566 Revision 6 which is draft SPC-6 dated 22 October 2021. It can be found at https://www.t10.org .</p>
<p>When no options are given, other than a <i>DEVICE</i>, then the &quot;Supported VPD pages&quot; (0x0) VPD page is fetched and decoded.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>decode all VPD pages. When used with <i>DEVICE</i> the pages to be decoded are found in the &quot;Supported VPD pages&quot; VPD page. Pages that cannot be decoded are displayed in hex; add the <i>--long</i> option to have ASCII displayed to the right of each line of hex. <br/> If this option is used with the <i>--inhex=FN</i> option then the file <i>FN</i> is assumed to contain 1 or more VPD pages (in ASCII hex or binary). Decoding continues until the file is exhausted (or an error occurs). Sanity checks are applied on each VPD page's length and the ascending order of VPD page numbers (required by SPC-4) so bad data may be detected. <br/> If the <i>--page=PG</i> option is also given then no VPD page whose page number is greater than <i>PG</i> (or its numeric equivalent) is decoded.</dd> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>list the names of the known VPD pages, first the standard pages (i.e. those defined by T10), then the vendor specific pages. Each group is sorted in abbreviation order. The <i>DEVICE</i> and most other options are ignored and this utility exits after listing the VPD page names. May be used together with <i>--page=PG</i> where <i>PG</i> is numeric. If so, it searches for the summary lines of all VPD pages whose number matches <i>PG</i>. May be used with <i>--vendor=VP</i> to restrict output to known vendor specific pages for vendor/product <i>VP</i>.</dd> 
<dt><b>-E</b>, <b>--examine</b></dt> 
<dd>scan part of all of the VPD space (page numbers 0x0 to 0xff) and output any pages found. If this option is given once, the scan starts at page 0x80; if it is given twice, the scan starts at 0x0; and if given three times the scan starts at 0xc0. This option takes no notice of the contents of VPD page 0x0 which should contain a list of all supported VPD pages. Some vendors either forget to list some standard pages or perhaps purposely don't list vendor specific pages which are in the range 0xc0 to 0xff. <br/> If the <i>--page=PG</i> option is not given then the scan finishes at page 0xff. if the <i>--page=PG</i> option is given then the scan finishes at page <i>PG</i>. A check is made before the scan to make sure the start page is less than or equal to the finish page; if not the start and finish page numbers are swapped. <br/> The sdparm utility which lists mode and VPD pages also has a <b>--examine</b> option will similar functionility. Note that T10 has changed most of the pages that list supported pages (e.g. VPD, mode and log pages; supported commands) to add the weasel words &quot;may or may not list all ...&quot;.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>As a sanity check, the normal action when fetching VPD pages other than page 0x0 (the &quot;Supported VPD pages&quot; VPD page), is to first fetch page 0x0 and only if the requested page is one of the supported pages, to go ahead and fetch the requested page. <br/> When this option is given, skip checking of VPD page 0x0 before accessing the requested VPD page. The prior check of VPD page 0x0 is known to crash certain USB devices, so use with care.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>outputs the usage message summarizing command line options then exits. Ignores <i>DEVICE</i> if given.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>outputs the requested VPD page in ASCII hexadecimal. Can be used multiple times, see section on the ATA information vpd page. <br/> To generate output suitable for placing in a file that can be used by a later invocation with the <i>--inhex=FN</i> option, use the '-HHHH' option (e.g. 'sg_vpd -p di -HHHH /dev/sg3 &gt; dev_id.hex'). The reason '-HHHH' is used is to flag that unadorned hexadecimal (without other text or address offsets) is sent to stdout.</dd> 
<dt><b>-i</b>, <b>--ident</b></dt> 
<dd>decode the device identification (0x83) VPD page. When used once this option has the same effect as '--page=di'. When use twice then the short form of the device identification VPD page's logical unit designator is decoded. In the latter case this option has the same effect as '--quiet --page=di_lu'.</dd> 
<dt><b>-I</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd><i>FN</i> is expected to be a file name (or '-' for stdin) which contains ASCII hexadecimal or binary representing a VPD page (or a standard INQUIRY) response. This utility will then decode that response. It is preferable to also supply the <i>--page=PG</i> option, if not this utility will attempt to guess which VPD page (or standard INQUIRY) the response is associated with. The hexadecimal should be arranged as 1 or 2 digits representing a byte each of which is whitespace or comma separated. Anything from and including a hash mark to the end of line is ignored. If the <i>--raw</i> option is also given then <i>FN</i> is treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>when decoding some VPD pages, give a little more output. For example the ATA Information VPD page only shows the signature (in hex) and the IDENTIFY (PACKET) DEVICE (in hex) when this option is given.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given (or <i>LEN</i> is zero) then 252 is used (apart from the ATA Information VPD page which defaults to 572) and, if the response indicates this value is insufficient, another INQUIRY command is sent with a larger value in the cdb's &quot;allocation length&quot; field. If this option is given and <i>LEN</i> is greater than 0 then only one INQUIRY command is sent. Since many simple devices implement the INQUIRY command badly (and do not support VPD pages) then the safest value to use for <i>LEN</i> is 36. See the <a href="/docs/linux/man/8-sg_inq/">sg_inq</a>(8) man page for the more information.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PG</i></dt> 
<dd>where <i>PG</i> is the VPD page to be decoded or output. The <i>PG</i> argument can either be an abbreviation, a number or a pair or numbers/abbreviations separated by a comma. The VPD page abbreviations can be seen by using the <i>--enumerate</i> option. If a number is given it is assumed to be decimal unless it has a hexadecimal indicator which is either a leading '0x' or a trailing 'h'. If one number is given then it is assumed to be a VPD page number. If two numbers (or abbreviations) are given then the second one is the same as <i>VP</i> (see the <i>--vendor=VP</i> option). If this option is not given (nor '-i', '-l' nor '-V') then the &quot;Supported VPD pages&quot; (0x0) VPD page is fetched and decoded. If <i>PG</i> is '-1' or 'sinq' then the standard INQUIRY response is output. This option may also be used with the <i>--enumerate</i> (see its description). <br/> If <i>PG</i> is not found in the 'Supported VPD pages' VPD page (0x0) then EDOM is returned. To bypass this check use the <i>--force</i> option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress the amount of decoding and error output.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>if not used with <i>--inhex=FN</i> then output requested VPD page in binary. The output should be piped to a file or another utility when this option is used. The binary is sent to stdout, and errors are sent to stderr. <br/> if used with <i>--inhex=FN</i> then the contents of <i>FN</i> is treated as binary.</dd> 
<dt><b>-Q</b>, <b>--sinq_inraw</b>=<i>RFN</i></dt> 
<dd>where <i>RFN</i> is a filename containing binary standard INQUIRY response data that matches either <i>DEVICE</i> or <i>FN</i>. Linux places this standard INQUIRY response in its sysfs pseudo filesystem. A typical location is at /sys/class/scsi_device/&lt;hctl&gt;/device/inquiry where &lt;hctl&gt; is a four part numeric tuple separated by colons. This tuple distinguishes the device from any others on the system. Linux also places some VPD page responses in binary in the same directory with names like &quot;vpd_pg83&quot; where the last two digits form the hexadecimal VPD page number whose binary contents are therein. <br/> Some VPD pages (e.g. the Extended Inquiry VPD page) depend on knowing the settings in the standard INQUIRY response to interpret the fields in that VPD page. This option together with the <i>--all</i>, <i>--examine</i> or <i>--page=PG</i> allows this utility to process both the standard INQUIRY response and VPD pages in the same invocation. <br/> The <i>--raw</i> option has no effect on this option. The <i>DEVICE</i> argument may be given with this option.</dd> 
<dt><b>-M</b>, <b>--vendor</b>=<i>VP</i></dt> 
<dd>where <i>VP</i> is a vendor (e.g. &quot;sea&quot; for Seagate) or vendor/product acronym (e.g. &quot;hp3par&quot; for the 3PAR array from HP). Many vendors have re-used the numbers at the beginning of the vendor specific VPD page range (e.g. page 0xc0) and this option is a way of selecting only those which are of interest. Using a <i>VP</i> of &quot;xxx&quot; will list the available acronyms. <br/> If this option is used with <i>--page=PG</i> and <i>PG</i> is an acronym then this option is ignored. If <i>PG</i> is a number (e.g. 0xc0) then <i>VP</i> is used to choose the which vendor specific page (e.g. sharing page number 0xc0) to decode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increases the level or verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>ATA INFORMATION VPD PAGE</h2>
<p>This VPD page (0x89 or 'ai') is defined by the SCSI to ATA Translation standard. It contains information about the SAT layer, the &quot;signature&quot; of the ATA device and the response to the ATA IDENTIFY (PACKET) DEVICE command. The latter part has 512 bytes of identity, capability and settings data which the hdparm utility is capable of decoding (so this utility doesn't decode it).</p>
<p>To unclutter the output for this page, the signature and the IDENTIFY (PACKET) DEVICE response are not output unless the <i>--long</i> option (or <i>--hex</i> or <i>--raw</i>) are given. When the <i>--long</i> option is given the IDENTIFY (PACKET) DEVICE response is output as 256 (16 bit) words as is the fashion for ATA devices. To see that response as a string of bytes use the '-HH' option. To format the output suitable for hdparm to decode use either the '-HHH' or '-rr' option. For example if 'dev/sdb' is a SATA disk behind a SAT layer then this command: 'sg_vpd -p ai -HHH /dev/sdb | hdparm --Istdin' should decode the ATA IDENTIFY (PACKET) DEVICE response.</p> <h2>NOTES</h2>
<p>Since some VPD pages (e.g. the Extended INQUIRY page) depend on settings in the standard INQUIRY response, then the standard INQUIRY response is output as a pseudo VPD page when <i>PG</i> is set to '-1' or 'sinq'. Also the decoding of some fields (e.g. the Extended INQUIRY page's SPT field) is expanded when the '--long' option is given using the standard INQUIRY response information (e.g. the PDT and the PROTECT fields).</p>
<p>The <i>DEVICE</i> is opened with a read-only flag (e.g. in Unix with the O_RDONLY flag).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_vpd is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>EXAMPLES</h2>
<p>The examples in this page use Linux device names. For suitable device names in other supported Operating Systems see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>To see the VPD pages that a device supports, use with no options. The command line invocation is shown first followed by a typical response:</p>
<p> <br/> # sg_vpd /dev/sdb <br/> Supported VPD pages VPD page: <br/> Supported VPD pages [sv] <br/> Unit serial number [sn] <br/> Device identification [di] <br/> Extended inquiry data [ei] <br/> Block limits (SBC) [bl]</p>
<p>To see the VPD page numbers associated with each supported page then add the '--long' option to the above command line. To view a VPD page either its number or abbreviation can be given to the '--page=' option. The page name abbreviations are shown within square brackets above. In the next example the Extended inquiry data VPD page is listed:</p>
<p> <br/> # sg_vpd --page=ei /dev/sdb <br/> extended INQUIRY data VPD page: <br/> ACTIVATE_MICROCODE=0 SPT=0 GRD_CHK=0 APP_CHK=0 REF_CHK=0 <br/> UASK_SUP=0 GROUP_SUP=0 PRIOR_SUP=0 HEADSUP=1 ORDSUP=1 SIMPSUP=1 <br/> WU_SUP=0 CRD_SUP=0 NV_SUP=0 V_SUP=0 <br/> P_I_I_SUP=0 LUICLR=0 R_SUP=0 CBCS=0 <br/> Multi I_T nexus microcode download=0 <br/> Extended self-test completion minutes=0 <br/> POA_SUP=0 HRA_SUP=0 VSA_SUP=0</p>
<p>To check if any protection types are supported by a disk use the '--long' option on the Extended inquiry data VPD page:</p>
<p> <br/> # sg_vpd --page=ei --long /dev/sdb <br/> extended INQUIRY data VPD page: <br/> ACTIVATE_MICROCODE=0 <br/> SPT=1 [protection types 1 and 2 supported] <br/> GRD_CHK=1 <br/> ....</p>
<p>Search for the name (and acronym) of all pages that share VPD page number 0xb0 .</p>
<p> <br/> # sg_vpd --page=0xb0 --enumerate <br/> Matching standard VPD pages: <br/> bl 0xb0 Block limits (SBC) <br/> oi 0xb0 OSD information <br/> sad 0xb0 Sequential access device capabilities (SSC)</p>
<p>Some examples follow using the &quot;--all&quot; option. Send an ASCII hexadecimal representation of all VPD pages to a file:</p>
<p> <br/> # sg_vpd --all -HHHH /dev/sg3 &gt; all_vpds.hex</p>
<p>At some later time that file could be decoded with:</p>
<p> <br/> # sg_vpd --all --inhex=all_vpds.hex</p>
<p>To do the equivalent as the previous example but use a file containing binary:</p>
<p> <br/> # sg_vpd --all --raw /dev/sg3 &gt; all_vpds.bin <br/> # sg_vpd --all --raw --inhex=all_vpds.bin</p>
<p>Notice that &quot;--raw&quot; must be given with the second (--inhex) invocation to alert the utility that all_vpds.bin contains binary as it assumes ASCII hexadecimal by default. Next we only decode T10 specified VPD pages excluding vendor specific VPD pages that start at page number 0xc0:</p>
<p> <br/> # sg_vpd --all --page=0xbf --raw --inhex=all_vpds.bin</p>
<p>In Linux, binary images of some important VPD page responses (e.g. 0, 80h and 83h) are cached in files within the sysfs pseudo file system. Since VPD pages hardly ever change their contents, decoding those files will give the same output as probing the device with the added benefit that decoding those files doesn't need root permissions. The long and short forms are shown:</p>
<p> <br/> sg_vpd --raw --inhex=/sys/class/scsi_generic/sg3/device/vpd_pg83</p>
<p> <br/> sg_vpd -rI /sys/class/scsi_generic/sg3/device/vpd_pg83</p>
<p>If /dev/sg3 is a disk at 2:0:0:0 , then this invocation should give more verbose output but essentially the same as the previous two examples.</p>
<p> <br/> sg_vpd -v -r -I /sys/class/scsi_disk/2:0:0:0/device/vpd_pg83</p>
<p>Further examples can be found on the https://sg.danny.cz/sg/sg3_utils.html web page.</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq(sg3_utils), sg3_utils(sg3_utils), sdparm(sdparm), hdparm(hdparm)</b></p>
