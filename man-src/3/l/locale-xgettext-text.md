---
title: "Locale::XGettext::Text(3)"
name: "locale-xgettext-text"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-xgettext-text/"
description: "Locale::XGettext::Text – Create PO files from text files"
---

<p>Locale::XGettext::Text – Create PO files from text files</p> <h2>USAGE</h2>
<pre>    use Locale::XGettext::Text;
    Locale::XGettext::Text-&gt;newFromArgv(\@ARGV)-&gt;run-&gt;po;
</pre> <h2>DESCRIPTION</h2>
<p>See xgettext-txt for more information!</p> <h2>METHODS</h2>
<p>The following methods are implemented. Everything else is inherited from Locale::XGettext.</p>
<dl> 
<dt><b>readFile FILENAME</b></dt> 
<dd>Read <b>FILENAME</b> and add a PO entry for every paragraph in <b>FILENAME</b>.</dd> 
<dt><b>versionInformation</b></dt> 
<dd>Returns version information for the module.</dd> 
<dt><b>fileInformation</b></dt> 
<dd>Returns information about the expected input file format.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Guido Flohr (http://www.guido-flohr.net/).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2017 Guido Flohr (http://www.guido-flohr.net/). License LGPLv1.1+: GNU General Public License version 2.1 or later &lt;http://gnu.org/licenses/lgpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>xgettext-txt, Locale::XGettext, perl, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1)</p>
