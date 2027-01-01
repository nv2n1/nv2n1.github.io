---
title: "iprdumpfmt(8)"
name: "iprdumpfmt"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iprdumpfmt/"
description: "iprdumpfmt – IBM Power RAID dump formatting utility"
---

<p>iprdumpfmt – IBM Power RAID dump formatting utility</p> <h2>SYNOPSIS</h2>
<p>iprdumpfmt [options] dump_file</p><p>iprdumpfmt -o &lt;report_file&gt; --verbose dump_file</p><h2>DESCRIPTION</h2>
<p><b>iprdumpfmt</b> is used to strip out driver information from iprdump.XX files. This includes driver type and version and the driver trace ordered by jiffies. There is a verbose option that also prints timestamps and SCSI command for each driver trace entry. The information is stored in a file that can be optionally specified by the user. If no output file is specified, the information is printed to a new 'iprdump.XX.report' file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Print detailed driver trace information.</dd> 
<dt><b>--output file</b></dt> 
<dd>Specify a different output file to store formatted information. If no file is chosen, a new one is created by appending '.report' to the input dump file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Heitor R. A. de Siqueira &lt;halves@linux.vnet.ibm.com&gt;</p>
