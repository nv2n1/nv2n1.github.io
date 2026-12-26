---

title: "makeconv(1)"
name: "makeconv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeconv/"
description: "makeconv – compile a converter table"
---

<p><b>makeconv</b> - compile a converter table</p> <h2>SYNOPSIS</h2>
<pre><code>makeconv [ -h, -?, --help ] [ -c, --copyright ] [ -v, --verbose ] [ -d, --destdir destination ] convertertable ...</code></pre><h2>DESCRIPTION</h2>
<p><b>makeconv</b> converts the ICU converter table <i>convertertable</i> into a binary file. The binary file has the same base name as <i>convertertable</i> but has a <b>.cnv</b> extension (instead of the typical <b>.ucm</b> extension of the <i>convertertable</i> file). This binary file can then be read directly by ICU, or used by <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1) for incorporation into a larger archive or library.</p>
<p>The <i>convertertable</i> must be in the ICU ucm (Unicode Codepage Mapping) format in order to be understood by <b>makeconv</b>. The ICU ucm format is similar to the IBM NLTC upmap/tpmap/rpmap files. Comments in the <i>convertertable</i> are handled as follows. If a comment (starting with a `#' sign) that is after some text does contain the fallback indicator `|' then only the text starting with the `#' sign, and ending before the `|' sign, is ignored. Otherwise, or if the comment is the first thing on the line, the comment runs up to the end of the line. This special handling of comments is to accommodate the practice of putting fallback information in comments in the strict IBM NLTC ucmap format.</p>
<p>Note that new converters will be automatically found by ICU after their installation in ICU's data directory. They do not need to be listed in the <b>convrtrs.txt</b>(5) converters aliases file in order to be available to applications using ICU. They do need to be listed there if one wants to give them aliases, or tags, though.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Include a copyright notice in the binary data.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b>.</dd>
</dl> <h2>CAVEATS</h2>
<p>If an existing converter table is changed and recompiled using <b>makeconv</b>, the resulting binary file must be packaged in the same way that it was packaged initially. For example, if converters were grouped together in an archive or a library with <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1), then the archive or library must be rebuilt with the new binary file. A standalone binary converter file will not take precedence over a packaged one.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b>convrtrs.txt</b>(5) <br/> <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1)</p>
