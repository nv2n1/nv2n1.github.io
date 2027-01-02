---
title: "chkpib(1)"
name: "chkpib"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chkpib/"
description: "chkpib – Qualcomm Atheros PLC Parameter File Inspector"
---

<p>chkpib – Qualcomm Atheros PLC Parameter File Inspector</p>
 <h2>SYNOPSIS</h2>
<pre><code>chkpib [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The Qualcomm Atheros Parameter File Validator checks Qualcomm Atheros powerline parameter files for obvious errors, including obsolete format, wrong file size, bad checksums and read errors. It makes no attempt to check any internal information other than file length and checksum.</p>

<p>This program handles both the older <b>Thunderbolt</b> and <b>Lightning</b> and the newer <b>Panther</b> and <b>Lynx</b> parameter file formats. It validates files directly from disk and so it is slower than program <b>chkpib2</b> but needs less memory at runtime.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>m</b></dt> 
<dd>Display manifest content, if present. The manifest is a special module, included in some image chains, that contains useful information about the chain. This option suppresses the summary 'looks good' message.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses printing of progress messages.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information such as the PIB header for each file. This information can be used to confirm pib version and distinguish one PIB file from another.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a runtime parameter file. By convention, runtime parameter files have a <b>.pib</b> extention but this program does not enforce that convention.  </dd>
</dl> <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros parameter file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change parameter file structure or content or change the name or behavior of any program that inspects or changes parameter files, in future software releases without any obligation to notify or compensate users of such programs.</p>
 <h2>EXAMPLES</h2>
<p>The next example reads file <b>abc.pib</b> and validates it. The message shown indicates that the PIB version is recent, the file is the correct size, the checksum is valid computes and there are no read errors.</p>

<p> <br/> # chkpib abc.pib <br/> abc.pib looks good</p>

<p>The next example reads three files and reports on each one. You can suppress good news with the <b>-q</b> option. Remember that &quot;<b>looking good</b>&quot; does not mean &quot;<b>is good</b>&quot;.</p>

<p> <br/> # chkpib INT6400.pib AR7400.pib AR7420.pib <br/> INT6400.pib looks good <br/> AR7400.pib looks good <br/> AR7420.pib looks good</p>

<p>The next example reads three files and displays selected information about each one because option <b>-v</b> is present. Of course, program output could be piped to a file and used for documentation purposes.</p>

<p> <br/> # chkpib -v INT6400.pib AR7400.pib AR7420.pib <br/> ------- INT6400.pib ------- <br/> PIB 4-2 10888 bytes <br/> MAC 00:B0:52:BA:BE:00 <br/> DAK 68:9F:07:4B:8B:02:75:A2:71:0B:0B:57:79:AD:16:30 (HomePlugAV) <br/> NMK 50:D3:E4:93:3F:85:5B:70:40:78:4D:F8:15:AA:8D:B7 (HomePlugAV) <br/> NID B0:F2:E6:95:66:6B:03 <br/> NET Intellon Enabled Network <br/> MFG Intellon HomePlug AV Device <br/> USR Intellon Enabled Product <br/> CCo Auto <br/> MDU N/A <br/> ------- AR7400.pib ------- <br/> PIB 7-1 16352 bytes <br/> MAC 00:B0:52:00:00:08 <br/> DAK F0:84:B4:E8:F6:06:9F:F1:30:0C:9B:DB:81:23:67:FF (HomePlugAV0123) <br/> NMK 50:D3:E4:93:3F:85:5B:70:40:78:4D:F8:15:AA:8D:B7 (HomePlugAV) <br/> NID B0:F2:E6:95:66:6B:03 <br/> NET Atheros Enabled Network <br/> MFG Atheros HomePlug AV Device <br/> USR Intergalactic Software Pirates <br/> CCo Never <br/> MDU Slave <br/> ------- AR7420.pib ------- <br/> PIB 0-2 10904 bytes <br/> MAC 00:B0:52:00:00:01 <br/> DAK 68:9F:07:4B:8B:02:75:A2:71:0B:0B:57:79:AD:16:30 (HomePlugAV) <br/> NMK 50:D3:E4:93:3F:85:5B:70:40:78:4D:F8:15:AA:8D:B7 (HomePlugAV) <br/> NID B0:F2:E6:95:66:6B:03 <br/> NET Atheros Enabled Network <br/> MFG Atheros HomePlug AV Device <br/> USR Atheros Enabled Product <br/> CCo Auto <br/> MDU N/A</p>

<p>This example prints the manifest found inside newer parameter files. This can be used to distinguish parameter files from firmware files, determine exact firmware or parameter file revisions and so forth. Observe that we specified several files on the command line but only one file, <b>AR7420.pib</b>, contained a manifest.</p>

<p> <br/> # chkpib -m INT6400.pib AR7400.pib AR7420.pib <br/> ------- AR7420.pib (0) ------- <br/> Signature: 1234ABCD <br/> Hardware Compatibility: AR74200 <br/> Chain Major Version: 0 <br/> Chain Minor Version: 1 <br/> Chain Type: Parameter Block <br/> Build Major Version: 0 <br/> Build Minor Version: 0 <br/> Build Type: Special <br/> Manifest Version: 1 <br/> Build Number: 0 <br/> Build Date: 20110811 <br/> Build Time: 203853 <br/> Device Type: 29728 <br/> Build Hostname: TOR-SW-SIM04 <br/> Build Username: buildbot <br/> Build Description: Custom <br/> Build Version String: AR-7420-FW-0_0-0_2-20110811:203853-buildbot:TOR-SW-SIM04-1-0_1</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Nathaniel Houghton</p>
