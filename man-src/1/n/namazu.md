---

title: "namazu(1)"
name: "namazu"
section: "1"
letter: "n"
url: "/docs/linux/man/1-namazu/"
description: "namazu – a search program of Namazu"
---

<p>namazu – a search program of Namazu</p> <h2>SYNOPSIS</h2>
<pre><code>namazu [options] &lt;query&gt; [index]...</code></pre><h2>DESCRIPTION</h2>
<p>namazu 2.0.21, a search program of Namazu.</p>
<dl> 
<dt><b>-n</b>, <b>--max</b>=<i>NUM</i></dt> 
<dd>set the number of documents shown to NUM.</dd> 
<dt><b>-w</b>, <b>--whence</b>=<i>NUM</i></dt> 
<dd>set the first number of documents shown to NUM.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>print the results by listing the format.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>print the results in a short format.</dd> 
<dt><b>--result</b>=<i>EXT</i></dt> 
<dd>set NMZ.result.EXT for printing the results.</dd> 
<dt><b>--late</b></dt> 
<dd>sort the documents in late order.</dd> 
<dt><b>--early</b></dt> 
<dd>sort the documents in early order.</dd> 
<dt><b>--sort</b>=<i>METHOD</i></dt> 
<dd>set a sort METHOD (score, date, field:name)</dd> 
<dt><b>--ascending</b></dt> 
<dd>sort in ascending order (default: descending)</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>print all results.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>print only the number of hits.</dd> 
<dt><b>-h</b>, <b>--html</b></dt> 
<dd>print in HTML format.</dd> 
<dt><b>-r</b>, <b>--no-references</b></dt> 
<dd>do not display the reference hit counts.</dd> 
<dt><b>-H</b>, <b>--page</b></dt> 
<dd>print the links of further results. (This is nearly meaningless)</dd> 
<dt><b>-F</b>, <b>--form</b></dt> 
<dd>force to print the &lt;form&gt; ... &lt;/form&gt; region.</dd> 
<dt><b>-R</b>, <b>--no-replace</b></dt> 
<dd>do not replace the URI string.</dd> 
<dt><b>-U</b>, <b>--no-decode-uri</b></dt> 
<dd>do not decode the URI when printing in a plain format.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>set the output file name to FILE.</dd> 
<dt><b>-f</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>set the config file name to FILE.</dd> 
<dt><b>-C</b>, <b>--show-config</b></dt> 
<dd>print the current configuration.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>do not display extra messages except search results.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>be in debug mode.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show the namazu version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>show this help and exit.</dd> 
<dt><b>--norc</b></dt> 
<dd>do not read the personal initialization files.</dd> 
<dt><b>--</b></dt> 
<dd>Terminate option list.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://www.namazu.org/trac-namazu/trac.cgi&gt; or &lt;bug-namazu@namazu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-1999 Satoru Takabayashi All rights reserved. <br/> Copyright © 2000-2009 Namazu Project All rights reserved. <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
