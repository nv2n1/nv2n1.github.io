---
title: "xt_geoip_build(1)"
name: "xt_geoip_build"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xt_geoip_build/"
description: "xt_geoip_build – convert GeoIP.csv to packed format for xt_geoip"
---

<p>xt_geoip_build – convert GeoIP.csv to packed format for xt_geoip</p> <h2>Syntax</h2>
<p><i>/usr/libexec/xt_geoip/</i><b>xt_geoip_build</b> [<b>-D</b> <i>target_dir</i>] [<b>-i</b> <i>input_file</i>]</p> <h2>Description</h2>
<p>xt_geoip_build is used to build packed raw representations of the range database that the xt_geoip module relies on. Since kernel memory is precious, much of the preprocessing is done in userspace by this very building tool. One file is produced for each country, so that no more addresses than needed are required to be loaded into memory. The ranges in the packed database files are also ordered, as xt_geoip relies on this property for its bisection approach to work.</p>
<p>Since the script is usually installed to the libexec directory of the xtables-addons package and this is outside $PATH (on purpose), invoking the script requires it to be called with a path.</p>
<dl> 
<dt><b>-D</b> <i>target_dir</i></dt> 
<dd>Specifies the target directory into which the files are to be put. Defaults to &quot;.&quot;.</dd> 
<dt><b>-i</b> <i>input_file</i></dt> 
<dd>Specifies the source location of the DBIP CSV file. Defaults to &quot;dbip-country-lite.csv&quot;. Use &quot;-&quot; to read from stdin.</dd> 
<dt><b>-s</b></dt> 
<dd>&quot;System mode&quot;. Equivalent to <b>-D /usr/share/xt_geoip</b>.</dd>
</dl> <h2>Application</h2>
<p>Shell commands to build the databases and put them to where they are expected (usually run as root):</p>
<p>xt_geoip_build -s</p> <h2>See also</h2>
<p>xt_geoip_dl(1)</p>
