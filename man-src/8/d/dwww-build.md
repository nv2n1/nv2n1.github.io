---
title: "dwww-build(8)"
name: "dwww-build"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-build/"
description: "dwww-build – build dwww index lists"
---

<p>dwww-build – build dwww index lists</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-build [--verbose] --default
dwww-build [--verbose] html-directory</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-build</b> builds the index lists of all available documents (manual pages, Info files, and so on); it should be run whenever documentation is installed or removed. <b>dwww</b>(7) does not work unless <b>dwww-build</b> has been run at least once; when the package is installed, it is run automatically. The default <b>dwww</b> installation creates a <i>/etc/cron.daily/dwww</i>, which automatically updates the pages each day.</p>
<p>The <i>html-directory</i> argument specifies the directory where all the <b>dwww</b> HTML files will be stored. No other files should be stored there. If <b>--default</b> is used, the files are generated in <i>dwww</i> subdirectory of the directory specified in the DWWW_DOCROOTDIR variable in the <i>/etc/dwww/dwww.conf</i> file. (Default is <i>/var/www/dwww</i>.)</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww.conf</i></dt> 
<dd>Configuration file for <b>dwww</b>(7).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww-user.css</i></dt> 
<dd>If such a file exists, its contents will be appended to the dwww.css file.</dd> 
<dt><i>/var/www/dwww</i></dt> 
<dd>Where all dwww HTML files are stored, if nothing else is specified.</dd> 
<dt><i>/var/lib/dwww</i></dt> 
<dd>Directory used for temporary created files. Can be overridden with the DWWW_TMPDIR variable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww-build-menu</b>(8), <b>dwww</b>(7).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>
