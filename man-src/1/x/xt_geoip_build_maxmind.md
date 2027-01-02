---
title: "xt_geoip_build_maxmind(1)"
name: "xt_geoip_build_maxmind"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xt_geoip_build_maxmind/"
description: "xt_geoip_build_maxmind – convert GeoIP.csv to packed format for xt_geoip"
---

<p>xt_geoip_build_maxmind – convert GeoIP.csv to packed format for xt_geoip</p> <h2>Syntax</h2>
<p><i>/usr/libexec/xt_geoip/</i><b>xt_geoip_build_maxmind</b> [<b>-D</b> <i>target_dir</i>] [<b>-S</b> <i>source_dir</i>]</p> <h2>Description</h2>
<p>xt_geoip_build_maxmind is used to build packed raw representations of the range database that the xt_geoip module relies on. Since kernel memory is precious, much of the preprocessing is done in userspace by this very building tool. One file is produced for each country, so that no more addresses than needed are required to be loaded into memory. The ranges in the packed database files are also ordered, as xt_geoip relies on this property for its bisection approach to work.</p>
<p>Since the script is usually installed to the libexec directory of the xtables-addons package and this is outside $PATH (on purpose), invoking the script requires it to be called with a path.</p>
<dl> 
<dt><b>-D</b> <i>target_dir</i></dt> 
<dd>Specifies the target directory into which the files are to be put. Defaults to &quot;.&quot;.</dd> 
<dt><b>-S</b> <i>source_dir</i></dt> 
<dd>Specifies the source directory of the MaxMind CSV files. Defaults to &quot;.&quot;.</dd> 
<dt><b>-s</b></dt> 
<dd>&quot;System mode&quot;. Equivalent to <b>-D /usr/share/xt_geoip</b>.</dd>
</dl> <h2>Application</h2>
<p>Shell commands to build the databases and put them to where they are expected (usually run as root):</p>
<p>xt_geoip_build_maxmind -s</p> <h2>See also</h2>
<p>xt_geoip_dl_maxmind(1)</p>
