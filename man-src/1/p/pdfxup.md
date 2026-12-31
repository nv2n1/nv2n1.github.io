---

title: "pdfxup(1)"
name: "pdfxup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfxup/"
description: "pdfxup – n-up tool with reduced margins"
---

<p>pdfxup – n-up tool with reduced margins</p> <h2>SYNOPSIS</h2>
<pre><code>pdfxup [OPTIONS] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>pdfxup creates a PDF document where each page is obtained by combining several pages of a PDF file given as output. The important feature of pdfxup, compared to similar programs, is that it tries to compute the (global) bounding box of the input PDF file, in order to remove the margins and to keep the text only. Instead of having the font size divided by 2 (for the case of 2-up output), in some case you may end up with almost the same font size as in the original document (as is the case for a default 'article' document produced by LaTeX).</p>
<p>pdfxup uses ghostscript for computing the maximal bounding box of (some of) the pages of the document, and then uses pdflatex (with graphicx package) in order to produce the new document.</p> <h2>OPTIONS</h2>
<p>pdfxup accepts numerous options. The most important ones are:</p>
<dl> 
<dt><b>-x</b> m, <b>--columns</b> m</dt> 
<dd>sets the number of columns of the output file (default 2);</dd> 
<dt><b>-y</b> n, <b>--rows</b> n</dt> 
<dd>sets the number of lines of the output file (default 1);</dd> 
<dt><b>-nup</b> m<b>x</b>n, <b>--nup</b> m<b>x</b>n</dt> 
<dd>sets the number of rows and columns of the output file (default 2x1);</dd> 
<dt><b>-l</b> (0|1), <b>--landscape</b>, <b>--portrait</b></dt> 
<dd>sets orientation of paper (of final document);</dd> 
<dt><b>-cf</b> file, <b>--config </b> file, <b>--mode </b> file</dt> 
<dd>reads file (with extension <b>.xup</b>) and uses options defined in that file (see below for details about <b>.xup</b> files). All options are processed in the order the appear on the command-line, so that it is possible to modify the options set in the configuration file (and it is even possible to include several configuration files, the later one overwriting the options set by the previous ones). Files are looked-up using kpsewhich (if available).</dd> 
<dt><b>-b</b> (le|se), <b>--booklet</b> (le|se)</dt> 
<dd>configure for printing as a booklet. Value 'le' (which is the default value when <b>-b</b> is used with no argument) means that two-sided printing is in 'long-edge' mode (you turn from one page to the next along the long edge of the paper). 'se' is the 'short-edge' option.</dd> 
<dt><b>-c</b>, <b>--clip</b>, <b>-nc</b>, <b>--no-clip</b></dt> 
<dd>clip (or don't clip) pages to the computed bounding box. By default, content is clipped, to avoid overlap between neighbouring pages. With <b>--no-clip</b>, anything outside the bounding box will be displayed.</dd> 
<dt><b>-o</b> file, <b>--output</b> file</dt> 
<dd>name of output file.</dd> 
<dt><b>-i</b></dt> 
<dd>ask before overwriting output file.</dd> 
<dt><b>-ow</b></dt> 
<dd>overwrite output file without asking.</dd> 
<dt><b>-ps</b> s, <b>--paper</b> s</dt> 
<dd>sets paper size (default a4). The name must be known by package geometry (more precisely, &quot;&lt;s&gt;paper&quot; should be defined in that package).</dd> 
<dt><b>-fw</b> d, <b>--framewidth</b> d</dt> 
<dd>width of the frame around each page (default 0.4pt). Set to 0pt to have no frame at all.</dd> 
<dt><b>-tf</b> [0|1], <b>--tight-frame</b> [0|1]</dt> 
<dd>whether the frame should be tight around the page, leaving horizontal white space outside the frame, or should be wide and span the whole available width.</dd> 
<dt><b>-im</b> d, <b>--innermargins</b> d</dt> 
<dd>inner margin between frame and page (default 5pt).</dd> 
<dt><b>-m</b> d, <b>--margins</b> d</dt> 
<dd>margin of pages of the new document (default 5pt).</dd> 
<dt><b>-is</b> d, <b>--intspaces</b> d</dt> 
<dd>space between different pages (default 1pt).</dd> 
<dt><b>-p</b> list, <b>--pages</b> list</dt> 
<dd>only consider sublist of pages of input document. List is a comma-separated list of pages or ranges pages of the form a-b; a can be omitted to start from first page, and b can be omitted to end at the last page. Therefore, &quot;<b>-p</b> -&quot; (which is the default) includes all pages. Also allows modulo, so that &quot;<b>-p</b> 0%2&quot; would include only even-numbered pages.</dd> 
<dt><b>-bb</b> list, <b>--bb</b> list</dt> 
<dd>only consider sublist of pages of input document for computing bounding box.</dd> 
<dt><b>-nobb</b> list, <b>--no-bb</b> list</dt> 
<dd>omit list of pages of input document from computation of bounding box.</dd> 
<dt><b>-g</b>, <b>--get-bb</b></dt> 
<dd>only compute (and output) bounding box. Will not produce any output file.</dd> 
<dt><b>-kbb</b>, <b>--keep-bb</b></dt> 
<dd>do not compute bounding box, preserve current margins.</dd> 
<dt><b>-s</b> x y W H, <b>--set-bb</b> x y W H</dt> 
<dd>set the bounding box to the given values. Values are in pt; the first two elements correspond to the lower left corner, while the last two represent the width and height of the part to be displayed.</dd> 
<dt><b>-w</b> file, <b>--watermark</b> file</dt> 
<dd>use file as background watermark. file can be any format accepted by pdflatex (e.g. png or pdf). If file is a multipage PDF file, page n of the watermark file is used with page n of the input file, and the last page of the watermark file is repeated if the input file has more pages.</dd> 
<dt><b>-wp</b> p, <b>--watermark-period</b> p</dt> 
<dd>repeat the last p pages of the watermark file instead of only the last one.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>debug mode: keep intermediary files.</dd> 
<dt><b>-col</b>, <b>--column-mode</b>, <b>--vertical</b></dt> 
<dd>fill in pages top-down first (instead of the default left-to-right mode). By default, pages are inserted from left-to-right, until the line is full; with this option, pages are inserted from top to bottom, until the column is full. For instance: <pre>           ---------                     ---------
row-mode  | 1  2  3 |      column-mode  | 1  4  7 |
          | 4  5  6 |                   | 2  5  8 |
          | 7  8  9 |                   | 3  6  9 |
           ---------                     ---------
    </pre> </dd> 
<dt><b>-row</b>, <b>--row-mode</b>, <b>--horizontal</b></dt> 
<dd>fill in pages left to right.</dd> 
<dt><b>-bal</b>, <b>--balance-last</b></dt> 
<dd>balance last page: when using column mode, the pages are filled in from top to bottom, and the last page is no exception. Still, it may be prefered that the columns in the last page remains &quot;balanced&quot;, which is what this option achieves. Symmetrically, in row mode, this option would balance the rows. <pre>                 ---------                        ---------
row, no-balance | 1  2  3 |  column, no-balance  | 1  4    |
                | 4  5    |                      | 2  5    |
                |         |                      | 3       |
                 ---------                        ---------
                 ---------                        ---------
   row, balance | 1  2    |     column, balance  | 1  3  5 |
                | 3  4    |                      | 2  4    |
                | 5       |                      |         |
                 ---------                        ---------
    </pre> </dd> 
<dt><b>-V [0-3]</b>, <b>--verbose</b> [0-3]</dt> 
<dd>select verbosity (default: 1).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>run quietly (equiv. '-V 0').</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message and exit.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Configuration files (extension <b>.xup</b>) are bash scripts used to set some variables. If option &quot;<b>--config-file</b> &lt;file&gt;&quot; (or equivalent) is used, &lt;file&gt; is looked up with kpsewhich first, if it contains no '/'. If kpsewhich does not find it, then pdfxup checks if the file exists (using 'test -e') before sourcing it (the <b>PATH</b> variable will not be used to find it).</p>
<p>The script should only set some internal variables of pdfxup, such as <b>NB_ROWS</b>, <b>NB_COLUMNS</b>, <b>LANDSCAPE</b> (to set up a predefined layout). It can be used to set the bounding box, but it is often better to compute it on the first few pages of the document. Here are some examples of lines that can be put in a <b>.xup</b> file:</p>
<dl> 
<dt><b>NB_COLUMNS=1</b></dt> 
<dd>set the number of columns to 1</dd> 
<dt><b>NB_ROWS=2</b></dt> 
<dd>set the number of rows to 2</dd> 
<dt><b>LANDSCAPE=0</b></dt> 
<dd>set portrait mode</dd> 
<dt><b>KEEP_ORIG_BBOX=1</b></dt> 
<dd>do not crop margins</dd> 
<dt><b>SET_BBOX=&quot;75 47 540 755&quot;</b></dt> 
<dd>set bounding box: lower left=(75,47); upper right=(540,755)</dd> 
<dt><b>TIGHT_FRAME=1</b></dt> 
<dd>set tight frames around pages</dd> 
<dt><b>INNER_MARGINS=10pt</b></dt> 
<dd>set margin around each page (inside the frame) to 10pt</dd> 
<dt><b>INTERM_SPACES=10pt</b></dt> 
<dd>set space between pages to 10pt</dd> 
<dt><b>FRAME_WIDTH=2mm</b></dt> 
<dd>set frame width to 2mm  </dd>
</dl>
<p>Other available variables can be found in the <b>setdefaultvalues</b> function.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b># pdfxup file.pdf</b></dt> 
<dd>produces 2-up pdf file from file.pdf.</dd> 
<dt><b># pdfxup -bb 1-4 file.pdf</b></dt> 
<dd>same behaviour, but computes the bounding box only using the first 4 pages (this saves time when processing long documents).</dd> 
<dt><b># pdfxup -b -o booklet.pdf file.pdf</b></dt> 
<dd>same behaviour, but creates a booklet (as booklet.pdf).</dd> 
<dt><b># pdfxup -kbb -x1 -y2 -l0 beamer-frames.pdf</b></dt> 
<dd>arranges 2 beamer frames per page (not reducing margins).</dd> 
<dt><b># pdfxup --mode beamer2 beamer-frames.pdf</b></dt> 
<dd>arranges PDF pages according to beamer2.xup configuration file.</dd> 
<dt><b># pdfxup -kbb -x2 -y2 -l beamer-frames.pdf:1-12,15-19</b></dt> 
<dd>arranges 4 beamer frames per page (not reducing margins), including only frames 1 to 12 and 15 to 19.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gs/">gs</a>(1), <a href="/docs/linux/man/1-pdflatex/">pdflatex</a>(1)</p> <h2>AUTHOR</h2>
<p>Nicolas Markey (pdfxup@markey.fr)</p>
