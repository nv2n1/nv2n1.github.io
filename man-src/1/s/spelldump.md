---
title: "spelldump(1)"
name: "spelldump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spelldump/"
description: "spelldump – Sphinxsearch tool for extract the contents of a dictionary file."
---

<p>spelldump – Sphinxsearch tool for extract the contents of a dictionary file.</p> <h2>SYNOPSIS</h2>
<pre><code>spelldump [OPTIONS] dictionary affix [result] [locale-name]</code></pre><h2>DESCRIPTION</h2>
<p>Sphinx is a collection of programs that aim to provide high quality fulltext search.</p>
<p>spelldump is used to extract the contents of a dictionary file that uses ispell or MySpell format, which can help build word lists for wordforms - all of the possible forms are pre-built for you.</p>
<p>The two main parameters are the dictionary's main file and its affix file; usually these are named as [language-prefix].dict and [language-prefix].aff and will be available with most common Linux distributions, as well as various places online. <b>[result]</b> specifies where the dictionary data should be output to, and <b>[locale-name]</b> additionally specifies the locale details you wish to use.</p>
<p>Examples of its usage are:</p>
 <pre>spelldump en.dict en.aff
spelldump ru.dict ru.aff ru.txt ru_RU.CP1251
spelldump ru.dict ru.aff ru.txt .1251</pre> <p>The results file will contain a list of all the words in the dictionary in alphabetical order, output in the format of a wordforms file, which you can use to customise for your specific circumstances.</p>
<p>An example of the result file:</p>
 <pre>zone &gt; zone
zoned &gt; zoned
zoning &gt; zoning </pre> <h2>OPTIONS</h2>
<p><b>-c</b> <i>[FILE]</i></p>
<p>specifies a file for case conversion details.</p> <h2>AUTHOR</h2>
<p>Andrey Aksenoff (shodan@sphinxsearch.com). This manual page is written by Alexey Vinogradov (klirichek@sphinxsearch.com). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b>indexer</b>(1), <b>indextool</b>(1).</p>
<p>Sphinx and it's programs are documented fully by the <i>Sphinx reference manual</i> available in /usr/share/doc/sphinxsearch.</p>
