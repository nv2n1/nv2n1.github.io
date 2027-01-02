---
title: "indextool(1)"
name: "indextool"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indextool/"
description: "indextool – Sphinxsearch tool dump miscellaneous debug information about the physical index."
---

<p>indextool – Sphinxsearch tool dump miscellaneous debug information about the physical index.</p> <h2>SYNOPSIS</h2>
<pre><code>indextool {command} [options]</code></pre><h2>DESCRIPTION</h2>
<p>Sphinx is a collection of programs that aim to provide high quality fulltext search.</p>
<p><b>indextool</b> is one of the helper tools within the Sphinx package. It is used to dump miscellaneous debug information about the physical index. Apart ghe dumping <b>indextool</b> can perform index verification, hence the indextool name rather than just indexdump.</p> <h2>COMMANDS</h2>
<p>The commands are as follows:</p>
<p><b>--dumpheader</b> <i>FILENAME.sph</i></p>
<p>quickly dumps the provided index header file without touching any other index files or even the configuration file. The report provides a breakdown of all the index settings, in particular the entire attribute and field list. Prior to 0.9.9-rc2, this command was present in CLI search utility.</p>
<p><b>--dumpconfig</b> <i>FILENAME.sph</i></p>
<p>dumps the index definition from the given index header file in (almost) compliant sphinx.conf file format.</p>
<p><b>--dumpheader</b> <i>INDEXNAME</i></p>
<p>dumps index header by index name with looking up the header path in the configuration file.</p>
<p><b>--dumpdocids</b> <i>INDEXNAME</i></p>
<p>dumps document IDs by index name. It takes the data from attribute (.spa) file and therefore requires <b>docinfo=extern</b> to work.</p>
<p><b>--dumphitlist</b> <i>INDEXNAME</i> <i>KEYWORD</i></p>
<p>dumps all the hits (occurences) of a given keyword in a given index, with keyword specified as text.</p>
<p><b>--dumphitlist</b> <i>INDEXNAME</i> <b>--wordid</b> <i>ID</i></p>
<p>dumps all the hits (occurences) of a given keyword in a given index, with keyword specified as internal numeric ID.</p>
<p><b>--htmlstrip</b> INDEXNAME</p>
<p>filters stdin using HTML stripper settings for a given index, and prints the filtering results to stdout. Note that the settings will be taken from sphinx.conf, and not the index header.</p>
<p><b>--check</b> <i>INDEXNAME</i></p>
<p>checks the index data files for consistency errors that might be introduced either by bugs in <b>indexer</b> and/or hardware faults.</p>
<p><b>--strip-path</b></p>
<p>strips the path names from all the file names referenced from the index (stopwords, wordforms, exceptions, etc). This is useful for checking indexes built on another machine with possibly different path layouts.</p>
<p><b>--optimize-rt-klists</b></p>
<p>optimizes the kill list memory use in the disk chunk of a given RT index. That is a one-off optimization intended for rather old RT indexes, created by development versions prior to 1.10-beta release. As of 1.10-beta releases, this kill list optimization (purging) should happen automatically, and there should never be a need to use this option.</p> <h2>OPTIONS</h2>
<p>The only currently available option applies to all commands and lets you specify the configuration file:</p>
<p><b>--config</b> <i>CONFIGFILE</i>, <b>-c</b> <i>CONFIGFILE</i></p>
<p>overrides the built-in config file names.</p> <h2>AUTHOR</h2>
<p>Andrey Aksenoff (shodan@sphinxsearch.com). This manual page is written by Alexey Vinogradov (klirichek@sphinxsearch.com). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b>indexer</b>(1), <b>searchd</b>(1), <b>search</b>(1)</p>
<p>Sphinx and it's programs are documented fully by the <i>Sphinx reference manual</i> available in /usr/share/doc/sphinxsearch.</p>
