---

title: "gperl(1)"
name: "gperl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gperl/"
description: "gperl – execute Perl commands in groff documents"
---

<p>gperl - execute Perl commands in <i>groff</i> documents</p> <h2>Synopsis</h2>
<table> <tr> <td><code>gperl</code></td> <td>[<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>gperl</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>gperl</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>gperl</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>gperl</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p>This is a preprocessor for <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1). It allows the use of <i>perl</i>(7) code in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) files. The result of a <i>Perl part</i> can be stored in groff <i>strings</i> or <i>numerical registers</i> based on the arguments at a final line of a <i>Perl part</i>.</p>
<p>If no operands are given, or if <i>file</i> is “<b>-</b>”, <i>gperl</i> reads the standard input stream. A double-dash argument (“<b>--</b>”) causes all subsequent arguments to be interpreted as <i>file</i> operands, even if their names start with a dash. <b>-h</b> and <b>--help</b> display a usage message, whereas <b>-v</b> and <b>--version</b> display version information; all exit afterward.</p> <h2>Perl regions</h2>
<p><i>Perl</i> parts in <i>groff files</i> are enclosed by two <b>.Perl</b> requests with different arguments, a <i>starting</i> and an <i>ending</i> command.</p> <h3>Starting Perl mode</h3>
<p>The starting <i>Perl request</i> can either be without arguments, or by a request that has the term <b>start</b> as its only argument.</p> <ul> <li><b>.Perl</b></li> <li><b>.Perl start</b></li>
</ul> <h3>Ending Perl mode without storage</h3>
<p>A <b>.Perl</b> command line with an argument different from <b>start</b> finishes a running <i>Perl part</i>. Of course, it would be reasonable to add the argument <b>stop</b>; that's possible, but not necessary.</p> <ul> <li><b>.Perl stop</b></li> <li><b>.Perl</b><i> other_than_start</i></li>
</ul><p>The argument <i>other_than_start</i> can additionally be used as a <i>groff</i> string variable name for storage — see next section.</p><h3>Ending Perl mode with storage</h3>
<p>A useful feature of <i>gperl</i> is to store one or more results from the <i>Perl mode</i>.</p>
<p>The output of a <i>Perl part</i> can be got with backticks <b>`...`</b>.</p>
<p>This program collects all printing to STDOUT (normal standard output) by the Perl <b>print</b> program. This pseudo-printing output can have several lines, due to printed line breaks with <b>\n</b>. By that, the output of a Perl run should be stored into a Perl array, with a single line for each array member.</p>
<p>This Perl array output can be stored by <i>gperl</i> in either</p>
<dl> 
<dt><i>groff strings</i></dt> 
<dd>by creating a groff command <b>.ds</b></dd> 
<dt><i>groff register</i></dt> 
<dd>by creating a groff command <b>.rn</b></dd>
</dl>
<p>The storage modes can be determined by arguments of a final stopping <b>.Perl</b> command. Each argument <b>.ds</b> changes the mode into <i>groff string</i> and <b>.nr</b> changes the mode into <i>groff register</i> for all following output parts. <br/>
</p>
<p>By default, all output is saved as strings, so <b>.ds</b> is not really needed before the first <b>.nr</b> command. That suits to <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7), because every output can be saved as <i>groff</i> string, but the registers can be very restrictive.</p>
<p>In <i>string mode</i>, <i>gperl</i> generates a <i>groff string</i> storage line</p> <pre><b>.ds</b><i> var_name content</i>
</pre><p>In <i>register mode</i> the following groff command is generated</p><pre><b>.nr</b><i> var_name content</i>
</pre> <p>We present argument collections in the following. You can add as first argument for all <b>stop</b>. We omit this additional element.</p>
<dl> 
<dt><b>.Perl .ds </b><i>var_name</i></dt> 
<dd>This will store 1 output line into the groff string named <i>var_name</i> by the automatically created command</dd>
</dl> <pre><b>.ds</b><i> var_name output</i>
</pre> <dl> 
<dt><b>.Perl</b><i> var_name</i></dt> 
<dd>If <i>var_name</i> is different from <b>start</b> this is equivalent to the former command, because the string mode is string with <b>.ds</b> command. default.</dd> 
<dt><b>.Perl</b><i> var_name1 var_name2</i></dt> 
<dd>This will store 2 output lines into groff string names <i>var_name1</i> and <i>var_name2</i>, because the default mode <b>.ds</b> is active, such that no <b>.ds</b> argument is needed. Of course, this is equivalent to</dd>
</dl> <pre><b>.Perl .ds </b><i>var_name1 var_name2</i>
</pre>
<p>and</p>
<pre><b>.Perl .ds </b><i>var_name1 </i><b>.ds</b><i> var_name2</i>
</pre> <dl> 
<dt><b>.Perl .nr</b><i> var_name1 varname2</i></dt> 
<dd>stores both variables as register variables. <i>gperl</i> generates</dd>
</dl> <pre><b>.nr</b><i> var_name1 output_line1</i>
<b>.nr</b><i> var_name2 output_line2</i>
</pre> <dl> 
<dt><b>.Perl .nr </b><i>var_name1</i><b> .ds </b><i>var_name2</i></dt> 
<dd>stores the 1st argument as <i>register</i> and the second as <i>string</i> by</dd>
</dl> <pre><b>.nr</b><i> var_name1 output_line1</i>
<b>.ds</b><i> var_name2 output_line2</i>
</pre> <h2>Example</h2>
<p>A possible <i>Perl part</i> in a <i>roff file</i> could look like that:</p> <pre>before
.Perl start
my $result = 'some data';
print $result;
.Perl stop .ds string_var
after
</pre> <p>This stores the result <b>”some data”</b> into the <i>roff string</i> called <b>string_var</b>, such that the following line is printed:</p> <pre>.ds string_var some data
</pre><p>by <i>gperl</i> as food for the coming <i>groff</i> run.</p><p>A <i>Perl part</i> with several outputs is:</p> <pre>.Perl start
print ”first\n”;
print ”second line\n”;
print ”3\n”;
.Perl var1 var2 .nr var3
</pre><p>This stores 3 printed lines into 3 <i>groff</i> strings. <b>var1</b>,<b>var2</b>,<b>var3</b>. So the following <i>groff</i> command lines are created:</p><pre>.ds var1 first
.ds var2 second line
.nr var3 3
</pre> <h2>Authors</h2>
<p><i>gperl</i> was written by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>.</p> <h2>See also</h2>
<p>Man pages related to <i>groff</i> are <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7), and <i><a href="/docs/linux/man/1-grog/">grog</a></i>(1).</p>
<p>Documents related to <i>Perl</i> are <i><a href="/docs/linux/man/1-perl/">perl</a></i>(1), <i>perl</i>(7).</p>
