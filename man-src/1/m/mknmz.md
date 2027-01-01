---

title: "mknmz(1)"
name: "mknmz"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mknmz/"
description: "mknmz – an indexer of Namazu"
---

<p>mknmz – an indexer of Namazu</p> <h2>SYNOPSIS</h2>
<pre><code>mknmz [options] &lt;target&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>mknmz 2.0.21, an indexer of Namazu.</p> <h3>Target files:</h3>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>target all files.</dd> 
<dt><b>-t</b>, <b>--media-type</b>=<i>MTYPE</i></dt> 
<dd>set the media type for all target files to MTYPE.</dd> 
<dt><b>-h</b>, <b>--mailnews</b></dt> 
<dd>same as <b>--media-type=</b>'message/rfc822'</dd> 
<dt><b>--mhonarc</b></dt> 
<dd>same as <b>--media-type=</b>'text/html; x-type=mhonarc'</dd> 
<dt><b>-F</b>, <b>--target-list</b>=<i>FILE</i></dt> 
<dd>load FILE which contains a list of target files.</dd> 
<dt><b>--allow</b>=<i>PATTERN</i></dt> 
<dd>set PATTERN for file names which should be allowed.</dd> 
<dt><b>--deny</b>=<i>PATTERN</i></dt> 
<dd>set PATTERN for file names which should be denied.</dd> 
<dt><b>--exclude</b>=<i>PATTERN</i></dt> 
<dd>set PATTERN for pathnames which should be excluded.</dd> 
<dt><b>-e</b>, <b>--robots</b></dt> 
<dd>exclude HTML files containing &lt;meta name=&quot;ROBOTS&quot; content=&quot;NOINDEX&quot;&gt;</dd> 
<dt><b>-M</b>, <b>--meta</b></dt> 
<dd>handle HTML meta tags for field-specified search.</dd> 
<dt><b>-r</b>, <b>--replace</b>=<i>CODE</i></dt> 
<dd>set CODE for replacing URI.</dd> 
<dt><b>--html-split</b></dt> 
<dd>split an HTML file with &lt;a name=&quot;...&quot;&gt; anchors.</dd> 
<dt><b>--mtime</b>=<i>NUM</i></dt> 
<dd>limit by mtime just like <a href="/docs/linux/man/1-find/">find</a>(1)'s <b>-mtime</b> option. e.g., <b>-50</b> for recent 50 days, +50 for older than 50.</dd>
</dl> <h3>Morphological Analysis:</h3>
<dl> 
<dt><b>-b</b>, <b>--use-mecab</b></dt> 
<dd>use MeCab for analyzing Japanese.</dd> 
<dt><b>-c</b>, <b>--use-chasen</b></dt> 
<dd>use ChaSen for analyzing Japanese.</dd> 
<dt><b>-k</b>, <b>--use-kakasi</b></dt> 
<dd>use KAKASI for analyzing Japanese.</dd> 
<dt><b>-m</b>, <b>--use-chasen-noun</b></dt> 
<dd>use ChaSen for extracting only nouns.</dd>
</dl>
<p><b>-L</b>, <b>--indexing-lang</b>=<i>LANG</i> index with language specific processing.</p> <h3>Text Operations:</h3>
<dl> 
<dt><b>-E</b>, <b>--no-edge-symbol</b></dt> 
<dd>remove symbols on edge of word.</dd> 
<dt><b>-G</b>, <b>--no-okurigana</b></dt> 
<dd>remove Okurigana in word.</dd> 
<dt><b>-H</b>, <b>--no-hiragana</b></dt> 
<dd>ignore words consist of Hiragana only.</dd> 
<dt><b>-K</b>, <b>--no-symbol</b></dt> 
<dd>remove symbols.</dd> 
<dt><b>--decode-base64</b></dt> 
<dd>decode base64 bodies within multipart entities.</dd>
</dl> <h3>Summarization:</h3>
<dl> 
<dt><b>-U</b>, <b>--no-encode-uri</b></dt> 
<dd>do not encode URI.</dd>
</dl>
<p><b>-x</b>, <b>--no-heading-summary</b> do not make summary with HTML's headings.</p> <h3>Index Construction:</h3>
<dl> 
<dt><b>--update</b>=<i>INDEX</i></dt> 
<dd>set INDEX for updating.</dd> 
<dt><b>-z</b>, <b>--check-filesize</b></dt> 
<dd>detect file size changed.</dd> 
<dt><b>-Y</b>, <b>--no-delete</b></dt> 
<dd>do not detect removed documents.</dd> 
<dt><b>-Z</b>, <b>--no-update</b></dt> 
<dd>do not detect update and deleted documents.</dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>-s</b>, <b>--checkpoint</b></dt> 
<dd>turn on the checkpoint mechanism.</dd> 
<dt><b>-C</b>, <b>--show-config</b></dt> 
<dd>show the current configuration.</dd> 
<dt><b>-f</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>use FILE as a config file.</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>FILE</i></dt> 
<dd>include your customization FILE.</dd> 
<dt><b>-O</b>, <b>--output-dir</b>=<i>DIR</i></dt> 
<dd>set DIR to output the index.</dd> 
<dt><b>-T</b>, <b>--template-dir</b>=<i>DIR</i></dt> 
<dd>set DIR having NMZ.{head,foot,body}.*.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress status messages during execution.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show the version of namazu and exit.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>be verbose.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>be debug mode.</dd> 
<dt><b>--help</b></dt> 
<dd>show this help and exit.</dd> 
<dt><b>--norc</b></dt> 
<dd>do not read the personal initialization files.</dd> 
<dt><b>--</b></dt> 
<dd>Terminate option list.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://www.namazu.org/trac-namazu/trac.cgi&gt; or &lt;bug-namazu@namazu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-1999 Satoru Takabayashi All rights reserved. <br/> Copyright © 2000-2009 Namazu Project All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
