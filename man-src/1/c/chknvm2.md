---
title: "chknvm2(1)"
name: "chknvm2"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chknvm2/"
description: "chknvm2 – Qualcomm Atheros PLC Image File Validator"
---

<p>chknvm2 – Qualcomm Atheros PLC Image File Validator</p>
 <h2>SYNOPSIS</h2>
<pre><code>chknvm2 [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Check Atheros HomePlug AV firmware files for obvious errors, including obsolete format, incorrect file size, bad checksums and read errors. Make no attempt to check any internal information other than firmware header checksums, image lengths and image checksums. Optionally, display header and image information on stdout.</p>

<p>This program handles both the older <b>Thunderbolt</b> and <b>Lightning</b> and the newer <b>Panther</b> and <b>Lynx</b> firmware file formats. It validates files directly from memory and so it is faster than program <b>chknvm</b> but needs more memory at runtime.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>i</b></dt> 
<dd>Print revision string identity fields in fixed-width columns. This option is useful when searching .nvm folders for a specific build.  </dd> 
<dt>-<b>m</b></dt> 
<dd>Display manifest content, if present. The manifest is a special module, included in some image chains, that contains useful information about the chain. This option suppresses the summary 'looks good' message.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Print firmware revision string on stdout. This option automatically suppresses the summary 'looks good' message.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses printing of routine messages. Specifically, it suppresses the summary 'looks good' message.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information such as the image header for each image processed. This information can be used to distinguish one firmware file from another, if you know what to look for.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt><b>-</b>!<b>,--</b>version</dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros image file. By convention, Atheros Image files have a <b>.nvm</b> file extension but this program does not enforce this convention.  </dd>
</dl> <h2>DISCLAIMER</h2>
<p>Qualcomm Atheros firmware file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change firmware file structure or content or change the name or behavior of any program that inspects or changes firmware files, in future software releases without any obligation to notify or compensate users of such programs.</p>
 <h2>EXAMPLES</h2>
<p>This example reads file abc.nvm and validates it. The message shown indicates that the file is the correct length, image headers and images have the correct length and checksum and there are no read errors. The file can be have either the newer or older format.</p>

<p> <br/> # chknvm2 abc.nvm <br/> abc.nvm looks good</p>

<p>The following example reads three files in succession and reports on each one. You can suppress good news with the <b>-q</b> option.</p>

<p> <br/> # chknvm2 INT6400.nvm AR7400.nvm AR7420.nvm <br/> INT6400.nvm looks good <br/> AR7400.nvm looks good <br/> AR7420.nvm looks good</p>

<p>This next example prints the firmware revision string found inside older image files. The option can be used to identify the actual firmware image present when the filename has been changed. Newer image files have a manifest, instead. Observe that file <b>AR7420.nvm</b> shows no revision string since it is the newer image format where firmware images are compressed.</p>

<p> <br/> # chknvm2 -r INT6400.nvm AR7400.nvm AR7420.nvm <br/> INT6400.nvm (3) INT6000-MAC-4-1-4122-01-4020-20100219-FINAL <br/> AR7400.nvm (5) INT7400-MAC-7-0-7011-01-52-20110811-FINAL</p>

<p>The following example displays the firmware revision strings, from the last example, as fixed width columns. Observe that the external filename may, in some cases, not reflect the file content.</p>

<p> <br/> # chknvm2 -i INT6400.nvm AR7400.nvm AR7420.nvm <br/> INT6000 4020 20100219 4.1 INT6400.nvm (3) <br/> INT7400 0052 20110811 7.0 AR7400.nvm (5)</p>

<p>This example prints the manifest found inside newer firmware files. This can be used to distinguish firmware files from parameter files, determine exact firmware or parameter file revisions and so forth. Observe that we specified several files on the command line but only one file, <b>AR7420.nvm</b>, contained a mainfest.</p>

<p> <br/> # chknvm2 -m INT6400.nvm AR7400.nvm AR7420.nvm <br/> ------- AR7420.nvm (0) ------- <br/> Signature: 1234ABCD <br/> Hardware Compatibility: AR74200 <br/> Chain Major Version: 0 <br/> Chain Minor Version: 1 <br/> Chain Type: Firmware <br/> Build Major Version: 0 <br/> Build Minor Version: 0 <br/> Build Type: Special <br/> Manifest Version: 1 <br/> Build Number: 0 <br/> Build Date: 20110811 <br/> Build Time: 203853 <br/> Device Type: 29728 <br/> Build Hostname: TOR-SW-SIM04 <br/> Build Username: buildbot <br/> Build Description: Custom <br/> Build Version String: AR-7420-FW-0_0-0_2-20110811:203853-buildbot:TOR-SW-SIM04-1-0_1</p>
 <h2>SEE ALSO</h2>
<p><b>chknvm</b>(<b>1</b>), <b>chkpib</b>(<b>1</b>), <b>chkpib2</b>(<b>1</b>), <b>int6ktest</b>(7), <b>nvmmerge</b>(<b>1</b>), <b>nvmsplit</b>(<b>1</b>), <b>plctest</b>(<b>7)</b></p>
 <h2>CREDITS</h2><p> Charles Maier</p>
