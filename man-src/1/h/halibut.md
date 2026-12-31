---

title: "halibut(1)"
name: "halibut"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halibut/"
description: "halibut – multi-format documentation formatting tool"
---

<p><b>halibut</b> - multi-format documentation formatting tool</p> <h2>SYNOPSIS</h2>
<pre><code>halibut [options] file1.but [file2.but ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>halibut</b> reads the given set of input files, assembles them into a document, and outputs that document in one or more formats.</p>
<p>The available command-line options can configure what formats Halibut should output in, and can also configure other things about the way Halibut works.</p> <h2>OPTIONS</h2>
<p>The command-line options supported by <b>halibut</b> are:</p>
<dl> 
<dt><b>--text</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in plain text format. If the optional <i>filename</i> parameter is supplied, the output text file will be given that name. Otherwise, the name of the output text file will be as specified in the input files, or <b>output.txt</b> if none is specified at all.</dd> 
<dt><b>--html</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate one or more output files in HTML format. If the optional <i>filename</i> parameter is supplied, there will be precisely one HTML output file with that name, containing the whole document. Otherwise, there may be one or more than one HTML file produced as output; this, and the file names, will be as specified in the input files, or given a set of default names starting with <b>Contents.html</b> if none is specified at all.</dd> 
<dt><b>--chm</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in Windows HTML Help format. If the optional <i>filename</i> parameter is supplied, the output help file will be given that name. Otherwise, the name of the output help file will be as specified in the input files, or <b>output.chm</b> if none is specified at all.</dd> 
<dt><b>--winhelp</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in old-style Windows Help format. If the optional <i>filename</i> parameter is supplied, the output help file will be given that name. Otherwise, the name of the output help file will be as specified in the input files, or <b>output.hlp</b> if none is specified at all.</dd>
</dl> <p>The output help file must have a name ending in <b>.hlp</b>; if it does not, <b>.hlp</b> will be added. A secondary contents file will be created alongside the main help file, with the same name except that it will end in <b>.cnt</b> (for example <b>output.cnt</b>, if the main file is <b>output.hlp</b>).</p> <dl> 
<dt><b>--man</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in Unix <b>man</b> page format. If the optional <i>filename</i> parameter is supplied, the output <b>man</b> page will be given that name. Otherwise, the name of the output <b>man</b> page will be as specified in the input files, or <b>output.1</b> if none is specified at all.</dd> 
<dt><b>--info</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an <b>info</b> file. If the optional <i>filename</i> parameter is supplied, the output <b>info</b> file will be given that name. Otherwise, the name of the output <b>info</b> file will be as specified in the input files, or <b>output.info</b> if none is specified at all.</dd>
</dl> <p>By default, unless configured otherwise using the <b>\cfg{info-max-file-size}{0}</b> directive, the <b>info</b> output will be split into multiple files. The main file will have the name you specify; the subsidiary files will have suffixes <b>-1</b>, <b>-2</b> etc.</p> <dl> 
<dt><b>--pdf</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in PDF format. If the optional <i>filename</i> parameter is supplied, the PDF output file will be given that name. Otherwise, the name of the output PDF file will be as specified in the input files, or <b>output.pdf</b> if none is specified at all.</dd> 
<dt><b>--ps</b>[<b>=</b><i>filename</i>]</dt> 
<dd>Makes Halibut generate an output file in PostScript format. If the optional <i>filename</i> parameter is supplied, the PostScript output file will be given that name. Otherwise, the name of the output PostScript file will be as specified in the input files, or <b>output.ps</b> if none is specified at all.</dd> 
<dt><b>-C</b><i>word</i><b>:</b><i>word</i>[<b>:</b><i>word</i>...]</dt> 
<dd>Adds a configuration directive to the input processed by Halibut. Using this directive is exactly equivalent to appending an extra input file to the command line which contains the directive <b>\cfg{</b><i>word</i><b>}{</b><i>word</i><b>}{</b><i>word</i>...<b>}</b>.</dd> 
<dt><b>--input-charset=</b><i>charset</i></dt> 
<dd>Changes the assumed character set for input files from the default of ASCII.</dd> 
<dt><b>--list-charsets</b></dt> 
<dd>Makes Halibut list character sets known to it.</dd> 
<dt><b>--list-fonts</b></dt> 
<dd>Makes Halibut list fonts known to it, either intrinsically or by being passed as input files.</dd> 
<dt><b>--precise</b></dt> 
<dd>Makes Halibut report the column number as well as the line number when it encounters an error in an input file.</dd> 
<dt><b>--help</b></dt> 
<dd>Makes Halibut display a brief summary of its command-line options.</dd> 
<dt><b>--version</b></dt> 
<dd>Makes Halibut report its version number.</dd> 
<dt><b>--licence</b></dt> 
<dd>Makes Halibut display its licence (MIT).</dd>
</dl> <h2>MORE INFORMATION</h2>
<p>For more information on Halibut, including full details of the input file format, look in the full manual. If this is not installed locally on your system, you can also find it at the Halibut web site:</p>
<p><b>https://www.chiark.greenend.org.uk/~sgtatham/halibut/</b></p> <h2>BUGS</h2>
<p>This man page isn't terribly complete.</p>
