---
title: "xt_asn_build(1)"
name: "xt_asn_build"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xt_asn_build/"
description: "xt_asn_build – convert ASN.csv to packed format for xt_asn"
---

<p>xt_asn_build – convert ASN.csv to packed format for xt_asn</p> <h2>Syntax</h2>
<p><i>/usr/libexec/xt_asn/</i><b>xt_asn_build</b> [<b>-D</b> <i>target_dir</i>] [<b>-S</b> <i>source_dir</i>] [<b>-O</b> <i>output_file</i>]</p> <h2>Description</h2>
<p>xt_asn_build is used to build packed raw representations of the range database that the xt_asn module relies on. Since kernel memory is precious, much of the preprocessing is done in userspace by this very building tool. One file is produced for each country, so that no more addresses than needed are required to be loaded into memory. The ranges in the packed database files are also ordered, as xt_asn relies on this property for its bisection approach to work.</p>
<p>Since the script is usually installed to the libexec directory of the xtables-addons package and this is outside $PATH (on purpose), invoking the script requires it to be called with a path.</p>
<dl> 
<dt><b>-D</b> <i>target_dir</i></dt> 
<dd>Specifies the target directory into which the files are to be put. Defaults to &quot;.&quot;.</dd> 
<dt><b>-S</b> <i>source_dir</i></dt> 
<dd>Specifies the source directory from which to read the two files by the name of <b>GeoLite2-ASN-Blocks-IPv?.csv</b>,</dd> 
<dt><b>-O</b> <i>output_file</i></dt> 
<dd>Specifies an optioan target file to output DNS records for ASN to name (TXT-RRs) and network (APL-RRs). Defaults to no output. The file should be sorted postprocessing to remove duplicate TXT records and to combine APL-RRs into a more compact record set.</dd>
</dl> <h2>Application</h2>
<p>Shell commands to build the databases and put them to where they are expected:</p>
<p>xt_asn_build -D /usr/share/xt_asn</p> <h2>See also</h2>
<p>xt_asn_dl(1)</p>
