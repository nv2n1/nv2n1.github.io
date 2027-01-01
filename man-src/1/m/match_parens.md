---
title: "match_parens(1)"
name: "match_parens"
section: "1"
letter: "m"
url: "/docs/linux/man/1-match_parens/"
description: "match_parens – find mismatches of various brackets and quotes"
---

<p>match_parens – find mismatches of various brackets and quotes</p>
 <h2>Synopsis</h2>
<table> <tr> <td><b>match_parens [filename]</b></td> </tr>
</table><h3>Options</h3><table> <tr> <td><b>-h</b></td> <td>print this help and exit</td> </tr> <tr> <td><b>-H,--help</b></td> <td>print full documentation and exit</td> </tr> <tr> <td><b>-V,--version</b></td> <td>print version and exit</td> </tr> <tr> <td><b>-l,--latex</b></td> <td>convert ``...'' to “...” before testing</td> </tr> <tr> <td><b>-n,--number=N</b></td> <td>set number of mismatching characters shown to N (default: 10)</td> </tr> <tr> <td><b>-p,--pairs=S</b></td> <td>set matching pairs to S (default: {}[]()“”«»‘’&quot;&quot;'')</td> </tr> <tr> <td><b> --test</b></td> <td>do an internal test and exit</td> </tr> <tr> </tr>
</table><h2>Description</h2>
<p>Mismatches of parentheses, braces, (angle) brackets, especially in TeX sources which may be rich in those, may be difficult to trace. This little script helps you by writing your text to standard output, after adding a left margin to your text, which will normally be almost empty, but will clearly show up to 10 mismatches. (Just try me on myself to see that the parenthesis starting this sentence will not appear to be matched at the end of the file. If you look at me in the vim editor, then select this paragraph and try the command: :!%.</p>
<p>By default, the following pairs are tested:</p>
<table> <tr> <td><b>()</b></td> <td>round brackets or parentheses</td> </tr> <tr> <td><b>{}</b></td> <td>curly brackets or braces</td> </tr> <tr> <td><b>[]</b></td> <td>square brackets</td> </tr> <tr> <td><b>&lt;&gt;</b></td> <td>angle brackets (within html text only)</td> </tr> <tr> <td><b>&quot;&quot;</b></td> <td>ASCII double quotes</td> </tr> <tr> <td><b>“”</b></td> <td>Unicode double quotation marks</td> </tr> <tr> <td><b>''</b></td> <td>ASCII single quotes</td> </tr> <tr> <td><b>‘’</b></td> <td>Unicode single quotation marks</td> </tr> <tr> </tr>
</table>
<p>The exit value of the script is 0 when there are no mismatches, 1 otherwise.</p>
<p>Angle brackets are only looked for inside HTML text, where HTML is supposed to start with &lt;html&gt; or =begin␣rdoc and to end with &lt;/html&gt; or =end.</p>
 <h2>Options</h2>
<table> <tr> <td><b>-h,--help</b></td> <td>print short help information and exit.</td> </tr> <tr> <td><b>-H,--Help</b></td> <td>print full documentation via less and exit.</td> </tr> <tr> <td><b>-V,--version</b></td> <td>print this script's version and exit.</td> </tr> <tr> <td><b>-l,--latex</b></td> <td>convert ``...'' to “...” before testing.</td> </tr> <tr> <td><b>-n,--number=N</b></td> <td>Set number of mismatching characters shown to N. By default, only the first 10 are shown.</td> </tr> <tr> <td><b>-p,--pairs=S</b></td> <td>Set matching pairs to S (default: {}[]()“”''«»&quot;&quot;‘’). For example, if you want to look for mismatching ASCII single quotes <i>only</i>, use --pairs=&quot;''&quot;. Or, if you want to match braces and guillemets only, use -p␣«». Note that if html is detected in your text, &lt;&gt; is automatically added to the pairs list. So by default, &lt;...&gt; is tested only in html, but you can test that in other text by specifying the &lt;&gt; pair in the --pairs option.</td> </tr> <tr> <td><b> --test</b></td> <td>do an internal test and exit. Note that if, with the --pairs option, you specify an other pairs list than the default, the test will probably fail, but you can still see the effects of your pairs list on the test data.</td> </tr> <tr> </tr>
</table>
 <h2>Examples</h2>
<p>Suppose we have two files, good and bad, containing these texts:</p>

<table> <tr> <td><b>good:</b></td> <td>This is a (simple) test without mismatches</td> </tr> <tr> </tr>
</table>

<table> <tr> <td><b>bad:</b></td> <td>This is a (simple test containing mismatches</td> </tr> <tr> </tr>
</table>
<p>then here are some usage examples. First a simple test on these files: <b> $ matchparens good</b> <br/> <b> 1 || This is a (simple) test</b> <br/> <b> 2 || without mismatches</b> <br/> <b> $ echo $?</b> <br/> <b> 0</b> <br/> <b> $ matchparens bad</b> <br/> <b> 1 | (| This is a (simple test</b> <br/> <b> 2 | (| containing mismatches</b> <br/> <b> $ echo $?</b> <br/> <b> 1</b></p>
<p><b></b></p>
<p>Just report if there are mismatches: <b> $ matchparens good &gt;/dev/null &amp;&amp; echo fine || echo problems</b> <br/> <b> fine</b> <br/> <b> $ matchparens bad &gt;/dev/null &amp;&amp; echo fine || echo problems</b> <br/> <b> problems</b></p>
<p><b></b></p>
<p>Report all tex files with mismatches in the current directory: <b> $ for i in *.tex; do matchparens $i &gt;/dev/null || echo $i; done</b></p>
<p><b></b></p>
<p>Matches must be in correct order: <b> $ echo -e &quot;This is a ([simple)] test0 | match_parens</b> <br/> <b> 1 ([)]This is a ([simple)] test</b> <br/> <b> 2 ([)]</b></p>
<p><b></b></p>
 <h2>Author</h2>
<p>Wybo Dekker (wybodekker@me.com)</p>
 <h2>Copyright</h2>
<p>Released under the GNU General Public License (www.gnu.org/copyleft/gpl.html)</p>
