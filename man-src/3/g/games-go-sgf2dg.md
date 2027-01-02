---
title: "Games::Go::Sgf2Dg(3)"
name: "games-go-sgf2dg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg/"
description: "Games::Go::Sgf2Dg – convert Smart Go Format (SGF) files to diagrams similar to those seen in Go books and magazines."
---

<p>Games::Go::Sgf2Dg – convert Smart Go Format (SGF) files to diagrams similar to those seen in Go books and magazines.</p> <h2>SYNOPSIS</h2>
<pre><code>sgf2dg [ option ... ] file[.sgf|.mgt]</code></pre><h2>DESCRIPTION</h2>
<p><b>Games::Go::Sgf2Dg</b> takes a Smart Go Format (SGF) file <i>filename</i> or <i>filename</i>.sgf or <i>filename</i>.mgt and produces a diagram file <i>filename</i>.suffix where suffix is determined by the <b>converter</b> (see below).</p>
<p><b>Games::Go::Sgf2Dg</b> modualizes the sgf2dg script. As such, it parses the command line (<b>@ARGV</b><b></b>) directly, and has only one callable method: <b>run</b>, called as follows (by the sgf2dg script):</p>

<pre>    Games::Go::Sgf2Dg-&gt;run;
</pre>
<p>The default <b>converter</b> is Dg2TeX which converts the Diagram to TeX source code (sgf2dg is a superset replacement for the sgf2tex script and package). If you have the GOOE fonts (provided in the same package as sgf2dg) correctly installed on your system you will be able to tex <i>filename</i>.tex to produce a .dvi file. You can of course embed all or parts of <i>filename</i>.tex into other TeX documents.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h </b> | <b>-help</b></dt> 
<dd>Print a help message and quit.</dd> 
<dt><b>-i</b> | <b>-in</b> &lt;filename&gt; | &lt;filename&gt;.sgf | &lt;filename&gt;.mgt</dt> 
<dd>Specifies the input filename. (STDIN or none for standard input.) This option is not needed in ordinary use.</dd> 
<dt><b>-o</b> | <b>-out</b> &lt;filename&gt;</dt> 
<dd>Specifies the output file. ('STDOUT' for standard output.) If the input file is &lt;filename&gt;, &lt;filename&gt;.sgf or &lt;filename&gt;.mgt, then &lt;filename&gt;.<i>converter</i> is the default (see the <b>converter</b> option). This option is not needed in ordinary usage.</dd> 
<dt><b>-t</b> | <b>-top</b> &lt;top line number&gt;</dt> 
<dd>Specifies the top line to print. Default is 1.</dd> 
<dt><b>-b</b> | <b>-bottom</b> &lt;bottom line number&gt;</dt> 
<dd>Specifies the bottom line to print. Default is 19.</dd> 
<dt><b>-l</b> | <b>-left</b> &lt;left line number&gt;</dt> 
<dd>Specifies the leftmost line to print. Default is 1.</dd> 
<dt><b>-r</b> | <b>-right</b> &lt;right line number&gt;</dt> 
<dd>Specifies the rightmost line to print. Default is 19.</dd> 
<dt><b>-break</b> | <b>-breakList</b> &lt;break list&gt;</dt> 
<dd>'break list' is a list of moves, separated by comma, with no spaces. These are breakpoints: each will be the last move in one diagram.</dd> 
<dt><b>-m</b> | <b>-movesPerDiagram</b> &lt;moves per diagram&gt;</dt> 
<dd>'moves per diagram' is a positive integer, specifying the maximal number of moves per diagram. Default is 50 unless <b>-break</b> or <b>-breakList</b> is set, in which case the default is set to a very large number (10,000). The two options <b>-breakList</b> and <b>-movesPerDiagram</b> may be used together.</dd> 
<dt><b>-n</b> | <b>-newNumbers</b></dt> 
<dd>Begin each diagram with the number 1. The actual move numbers are still used in the label. <p><b>-newNumbers</b> and <b>-doubleDigits</b> are alternative schemes for avoiding three-digit numbers in the diagrams. They should probably not be used together.</p> </dd> 
<dt><b>-d</b> | <b>-doubleDigits</b></dt> 
<dd>If the first move of a diagram exceeds 100, the move number is reduced modulo 100. The actual move numbers are still used in the label. <b>-newNumbers</b> and <b>-doubleDigits</b> are alternative schemes for avoiding three-digit numbers in the diagrams. They should probably not be used together.</dd> 
<dt><b>-rl</b> | <b>-repeatLast</b></dt> 
<dd>The last move in each diagram is the first move in the next. This emulates a common style for annotating Go games.</dd> 
<dt><b>-ic</b> | <b>-ignoreComments</b></dt> 
<dd>Comments embedded in the SGF with the C property are ignored.</dd> 
<dt><b>-il</b> | <b>-ignoreLetters</b></dt> 
<dd>Letters embedded in the SGF with the L or LB property are ignored.</dd> 
<dt><b>-im</b> | <b>-ignoreMarks</b></dt> 
<dd>Marks embedded in the SGF with the M or MA property are ignored.</dd> 
<dt><b>-ip</b> | <b>-ignorePass</b></dt> 
<dd>Passes are ignored. In sgf, a pass is a move at the fictitious point tt. Without this option, sgf2dg indicates passes in the diagram comments.</dd> 
<dt><b>-ia</b> | <b>-ignore all</b></dt> 
<dd>Ignore SGF letters, marks, variations and passes.</dd> 
<dt><b>-firstDiagram</b> &lt;diagram number&gt;</dt> 
<dd>Specifies the first diagram to print. Default is 1.</dd> 
<dt><b>-lastDiagram</b> &lt;diagram number&gt;</dt> 
<dd>Specifies the last diagram to print. Default is to print all diagrams until the end.</dd> 
<dt><b>-coords</b></dt> 
<dd>Adds coordinates to right and bottom edges.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print diagnostic messages as the conversion proceeds. Most SGF properties produce some kind of message.</dd> 
<dt><b>-converter</b> | <b>-convert</b></dt> 
<dd>Selects different output converter plugins. Converters available with the current distribution package are:</dd>
</dl> <dl> 
<dt>Games::Go::Sgf2Dg::Dg2TeX TeX source (default)</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2Mp MetaPost embedded in TeX</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2ASCII simple ASCII diagrams</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2PDF Portable Document Format (PDF)</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2Ps PostScript</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2Tk Perl/Tk NoteBook/Canvas</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2TkPs PostScript via Dg2Tk (Dg2Ps is prefered)</dt> 
 
<dt>Games::Go::Sgf2Dg::Dg2SL Sensei's Library (by Marcel Gruenauer)</dt> 

</dl> <p><b>converter</b>s are quite easy to write - should take just a few hours if you are already conversant with the conversion target. If you would like to create a <b>converter</b> plugin module, the easiest way is probably to grab a copy of Dg2Ps.pm (for example) and modify it. Once it's working, please be sure to send us a copy so we can add it to the distribution.</p>
<p>Converters are always prepended with 'Games::Go::Sgf2Dg::Dg2', so to select the ASCII converter instead of the default TeX converter, use:</p>

<pre>    -converter ASCII
</pre>
<p>Converter names are case sensitive.</p>
<p>The default output filename suffix is determined by the converter: the converter name is lower-cased to become the suffix, so the ASCII converter produces &lt;filename&gt;.ascii from &lt;filename&gt;.sgf.</p>
<p>You can also select different <b>converter</b>s by changing the name of the sgf2dg script (or better, make symbolic links, or copies if your system can't handle links). The <b>converter</b> name is extracted from the name with this regular expression:</p>

<pre>    m/sgf2(.*)/
</pre>
<p>Anything after 'sgf2' is assumed to be the name of a <b>converter</b> module. For example, let's create a link to the script:</p>

<pre>    $ cd /usr/local/bin
    $ ln -s sgf2dg sgf2Xyz
</pre>
<p>Executing:</p>

<pre>    $ sgf2Xyz foo.sgf [ options ]
</pre>
<p>attempts to use Games::Go::Sgf2Dg::Dg2Xyz as the <b>converter</b>. The <b>converter</b> name extracted from the script name is case sensitive.</p>
<p>Note that three extracted names are treated specially:</p>
<dl> 
<dt>tex</dt> 
 
<dt>diagram</dt> 
 
<dt>dg</dt> 

</dl> <p>These three names (when extracted from the script name) always attempt to use Games::Go::Sgf2Dg::Dg2TeX as the <b>converter</b>.</p> <h2>CONVERTER OPTIONS</h2>
<p>Converters may be added dynamically as plugins, so this list only includes converter plugin modules that are included with the Sgf2Dg distribution.</p>
<p>Converter options are prepended with the converter name so that option xyz for converter Games::Go::Sgf2Dg::Dg2Abc is written on the command line as:</p>

<pre>    $ sgf2dg ... -Abc-xyz ...
</pre>
<p>Converter options that take arguments must be quoted so that the shell passes the option and any arguments as a single ARGV. For example, if the xyz option for converter Dg2Abc takes 'foo' and 'bar' as additional arguments, the command line would be:</p>

<pre>    $ sgf2dg ... &quot;-Abc-xyz foo bar&quot; ...
</pre>
<p>or a more realistic example of changing the background color:</p>

<pre>    $ sgf2dg genan-shuwa -converter Tk &quot;-Tk-bg #d2f1b4bc8c8b&quot;
</pre>
<p>Since Sgf2Dg is a super-set replacement for the Sgf2TeX package, TeX holds the default position for converters. Because of this historically priviledged position, the Dg2TeX options below do not need to be prepended with 'TeX-'. All of the following options apply to the Dg2TeX converter.</p>
<p>Other plugins available at the time of release are Dg2Mp, Dg2ASCII, Dg2PDF, Dg2Ps, Dg2Tk and Dg2TkPs. Dg2ASCII and Dg2TkPs take no additional options. Dg2Tk doesn't explicitly accept options, but it attempts to pass unrecognized options to the Tk::Canvas widgets at creation time (which is why the example above works).</p>
<p>For more information about converter-specific options, please refer to the perldoc or manual pages:</p>

<pre>    $ perldoc Games::Go::Sgf2Dg::Dg2PDF
</pre>
<p>or</p>

<pre>    $ man Games::Go::Sgf2Dg::Dg2Ps
</pre> <h3>Dg2TeX options</h3>
<dl> 
<dt><b>-simple</b></dt> 
<dd>(Dg2TeX) This generates very simple TeX which may not look so good on the page, but is convenient if you intend to edit the TeX.</dd> 
<dt><b>-mag number</b></dt> 
<dd>(Dg2TeX) Changes the default \\magnification from 1000 to number.</dd> 
<dt><b>-twoColumn</b></dt> 
<dd>(Dg2TeX) This generates a two-column format using smaller fonts.</dd> 
<dt><b>-bigFonts</b></dt> 
<dd>(Dg2TeX) Use fonts magnified 1.2 times.</dd> 
<dt><b>-texComments</b></dt> 
<dd>(Dg2TeX) If this option is NOT used then the characters {, } and \ found in comments are replaced by [, ] and /, since TeX roman fonts do not have these characters. If this option is used, these substitutions are not made, so you can embed TeX source (like {\bf change fonts}) directly inside the comments.</dd> 
<dt><b>-floatControl 'control_string'</b></dt> 
<dd>(Dg2TeX) Dg2TeX can float the diagram to the left or the right of the accompanying text. <b>-floatControl</b> allows you to specify the position of each diagram. <b>control_string</b> is a sequence of letters which specify where each diagram should be positioned. The letters may be:</dd>
</dl> <dl> 
<dt>'l': left</dt> 
 
<dt>'r': right</dt> 
 
<dt>'a': alternate</dt> 
 
<dt>other: random</dt> 

</dl> <p><b>control_string</b> letters are consumed, one per diagram, until there is only one letter left. The final letter is used for all remaining diagrams.</p>
<p>The default <b>control_string</b> is 'rx' which places the first diagram on the right (text on the left) and all remaining diagrams are placed randomly.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>o <b>sgfsplit</b>(1) - splits a .sgf file into its component variations</dt> 

</dl> <h2>AUTHOR</h2>
<p>sgf2dg was written by Reid Augustin, &lt;reid@hellosix.com&gt;</p>
<p>The GOOE fonts and TeX macros were designed by Daniel Bump (bump@math.stanford.edu). Daniel hosts the GOOE and sgf2dg home page at:</p>

<p>&lt;http://match.stanford.edu/bump/go.html&gt;</p>
