---

title: "derb(1)"
name: "derb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-derb/"
description: "derb – disassemble a resource bundle"
---

<p><b>derb</b> - disassemble a resource bundle</p> <h2>SYNOPSIS</h2>
<pre><code>derb [ -h, -?, --help ] [ -V, --version ] [ -v, --verbose ] [ -e, --encoding encoding ] [ --bom ] [ -t, --truncate [ size ] ] [ -s, --sourcedir source ] [ -d, --destdir destination ] [ -i, --icudatadir directory ] [ -c, --to-stdout ] bundle ...</code></pre><h2>DESCRIPTION</h2>
<p><b>derb</b> reads the compiled resource <i>bundle</i> files passed on the command line and write them back in text form. The resulting text files have a <b>.txt</b> extension while compiled resource bundle source files typically have a <b>.res</b> extension.</p>
<p>It is customary to name the resource bundles by their locale name, i.e. to use a local identifier for the <i>bundle</i> filename, e.g. <b>ja_JP.res</b> for Japanese (Japan) data, or <b>root.res</b> for the root bundle. This is especially important for <b>derb</b> since the locale name is not accessible directly from the compiled resource bundle, and to know which locale to ask for when opening the bundle. <b>derb</b> will produce a file whose base name is the base name of the compiled resource file itself. If the <b>--to-stdout<b>, </b><b>-c</b><b></b></b> <b>option is used, however, the text will be written on the standard output.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>derb</b> and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-A<b>, </b><b>--suppressAliases</b></b></dt> 
<dd>Don't follow aliases when producing output.</dd> 
<dt><b>-e<b>, </b><b>--encoding</b></b><i><b> encoding</b></i></dt> 
<dd>Set the encoding used to write output files to <i>encoding</i>. The default encoding is the invariant (subset of ASCII or EBCDIC) codepage for the system (see section <b>INVARIANT CHARACTERS</b>). The choice of the encoding does not affect the data, just their representation. Characters that cannot be represented in the <i>encoding</i> will be represented using <b>\u</b><i>hhhh</i> escape sequences.</dd> 
<dt><b>--bom</b></dt> 
<dd>Write a byte order mark (BOM) at the beginning of the file.</dd> 
<dt><b>-l<b>, </b><b>--locale</b></b><i><b> locale</b></i></dt> 
<dd>Set the <i>locale</i> for the resource bundle, which is used both in the generated text and as the base name of the output file.</dd> 
<dt><b>-t<b>, </b><b>--truncate</b></b><i><b> </b>[ <b>size</b> ]<b></b></i></dt> 
<dd>Truncate individual resources (strings or binary data) to <i>size</i> bytes. The default if <i>size</i> is not specified is <b>80</b> bytes.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is the current directory. If <b>-</b> is passed for <i>source</i>, then the <i>bundle</i> will be looked for in its default location, specified by the <b>ICU_DATA</b> environment variable (or defaulting to the location set when ICU was built if <b>ICU_DATA</b> is not set).</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b> or is the location set when ICU was built if <b>ICU_DATA</b> is not set.</dd> 
<dt><b>-i<b>, </b><b>--icudatadir</b></b><i><b> directory</b></i></dt> 
<dd>Look for any necessary ICU data files in <i>directory</i>. For example, when processing collation overrides, the file <b>ucadata.dat</b> must be located. The default ICU data directory is specified by the environment variable <b>ICU_DATA</b>.</dd> 
<dt><b>-c<b>, </b><b>--to-stdout</b></b></dt> 
<dd>Write the disassembled <i>bundle</i> on standard output instead of into a file.</dd>
</dl> <h2>CAVEATS</h2>
<p>When the option <b>--bom</b> is used, the character <b>U+FEFF</b> is written in the destination <i>encoding</i> regardless of whether it is a Unicode transformation format (UTF) or not. This option should only be used with an UTF encoding, as byte order marks are not meaningful for other encodings.</p> <h2>INVARIANT CHARACTERS</h2>
<p>The <b>invariant character set</b> consists of the following set of characters, expressed as a standard POSIX regular expression: <b>[a-z]|[A-Z]|[0-9]|_| |+|-|*|/</b>. This is the set which is guaranteed to be available regardless of code page.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>AUTHORS</h2>
<p>Vladimir Weinstein <br/> Yves Arrouye</p> <h2>VERSION</h2>
<p>1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genrb/">genrb</a></b>(1)</p>
