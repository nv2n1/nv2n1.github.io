---
title: "uefiextract(1)"
name: "uefiextract"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uefiextract/"
description: "uefiextract – UEFI image file parsing utility"
---

<p>uefiextract – UEFI image file parsing utility</p>

 <h2>SYNOPSIS</h2>
<p>uefiextract imagefile</p><p>uefiextract imagefile {all|unpack|dump|report}</p><p>uefiextract imagefile GUID_1... [-o FILE_1...] [-m MODE_1...] [-t TYPE_1...]</p><h2>DESCRIPTION</h2>
<p><b>UEFITool</b> is a cross-platform C++/Qt program for parsing, extracting and modifying UEFI firmware images. It supports parsing of full BIOS images starting with the flash descriptor or any binary files containing UEFI volumes.</p>
<p><b>uefiextract</b> uses ffsParser to parse supplied firmware image into a tree structure and dumps the parsed structure recursively on the FS.</p>

 <h2>COMMAND SYNTAX</h2>
<dl> 
<dt>&lt;no command&gt;</dt> 
<dd>Generate report and dump only leaf tree items into .dump folder.  </dd> 
<dt><b>all</b></dt> 
<dd>Fenerate report and dump all tree items.  </dd> 
<dt><b>unpack</b></dt> 
<dd>Fenerate report and dump all tree items in one dir.  </dd> 
<dt><b>dump</b></dt> 
<dd>Only generate dump, no report needed.  </dd> 
<dt><b>report</b></dt> 
<dd>Only generate report, no dump needed.  </dd> 
<dt><i>GUID_1</i>...</dt> 
<dd>Dump only FFS file(s) with specific GUID(s), without report. <p><i>TYPE</i> is section type or FF to ignore. <i>MODE</i> is one of: all, body, header, info, file.</p> <p>Return value is a bit mask where 0 at position <i>N</i> means that file with <i>GUID_N</i> was found and unpacked, 1 otherwise.</p>   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>UEFITool</b> is written by Nikolaj Schlej aka CodeRush.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
