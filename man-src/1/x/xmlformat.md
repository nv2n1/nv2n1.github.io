---
title: "xmlformat(1)"
name: "xmlformat"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlformat/"
description: "xmlformat – XML Document Formatter"
---

<p>xmlformat – XML Document Formatter</p> <h2>SYNOPSIS</h2>
<pre><code>xmlformat [options] xml-file</code></pre><h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message and exit.</dd>
</dl>
<p><b>--backup</b> suffix <b>-b</b> suffix</p>
<dl> 
 
<dd>Back up the input document, adding suffix to the input filename to create the backup filename.</dd>
</dl>
<p><b>--canonized-output</b></p>
<dl> 
 
<dd>Proceed only as far as the document canonization stage, printing the result.</dd>
</dl>
<p><b>--check-parser</b></p>
<dl> 
 
<dd>Parse the document into tokens and verify that their concatenation is identical to the original input document. This option suppresses further document processing.</dd>
</dl>
<p><b>--config-file</b> file_name, <b>-f</b> file_name</p>
<dl> 
 
<dd>Specify the configuration filename. If no file is named, xmlformat uses the file named by the environment variable XMLFORMAT_CONF, if it exists, or ./xmlformat.conf, if it exists. Otherwise, xmlformat uses built-in formatting options.</dd>
</dl>
<p><b>--in-place</b>, <b>-i</b></p>
<dl> 
 
<dd>Format the document in place, replacing the contents of the input file with the reformatted document. (It's a good idea to use <b>--backup</b> along with this option.)</dd>
</dl>
<p><b>--show-config</b></p>
<dl> 
 
<dd>Show configuration options after reading configuration file. This option suppresses document processing.</dd>
</dl>
<p><b>--show-unconfigured-elements</b></p>
<dl> 
 
<dd>Show elements that are used in the document but for which no options were specified in the configuration file. This option suppresses document output.</dd>
</dl>
<p><b>--verbose</b>, <b>-v</b></p>
<dl> 
 
<dd>Be verbose about processing stages.</dd>
</dl>
<p><b>--version</b>, <b>-V</b></p>
<dl> 
 
<dd>Show version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul DuBois paul@kitebird.com</p>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
