---

title: "genrb(1)"
name: "genrb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genrb/"
description: "genrb – compile a resource bundle"
---

<p><b>genrb</b> - compile a resource bundle</p> <h2>SYNOPSIS</h2>
<pre><code>genrb [ -h, -?, --help ] [ -V, --version ] [ -v, --verbose ] [ -e, --encoding encoding ] [ -j, --write-java [ encoding ] ] [ -s, --sourcedir source ] [ -d, --destdir destination ] [ -i, --icudatadir directory ] bundle ...</code></pre><h2>DESCRIPTION</h2>
<p><b>genrb</b> converts the resource <i>bundle</i> source files passed on the command line to their binary form or to a Java source file for use with ICU4J. The resulting binary files have a <b>.res</b> extension while resource bundle source files typically have a <b>.txt</b> extension. Java source files have a <b>java</b> extension and follow the ICU4J naming conventions.</p>
<p>It is customary to name the resource bundles by their locale name, i.e. to use a local identifier for the <i>bundle</i> filename, e.g. <b>ja_JP.txt</b> for Japanese (Japan) data, or <b>root.txt</b> for the root bundle. In any case, <b>genrb</b> will produce a file whose base name is the name of the locale found in the resource file, not the base name of the resource file itself.</p>
<p>The binary files can be read directly by ICU, or used by <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1) for incorporation into a larger archive or library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>genrb</b> and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-e<b>, </b><b>--encoding</b></b><i><b> encoding</b></i></dt> 
<dd>Set the encoding used to read input files to <i>encoding</i>. The default encoding is the invariant (subset of ASCII or EBCDIC) codepage for the system (see section <b>INVARIANT CHARACTERS</b>). The encodings UTF-8, UTF-16BE, and UTF-16LE are automatically detected if a byte order mark (BOM) is present.</dd> 
<dt><b>-j<b>, </b><b>--write-java</b></b><i><b> </b>[ <b>encoding</b> ]<b></b></i></dt> 
<dd>Generate a Java source code for use with ICU4J. An optional <i>encoding</i> for the Java file can be given.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is specified by the environment variable <b>ICU_DATA</b>, or the location set when ICU was built if <b>ICU_DATA</b> is not set.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b> or is the location set when ICU was built if <b>ICU_DATA</b> is not set.</dd> 
<dt><b>-i<b>, </b><b>--icudatadir</b></b><i><b> directory</b></i></dt> 
<dd>Look for any necessary ICU data files in <i>directory</i>. For example, when processing collation overrides, the file <b>ucadata.dat</b> must be located. The default ICU data directory is specified by the environment variable <b>ICU_DATA</b>.</dd>
</dl> <h2>INVARIANT CHARACTERS</h2>
<p>The <b>invariant character set</b> consists of the following set of characters, expressed as a standard POSIX regular expression: <b>[a-z]|[A-Z]|[0-9]|_| |+|-|*|/</b>. This is the set which is guaranteed to be available regardless of code page.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2002 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-derb/">derb</a></b>(1) <br/> <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1)</p>
