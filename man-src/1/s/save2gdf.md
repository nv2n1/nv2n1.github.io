---
title: "save2gdf(1)"
name: "save2gdf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-save2gdf/"
description: "save2gdf – converts different biomedical signal file formats."
---

<p>save2gdf – converts different biomedical signal file formats.</p>
 <h2>SYNOPSIS</h2>
<pre><code>save2gdf [OPTIONS] SOURCE [DEST]</code></pre><h2>DESCRIPTION</h2><p> SOURCE is the source file <br/> DEST is the destination file <br/> Supported OPTIONS are: <br/> -v, --version <br/> prints version information <br/> -h, --help <br/> prints this information <br/> -f=FMT <br/> converts data into format FMT <br/> FMT must represent a valid target file format <br/> Currently are supported: HL7aECG, SCP_ECG (EN1064), <br/> GDF (v2), GDF1 (v1), EDF, BDF, CFWB, BIN, ASCII, BVA (BrainVision) <br/> -z	compress data using gzip <br/> -z=#, compress data with level # <br/> #=0 no compression; #=9 best compression <br/> -VERBOSE=#, verbosity level # <br/> 0=silent, 9=debugging</p>
 <h2>AUTHOR</h2>
<p>Alois Schloegl</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;biosig-general@lists.sourceforge.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2019 Alois Schloegl License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>RESOURCES</h2>
<p>https://biosig.sourceforge.io</p>
