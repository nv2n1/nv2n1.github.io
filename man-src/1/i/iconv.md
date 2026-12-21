---

title: "iconv(1)"
name: "iconv"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iconv/"
description: "iconv – convert text from one character encoding to another"
---

<p>iconv – convert text from one character encoding to another</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iconv</code></td> <td>[<i>options</i>] [<b>-f</b> <i>from-encoding</i>] [<b>-t</b> <i>to-encoding</i>] [<i>inputfile</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>iconv</b> program reads in text in one encoding and outputs the text in another encoding. If no input files are given, or if it is given as a dash (-), <b>iconv</b> reads from standard input. If no output file is given, <b>iconv</b> writes to standard output.</p>
<p>If no <i>from-encoding</i> is given, the default is derived from the current locale's character encoding. If no <i>to-encoding</i> is given, the default is derived from the current locale's character encoding.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from-code=</b><i>from-encoding</i></dt> 
 
<dt><b>-f </b><i>from-encoding</i></dt> 
<dd>Use <i>from-encoding</i> for input characters.</dd> 
<dt><b>--to-code=</b><i>to-encoding</i></dt> 
 
<dt><b>-t </b><i>to-encoding</i></dt> 
<dd>Use <i>to-encoding</i> for output characters.</dd>
<dd>If the string <b>//IGNORE</b> is appended to <i>to-encoding</i>, characters that cannot be converted are discarded and an error is printed after conversion. (Characters that cannot be decoded are treated as an error with or without this flag.)</dd> 
 
<dd>If the string <b>//TRANSLIT</b> is appended to <i>to-encoding</i>, characters being converted are transliterated when needed and possible. This means that when a character cannot be represented in the target character set, it can be approximated through one or several similar looking characters. Characters that are outside of the target character set and cannot be transliterated are replaced with a question mark (?) in the output.</dd></dl>
<dl> 
<dt><b>--list</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>List all known character set encodings.</dd> 
<dt><b>-c</b></dt> 
<dd>Discard characters that cannot be converted instead of terminating when encountering such characters. POSIX requires that this option does not change the exit status of the program.</dd> 
<dt><b>--output=</b><i>outputfile</i></dt> 
 
<dt><b>-o </b><i>outputfile</i></dt> 
<dd>Use <i>outputfile</i> for output.</dd> 
<dt><b>--silent</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>This option is ignored; it is provided only for compatibility.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print progress information on standard error when processing multiple files.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Print a usage summary and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage summary and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the version number, license, and disclaimer of warranty for <b>iconv</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero on success, nonzero on errors.</p> <h2>ENVIRONMENT</h2>
<p>Internally, the <b>iconv</b> program uses the <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) function which in turn uses <i>gconv</i> modules (dynamically loaded shared libraries) to convert to and from a character set. Before calling <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), the <b>iconv</b> program must first allocate a conversion descriptor using <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3). The operation of the latter function is influenced by the setting of the <b>GCONV_PATH</b> environment variable:</p>
<dl> 
<dt>•</dt> 
<dd>If <b>GCONV_PATH</b> is not set, <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) loads the system gconv module configuration cache file created by <b><a href="/docs/linux/man/8-iconvconfig/">iconvconfig</a></b>(8) and then, based on the configuration, loads the gconv modules needed to perform the conversion. If the system gconv module configuration cache file is not available then the system gconv module configuration file is used.</dd> 
<dt>•</dt> 
<dd>If <b>GCONV_PATH</b> is defined (as a colon-separated list of pathnames), the system gconv module configuration cache is not used. Instead, <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) first tries to load the configuration files by searching the directories in <b>GCONV_PATH</b> in order, followed by the system default gconv module configuration file. If a directory does not contain a gconv module configuration file, any gconv modules that it may contain are ignored. If a directory contains a gconv module configuration file and it is determined that a module needed for this conversion is available in the directory, then the needed module is loaded from that directory, the order being such that the first suitable module found in <b>GCONV_PATH</b> is used. This allows users to use custom modules and even replace system-provided modules by providing such modules in <b>GCONV_PATH</b> directories.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/gconv</i></dt> 
<dd>Usual default gconv module path.</dd> 
<dt><i>/usr/lib/gconv/gconv-modules</i></dt> 
<dd>Usual system default gconv module configuration file.</dd> 
<dt><i>/usr/lib/gconv/gconv-modules.cache</i></dt> 
<dd>Usual system gconv module configuration cache.</dd>
</dl>
<p>Depending on the architecture, the above files may instead be located at directories with the path prefix <i>/usr/lib64</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>Convert text from the ISO/IEC 8859-15 character encoding to UTF-8:</p>

<pre>$<b> iconv -f ISO-8859-15 -t UTF-8 &lt; input.txt &gt; output.txt</b>;
</pre><p>The next example converts from UTF-8 to ASCII, transliterating when possible:</p>

<pre>$<b> echo abc ß α € àḃç | iconv -f UTF-8 -t ASCII//TRANSLIT</b>;
abc ss ? EUR abc
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-uconv/">uconv</a></b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/8-iconvconfig/">iconvconfig</a></b>(8)</p>
