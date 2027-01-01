---
title: "memoize-extract(1)"
name: "memoize-extract"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memoize-extract/"
description: "memoize-extract.pl, memoize-extract.py – Extract extern pages out of the PDF"
---

<p>memoize-extract.pl, memoize-extract.py – Extract extern pages out of the PDF</p> <h2>SYNOPSIS</h2>
<p>memoize-extract.pl [OPTIONS] document.mmz</p><p>memoize-extract.py [OPTIONS] document.mmz</p><h2>DESCRIPTION</h2>
<p><b>memoize-extract</b> is a script accompanying Memoize, a TeX package which allows the author to reuse the results of compilation-intensive code such as TikZ pictures.</p>
<p>Memoize dumps the created externs (boxes containing the typeset material to be reused) onto their own pages in the produced PDF file. It is the job of <b>memoize-extract</b> to extract these extern pages into separate PDF files. At subsequent compilations, Memoize will include those extern files into the document, without compiling their source again.</p>
<p>Memoize communicates with <b>memoize-extract</b> through file <i>document.mmz</i>. When <i>document.tex</i> is compiled to produce <i>document.pdf</i>, Memoize produces <i>document.mmz</i>, which records which pages in the produced document are extern pages and to which extern files they should be extracted. Therefore, after compiling <i>document.tex</i>, the externs should be extracted by <b>memoize-extract</b> <i>document.mmz</i>.</p>
<p><i>document.mmz</i> may also be given as document* or <i>document.tex</i>. When environment variable <i>TEXMF_OUTPUT_DIRECTORY</i> is set, this filename is relative to the output directory specified by this variable.</p>
<p><i>document.mmz</i> also records the expected width and height of each extern. In case of a mismatch, <b>memoize-extract</b> refuses to extract the page and removes the extern file if it already exist, and prints a warning message to the standard error. The script also refuses to extract the page if a (c)c-memo associated to the extern does not exist. See also section SECURITY.</p>
<p>The Perl (.pl) and the Python (.py) version of the script are functionally equivalent. The Perl script requires library <a href="https://metacpan.org/pod/PDF::API2">PDF::API2</a>, and the Python script requires library <a href="https://pypi.org/project/pdfrw2">pdfrw2</a>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P, --pdf</b> <i>filename.pdf</i></dt> 
<dd>The externs will be extracted from <i>filename.pdf</i>. By default, they are extracted from <i>document.pdf</i>.</dd> 
<dt><b>-p, --prune</b></dt> 
<dd>Remove the extern pages from the PDF after extraction.</dd> 
<dt><b>-k, --keep</b></dt> 
<dd>Do not modify the <i>document.mmz</i> to mark the externs as extracted. By default, they are commented out to prevent double extraction.</dd> 
<dt><b>-F, --format</b> <i>latex</i>|<i>plain</i>|<i>context</i></dt> 
<dd>When this option is given, the script assumes that it was called from within a TeX compilation of a document in the given format: it prefixes all output by the script name, and creates a log file <i>document.mmz.log</i>, which receives any extraction-related warnings and errors.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Extract the extern even if the size-check fails.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don’t describe what’s happening.</dd> 
<dt><b>-m, --mkdir</b></dt> 
<dd>A paranoid <i>mkdir -p</i>. (No extraction occurs, <i>document.mmz</i> is interpreted as a directory name, which may end in any suffix; no suffix mangling is performed.)</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show the Memoize version number and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help and exit.</dd>
</dl> <h2>SECURITY</h2>
<p>This script respects the restrictions on file input and output imposed by the TeX configuration, more precisely, the variables <i>openin_any</i> and <i>openout_any</i> of the <b>kpathsea</b> library (https://tug.org/kpathsea). You can inspect the values of these variables by executing kpsewhich -var-value=openin_any and kpsewhich -var-value=openout_any. The interpretation is as follows:</p>
<dl> 
<dt><b>a</b> (or <b>y</b> or <b>1</b>) any</dt> 
<dd>Allows any file to be opened.</dd> 
<dt><b>r</b> (or <b>n</b> or <b>0</b>) restricted</dt> 
<dd>Means disallowing special file names.</dd> 
<dt><b>p</b> (or any other value) paranoid</dt> 
<dd>Means being really paranoid: disallowing special file names and restricting input/output files to be in or below the working directory or the directory specified by <i>TEXMFOUTPUT</i> or <i>TEXMF_OUTPUT_DIRECTORY</i>. <i>TEXMFOUTPUT</i> may be set either in <i>texmf.cnf</i> (e.g. by <b>tlmgr</b>) or as an environment variable. <i>TEXMF_OUTPUT_DIRECTORY</i> may only be set as an environment variables; it is automatically set by TeX when called by <i>-output-directory</i> option (starting in TeXLive 2024).</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The externs were successfully extracted. This exit code is returned even if no externs need to be extracted, or if <i>document.mmz</i> does not exist.</dd> 
<dt><b>10</b></dt> 
<dd>A warning also reported back to the compilation when given option <b>--format</b>. Currently, either: (i) size-mismatch; (ii) a non-existing associated (c)c-memo file; or (iii) unavailable <i>kpsewhich</i>.</dd> 
<dt><b>11</b></dt> 
<dd>An error also reported back to the compilation when given option <b>--format</b>. Currently, either: (i) a corrupted document PDF, or (ii) a kpathsea permission error.</dd>
</dl>
<p>Other exit codes are as produced by the underlying scripting language (Perl of Python).</p> <h2>SEE ALSO</h2>
<p><a href="https://ctan.org/pkg/memoize">Memoize manual</a>, section 6.6.1.</p>
