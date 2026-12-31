---

title: "barcode(1)"
name: "barcode"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barcode/"
description: "barcode – a standalone program to convert text strings to printed bars"
---

<p>barcode – a standalone program to convert text strings to printed bars</p> <h2>SYNOPSIS</h2>
<pre><code>barcode [[-b - | string] | [-i - | input_file]] [-e encoding] [-o - | outfile] [ other-flags ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>barcode</b> command as provided by <b>barcode</b> package.</p>
<p>GNU <b>barcode</b> is a standalone program that converts text strings to printed bars. It is able to read user supplied strings from the command line or a data file (standard input by default) and encode all of them.</p> <h2>OPTIONS</h2>
<p><b>barcode</b> accepts the following options:</p>
<dl> 
<dt>--help or -h</dt> 
<dd>Print a usage summary and exit.</dd> 
<dt>-i &lt;arg&gt;</dt> 
<dd>Specify input file (strings to encode), default is stdin</dd> 
<dt>-o &lt;arg&gt;</dt> 
<dd>Specify output file, default is stdout</dd> 
<dt>-b &lt;arg&gt;</dt> 
<dd>Specify string to encode (use input file if missing)</dd> 
<dt>-e &lt;arg&gt;</dt> 
<dd>Specify encoding type (default is best fit for first string)</dd> 
<dt>-u &lt;arg&gt;</dt> 
<dd>Specify unit to be used (&quot;mm&quot;, &quot;in&quot;, ...). This option is used to decode -g, -t and -p.</dd> 
<dt>-g &lt;arg&gt;</dt> 
<dd>Specify geometry on the page: [&lt;wid&gt;x&lt;hei&gt;][+&lt;margin&gt;+&lt;margin&gt;]</dd> 
<dt>-t &lt;arg&gt;</dt> 
<dd>Specify table geometry: &lt;cols&gt;x&lt;lines&gt;[+&lt;margin&gt;+&lt;margin&gt;]</dd> 
<dt>-m &lt;arg&gt;</dt> 
<dd>Specify internal margin for each item in a table: &lt;xm&gt;[,&lt;ym&gt;]</dd> 
<dt>-n</dt> 
<dd>Be &quot;numeric&quot;: avoid printing text along with the bars</dd> 
<dt>-c</dt> 
<dd>no Checksum character, if the chosen encoding allows it</dd> 
<dt>-E</dt> 
<dd>Print one code as eps file (default: multi-page ps)</dd> 
<dt>-S</dt> 
<dd>Print one code as svg file (default: multi-page ps)</dd> 
<dt>-P</dt> 
<dd>Create PCL output instead of postscript</dd> 
<dt>-p &lt;arg&gt;</dt> 
<dd>Specify page size. Please refer to texinfo doc for more information.</dd> 
<dt>-s</dt> 
<dd>Use streaming mode. Please refer to texinfo doc for more information.</dd>
</dl> <h2>ENCODING TYPES</h2>
<p>The program encodes text strings passed either on the command line (with -b) or retrieved from standard input. The text representation is interpreted according to certain rules. Please refer to texinfo doc as described below for detail introduction.</p>
<p>To get a list of supported encoding type names, please call the program with &quot;-h&quot; option.</p> <h2>REPORTING BUGS</h2>
<p>Please mail bug reports and suggestions to <a href="mailto:bug-barcode@gnu.org">bug-barcode@gnu.org</a> or submit them onto its Bug Tracker on https://savannah.gnu.org/projects/barcode .</p>
<p>Please report Debian-specific bugs using Debian Bug Tracking System.</p> <h2>SEE ALSO</h2>
<p>Full documentation of GNU barcode is available as a texinfo document provided by the authors. Please call <i>info barcode</i> to read it after having GNU Info documentation reader installed.</p>
<p>Project homepage: https://www.gnu.org/software/barcode/</p> <h2>AUTHOR</h2>
<p><a href="mailto:rubini@gnu.org">Alessandro Rubini</a>(maintainer) <br/> <a href="mailto:leob@mailcom.com">Leonid A. Broukhis</a>(several encodings) <br/> <a href="mailto:a.scopece@tin.it">Andrea Scopece</a>(PCL output)</p>
<p>This manual page is written by <a href="mailto:byang@debian.org">Boyuan Yang</a> for the Debian Project (but may be used by others).</p>
