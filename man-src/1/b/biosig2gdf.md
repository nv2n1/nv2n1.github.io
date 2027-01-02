---
title: "biosig2gdf(1)"
name: "biosig2gdf"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biosig2gdf/"
description: "biosig2gdf – converts different biomedical signal file formats into a simplified version of GDF, and can stream the result to stdout. This is useful for reading the data by an unnamed pipe into different programming..."
---

<p>biosig2gdf – converts different biomedical signal file formats <br/> into a simplified version of GDF, and can stream the result <br/> to stdout. This is useful for reading the data by an unnamed <br/> pipe into different programming environment, while a <br/> simplified parser can be used to decode the data. <br/> The conversion performs a conversion to GDFv3 format, <br/> where all channels have the same data type and the same <br/> sampling rate.</p>

 <h2>SYNOPSIS</h2>
<pre><code>biosig2gdf [OPTIONS] SOURCE [DEST]</code></pre><h2>DESCRIPTION</h2><p> SOURCE is the source file <br/> DEST is the destination file <br/> Supported OPTIONS are: <br/> -v, --version <br/> prints version information <br/> -h, --help <br/> prints this information <br/> -z	compress data using gzip <br/> -z=#, compress data with level # <br/> #=0 no compression; #=9 best compression</p>
 <h2>AUTHOR</h2>
<p>Alois Schloegl</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;biosig-general@lists.sourceforge.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Alois Schloegl License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>RESOURCES</h2>
<p>https://biosig.sourceforge.io</p>
