---

title: "ansifilter(1)"
name: "ansifilter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansifilter/"
description: "Ansifilter – ANSI escape code processor and converter"
---

<p>Ansifilter – ANSI escape code processor and converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>ansifilter [d:i:F:m:o:r:s:e:fhptvHRT] [-i input file] [-o output file] [--text] [--html] [--latex] [--tex] [--rtf] [input files]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ansifilter</b> is a small utility to handle text files containing ANSI terminal escape codes. The command sequences may be stripped or be interpreted to generate formatted output (HTML, LaTeX, TeX, RTF).</p>
<p>See the README file for details.</p> <h2>File options</h2>
<dl> 
<dt><b>-i</b>, <b>--input</b>=&lt;<i>file</i>&gt; (default stdin)</dt> 
<dd>Name of input file</dd> 
<dt><b>-o</b>, <b>--output</b>=&lt;<i>file</i>&gt; (default stdout)</dt> 
<dd>Name of output file</dd> 
<dt><b>-O</b>, <b>--outdir</b>=&lt;<i>dir</i>&gt;</dt> 
<dd>Name of output directory</dd> 
<dt><b>-t</b>, <b>--tail</b></dt> 
<dd>Continue reading after end-of-file (like tail -f). Use system tail if available.</dd> 
<dt><b>-x</b>, <b>--max-size</b>=&lt;<i>size</i>&gt;</dt> 
<dd>Set maximum input file size (examples: 512M, 1G; default: 256M)  </dd>
</dl> <h2>Output formats</h2>
<dl> 
<dt><b>-T</b>, <b>--text</b></dt> 
<dd>Output text (default)</dd> 
<dt><b>-H</b>, <b>--html</b></dt> 
<dd>Output HTML</dd> 
<dt><b>-M</b>, <b>--pango</b></dt> 
<dd>Output Pango markup</dd> 
<dt><b>-L</b>, <b>--latex</b></dt> 
<dd>Output LaTeX</dd> 
<dt><b>-P</b>, <b>--tex</b></dt> 
<dd>Output Plain TeX</dd> 
<dt><b>-R</b>, <b>--rtf</b></dt> 
<dd>Output RTF</dd> 
<dt><b>-B</b>, <b>--bbcode</b></dt> 
<dd>Output BBCode</dd> 
<dt><b>-S</b>, <b>--svg</b></dt> 
<dd>Output SVG  </dd>
</dl> <h2>Format options</h2>
<dl> 
<dt><b>-a</b>, <b>--anchors</b>(=<i>self</i>)</dt> 
<dd>Add HTML line anchors (opt: self referencing, assumes -l)</dd> 
<dt><b>-d</b>, <b>--doc-title</b></dt> 
<dd>Set HTML/LaTeX/SVG document title</dd> 
<dt><b>-f</b>, <b>--fragment</b></dt> 
<dd>Omit HTML header and footer</dd> 
<dt><b>-F</b>, <b>--font</b>=&lt;<i>font</i>&gt;</dt> 
<dd>Set HTML/RTF/SVG font face</dd> 
<dt><b>-k</b>, <b>--ignore-clear</b>(=<i>false</i>)</dt> 
<dd>Do not adhere to clear (ESC K) commands (default: true)</dd> 
<dt><b>-c</b>, <b>--ignore-csi</b></dt> 
<dd>Do not adhere to CSI commands (useful for UTF-8 input)</dd> 
<dt><b>-l</b>, <b>--line-numbers</b></dt> 
<dd>Print line numbers in output file</dd> 
<dt><b>-m</b>, <b>--map</b>=&lt;<i>path</i>&gt;</dt> 
<dd>Read color mapping file (see README)</dd> 
<dt><b>-r</b>, <b>--style-ref</b>=&lt;<i>rf</i>&gt;</dt> 
<dd>Set HTML/TeX/LaTeX/SVG stylesheet path</dd> 
<dt><b>-s</b>, <b>--font-size</b>=&lt;<i>num</i>&gt;</dt> 
<dd>Set HTML/RTF/SVG font size</dd> 
<dt><b>-e</b>, <b>--encoding</b>=&lt;<i>enc</i>&gt;</dt> 
<dd>Set HTML encoding (must match input file encoding); omit encoding information if enc=NONE</dd> 
<dt><b>-p</b>, <b>--plain</b></dt> 
<dd>Ignore ANSI formatting information</dd> 
<dt><b>-w</b>, <b>--wrap</b>=&lt;<i>len</i>&gt;</dt> 
<dd>Wrap long lines</dd> 
<dt><b>-g</b>, <b>--no-default-fg</b></dt> 
<dd>Omit default foreground color</dd> 
<dt><b>--no-trailing-nl</b></dt> 
<dd>Omit trailing newline</dd> 
<dt><b>--no-version-info</b></dt> 
<dd>Omit version info comment</dd> 
<dt><b>--wrap-no-numbers</b></dt> 
<dd>Omit line numbers of wrapped lines (assumes -l)</dd> 
<dt><b>--derived-styles</b></dt> 
<dd>Output dynamic stylesheets (HTML/SVG)  </dd>
</dl> <h2>ASCII art options</h2>
<dl> 
<dt><b>--art-cp437</b></dt> 
<dd>Parse codepage 437 ASCII art (HTML and RTF output)</dd> 
<dt><b>--art-bin</b></dt> 
<dd>Parse BIN/XBIN ASCII art (HTML output, no stdin)</dd> 
<dt><b>--art-tundra</b></dt> 
<dd>Parse Tundra ANSI art (HTML output, no stdin)</dd> 
<dt><b>--art-width</b></dt> 
<dd>Set ASCII art width (default 80)</dd> 
<dt><b>--art-height</b></dt> 
<dd>Set ASCII art height (default 150)  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version and license info  </dd>
</dl>
<p>If no in- or output files are specified, stdin and stdout will be used for in- or output. Plain text will be generated, if no output format is given. Parsing XBIN files overrides --art-width, --art-height and --map options. The ANSI art file formats BIN, XBIN and TND cannot be read from stdin.</p>
 <h2>Examples</h2>
<p>File conversions:</p>
<p>ansifilter -i text_with_ansi.txt -o text_without_ansi.txt</p>
<p>tail -f server.log | ansifilter</p>
<p>ansifilter *.txt</p>
 <h2>AUTHORS</h2>
<p>Andre Simon &lt;a.simon@mailbox.org&gt;</p> <h2>SEE ALSO</h2>
<p>More information at http://www.andre-simon.de/.</p>
