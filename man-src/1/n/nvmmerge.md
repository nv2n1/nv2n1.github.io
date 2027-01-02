---
title: "nvmmerge(1)"
name: "nvmmerge"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvmmerge/"
description: "nvmmerge – Qualcomm Atheros PLC Firmware Image File Splicer"
---

<p>nvmmerge – Qualcomm Atheros PLC Firmware Image File Splicer</p>
 <h2>SYNOPSIS</h2>
<pre><code>nvmmerge [options] file [file] [...] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Combine multiple binary image files into a single Qualcomm Atheros binary image file, leaving the original files intact.</p>

<p>Qualcomm Atheros image files consist of a chain of image headers, each followed by an image block. Image blocks can contain data, applets or programs. Atheros software reads the header chain and decides which images to download and execute based on information in image headers. Tampering with image headers or images may void some contractual obligations made by Atheros.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>q</b></dt> 
<dd>Suppresses printing of routine messages. This option has no efect.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print input file names on stderr as they are merged.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a Qualcomm Atheros image file. By convention, these image files have a <b>.nvm</b> file extension but this program does not enforce that convention. Invalid image files will be rejected causing the output to be incomplete.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example combines three files, <b>abc-00.nvm</b>, <b>abc-01.nvm</b> and <b>abc-06.nvm</b> into one file <b>abc.nvm</b>. Option <b>-v</b> displays the input file names as they are merged. Program output is in binary format and so output should be directed to a file or pipe and not the console.</p>

<p> <br/> # nvmmerge -v abc-00.nvm abc-01.nvm abc-06.nvm &gt; abc.nvm <br/> nvmmerge: abc-00.nvm <br/> nvmmerge: abc-01.nvm <br/> nvmmerge: abc-06.nvm</p>
 <h2>DISCLAIMER</h2>
<p>Atheros image file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change file structure or content in future firmware releases without any obligation to notify or compensate users of this program. This program is reserved for use by Qualcomm Atheros Field Engineers. Use of this program may void certain contractual obligations made by Qualcomm Atheros.</p>
 <h2>SEE ALSO</h2>
<p><b>ampboot</b>(<b>1</b>), <b>amptest</b>(<b>1</b>), <b>amptool</b>(<b>1</b>), <b>chknvm</b>(<b>1</b>), <b>chknvm2</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6ktest</b>(<b>1</b>), <b>nvmsplit</b>(<b>1</b>), <b>plcboot</b>(<b>1</b>), <b>plctest</b>(<b>1</b>), <b>plctool</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
