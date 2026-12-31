---

title: "pdfjam(1)"
name: "pdfjam"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfjam/"
description: "pdfjam – A shell script for manipulating PDF files"
---

<p>pdfjam – A shell script for manipulating PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>pdfjam [options] [--] [file[pages]]...</code></pre><h2>DESCRIPTION</h2>
<p>pdfjam assembles a list of documents (pdf, ps, eps, jpg or png) into a single pdf. It allows to rotate, scale, reorder and combine pages freely using the power of the 'pdfpages' and 'graphicx' LaTeX packages.</p>
<p>Output is written to a generated name (unless specified via <b>--outfile</b>). The input files are embedded as graphics in the output. Especially jpg files are kept as is without transcoding. Input from stdin is supported by specifying <i>/dev/stdin</i> as a file and is the default if no file is given.</p>
<p>By specifying <i>pages</i> it is possible to specfiy which pages to include in which order. The default '-' selects all pages. An example:</p>
<dl> 
 
<dd>pdfjam file1 '{},2,4-6,9-' ...</dd>
</dl>
<p>makes an empty page, followed by pages 2,4,5,6 of file1, followed by pages 9 onwards (up to the end of file1).</p>
<p>A page selection can be applied to more than one file, e.g.,</p>
<dl> 
 
<dd>pdfjam file1 file2 file3 last-1 ...</dd>
</dl>
<p>applies page selection 'last-1' (reverting the page order) to all three files; but for example</p>
<dl> 
 
<dd>pdfjam file1 file2 2- file3 1-7 ...</dd>
</dl>
<p>would apply the page selection '2-' to file1 and file2, and '1-7' to file3. A page selection applies to all the files *immediately* preceding it in the argument list.</p>
<p>See the pdfpages manual for more details on pagespec syntax.</p> <h2>OPTIONS TO PDFPAGES AND GRAHPICX</h2>
<p>Key value options to 'pdfpages' and 'graphicx' can be specified as <i>--key value</i>.</p> <h2>META OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output this text only; no processing of PDF files.</dd> 
<dt><b>--configpath</b></dt> 
<dd>Output the 'configpath' variable and exit immediately; no processing of PDF files.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output the version number of pdfjam and exit immediately; no processing of PDF files.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress verbose commentary on progress.</dd>
</dl> <h2>PROCESSING OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
<dd>Run pdfjam sequentially on each input file in turn, and produce a separate output file for each input, rather than the default coalescing behaviour. For the location of output files, see <b>--outfile</b>. The <b>--batch</b> option cannot be used in the case of input from stdin.</dd> 
<dt><b>-o</b>, <b>--outfile</b> name</dt> 
<dd>Specifies where the output file(s) will go. If 'name' is an existing directory, pdfjam will attempt to write its output PDF file(s) there, with name(s) derived from the input file name(s) and the <b>--suffix</b> option (see below). Otherwise the output pdf will be written at 'name'.</dd> 
<dt><b>--suffix</b> string</dt> 
<dd>Specifies a suffix for output file names, to be used when <b>--outfile</b> is unspecified or a directory. The STRING must not have zero length.</dd> 
<dt><b>--checkfiles</b>, <b>--no-checkfiles</b></dt> 
<dd>If the Unix 'file' utility is available, the output of 'file <b>-Lb</b> FILE1' should be 'PDF document...' where '...' gives version information. If this is the case on your system you should use <b>--checkfiles</b>; otherwise use <b>--no-checkfiles</b>, in which case all input files must have the correct extensions (.pdf, .ps, .eps .jpg, .jpeg, .png, or their uppercase variants).</dd> 
<dt><b>--latex</b> pathtolatex</dt> 
<dd>Specify the LaTeX engine to be used (one of pdflatex, xelatex, lualatex). The pathtolatex string must be the full path to a suitable LaTeX executable (for example <i>/usr/bin/xelatex</i> on many unix systems).</dd> 
<dt><b>--tidy</b>, <b>--no-tidy</b></dt> 
<dd>Specify whether the temporary directory created by pdfjam should be deleted. Use '--no-tidy' or '--builddir' (see below) to help debug most errors.</dd> 
<dt><b>--builddir</b> path</dt> 
<dd>Specifies a build directory to be used in place of a temporary one. Existing files inside will be overwritten. Overrides <b>--tidy</b>.</dd> 
<dt><b>--runs</b> N</dt> 
<dd>Run latex N times, for each output document made.</dd> 
<dt><b>--vanilla</b></dt> 
<dd>Suppress the reading of any pdfjam configuration files.</dd> 
<dt><b>--enc</b></dt> 
<dd>Specify a command-line encoding</dd>
</dl> <h2>PAPER OPTIONS</h2>
<dl> 
<dt><b>--paper</b> papername, <b>--papername</b></dt> 

<dd>Specify a LaTeX paper size, for example '--paper a4' or simply '--a4paper' for ISO A4 paper. A wide range of paper sizes is available thanks to the LaTeX 'geometry' package. For details see documentation for LaTeX and/or the 'geometry' package. If no default value is set, obtain the system’s default paper via libpaper, falling back to A4.</dd></dl>
<dl> 
<dt><b>--papersize</b> width,height</dt> 
<dd>Specify a custom paper size in points = 1/72 inch (known as bp in LaTeX and as pt in other software), e.g. <b>--papersize</b> 612,792. Units may also be specified explicitly, e.g. <b>--papersize</b> 10in,18cm.</dd> 
<dt><b>--landscape</b>, <b>--no-landscape</b></dt> 
<dd>Specify landscape page orientation (or not) in the output PDF file.</dd> 
<dt><b>--twoside</b>, <b>--no-twoside</b></dt> 
<dd>Specify (or not) the 'twoside' document class option.</dd> 
<dt><b>--other-edge</b>, <b>--no-other-edge</b></dt> 
<dd>Rotate every odd page by 180 degrees (or not). Thus changes along which edge the pages are flipped in duplex printing.</dd> 
<dt><b>--pagecolor</b> rgbspec</dt> 
<dd>Specify a background colour for the output pages. The RGBSPEC must be a comma-separated triple of integers between 0 and 255. An example: <b>--pagecolor</b> 150,200,150. Default is no background colour.</dd>
</dl> <h2>PDFINFO OPTIONS</h2>
<dl> 
<dt><b>--keepinfo</b>, <b>--no-keepinfo</b></dt> 
<dd>Preserve (or not) Title, Author, Subject and Keywords (from the last input PDF file, if more than one) in the output PDF file. This requires the pdfinfo utility, from the poppler-utils package, and the LaTeX 'hyperref' package; if either of those is not available, '--keepinfo' is ignored.</dd> 
<dt><b>--pdftitle</b> string, <b>--pdfauthor</b> string,</dt> 
<dd><b>--pdfsubject</b> string, <b>--pdfkeywords</b> string Provide text for the Title, Author, Subject and Keywords in the output PDF file. Requires the LaTeX 'hyperref' package. These options, individually, override <b>--keepinfo</b>.</dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt><b>--preamble</b> string</dt> 
<dd>Append the supplied STRING to the preamble of the LaTeX source file(s), immediately before the '\begin{document}' line to load LaTeX packages or set global options. An example:</dd>
<dd>pdfjam <b>--nup</b> 2x2 myfile.pdf <b>-o</b> myfile-4up.pdf <b>--preamble</b> '\usepackage{fancyhdr} \pagestyle{fancy}'</dd></dl>
<p>If '--preamble' is used more than once in the call, the supplied preamble strings are concatenated. For a note on avoiding clashes, see the README file, also available at https://github.com/pdfjam/pdfjam.</p>
<dl> 
<dt><b>--</b></dt> 
<dd>Signals end of options processing.</dd>
</dl> <h2>PDFPAGES AND GRAPHICX OPTIONS</h2>
<dl> 
<dt><b>--KEY</b> VALUE</dt> 
<dd>Specify options to '\includepdfmerge', in the LaTeX 'pdfpages' package. See the the pdfpages documentation (usually 'texdoc pdfpages') for more information. Here KEY is the name of any of the many options for '\includepdfmerge', and VALUE is a corresponding value. Examples:</dd>
<dd><b>--nup</b> 2x1 (for 2-up side-by-side imposition)</dd> 
 
<dd><b>--scale</b> 0.7 (to scale all input pages to 70% size)</dd> 
 
<dd><b>--offset</b> '1cm 0.5cm' (to offset all pages <b>--</b> note the quotes!)</dd> 
 
<dd><b>--frame</b> true (to put a frame round each input page)</dd> 
 
<dd><b>--booklet</b> true (to reorder the pages in signatures, generally useful with <b>--nup</b>)</dd> 
 
<dd><b>--signature</b> N (specify the signature size, as the number of original pages in a signature in the final document. Caveat: booklet is a short form for signature, so if you use <b>--booklet true</b>, signature will be ignored)</dd> 
 
<dd><b>--trim</b> '1cm 2cm 1cm 2cm' <b>--clip</b> true (to trim those amounts from left, bottom, right and top, respectively, of input pages)</dd> 
 
<dd><b>--angle</b> NNN (The angle of rotation in degrees. Angles that are not either 0, 90, 180 or 270 will still create straight rectangular pages, only the content will be rotated.)</dd></dl> <h2>CONFIGURATION FILES</h2>
<p>Defaults for the options <b>--suffix</b>, <b>--keepinfo</b>, <b>--paper</b>, <b>--outfile</b>, <b>--landscape</b>, <b>--twoside</b>, <b>--tidy</b>, <b>--latex</b>, <b>--runs</b>, <b>--checkfiles</b> and <b>--preamble</b> can be set in site-wide or user-specific configuration files. The files searched are</p>
<dl> 
 
<dd>/etc/pdfjam.conf /usr/share/etc/pdfjam.conf /usr/local/share/pdfjam.conf /usr/local/etc/pdfjam.conf $XDG_CONFIG_HOME/pdfjam.conf $HOME/.pdfjam.conf</dd>
</dl>
<p>This list can be changed by editing 'configpath' in the pdfjam script. All of these files are ignored if the <b>--vanilla</b> argument is used.</p> <h2>AUTHORS</h2>
<p>David Firth (2002 to 2019), Reuben Thomas (2020 to 2024), Markus Kurtz (since 2024)</p> <h2>SEE ALSO</h2>
<p>The LaTeX packages graphicx (https://ctan.org/pkg/graphicx) and pdfpages (https://ctan.org/pkg/pdfpages). For including eps files, see the epstopdf package (https://ctan.org/pkg/epstopdf).</p>
<p>For more information, including a sample configuration file, see https://github.com/pdfjam/pdfjam.</p>
