---
title: "nvmsplit(1)"
name: "nvmsplit"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvmsplit/"
description: "nvmsplit – Qualcomm Atheros PLC Firmware Image File Slicer"
---

<p>nvmsplit – Qualcomm Atheros PLC Firmware Image File Slicer</p>
 <h2>SYNOPSIS</h2>
<pre><code>nvmsplit [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Extract all images from an Atheros binary image file, leaving the original files intact. Extracted images appear in files having the input file basename with sequence numbers indicating the relative position of the image within the original file. For example, image file <b>abc.nvm</b> might result in files <b>abc-00.nvm</b>, <b>abc-01.nvm</b>, <b>abc-02.nvm</b> and so on. Each output file is a valid, single-image file and so they can be combined using program <b>nvmmerge</b>.</p>

<p>Atheros image files consist of a chain of image headers, each followed by an image block. Image blocks can contain data, applets or programs. Atheros software reads the header chain and decides which images to download and execute based on information in the image headers. Tampering with image headers or images may void some contractual obligations made by Atheros.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>q</b></dt> 
<dd>Suppress routine messages. This option has no effect at this time.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print component file names on stderr as they are created.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros image file. By convention, Atheros Image files have a <b>.nvm</b> file extension but this program does not enforce this convention. Invalid image files will be rejected causing the output to be incomplete.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example reads Atheros image file <b>abc.nvm</b> and creates one or more output files. Each file contains one image with associated header.</p>

<p> <br/> # nvmsplit abc.nvm -v <br/> nvmsplit: abc.nvm --&gt; abc-00.nvm <br/> nvmsplit: abc.nvm --&gt; abc-01.nvm <br/> nvmsplit: abc.nvm --&gt; abc-02.nvm <br/> nvmsplit: abc.nvm --&gt; abc-03.nvm</p>
 <h2>DISCLAIMER</h2>
<p>Atheros image file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change file structure or content in future firmware releases without any obligation to notify or compensate users of this program. This program is reserved for use by Atheros Field Engineers. Use of this program may void some contractual obligations made by Atheros.</p>
 <h2>SEE ALSO</h2>
<p><b>chknvm</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6ktest</b>(<b>1</b>), <b>nvmmerge</b>(<b>1</b>), <b>setnvm</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
