---
title: "wml_p9_slice(1)"
name: "wml_p9_slice"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p9_slice/"
description: "Slice – Extract pre-defined slices from an ASCII file"
---

<p>Slice -- Extract pre-defined slices from an ASCII file</p> <h2>SYNOPSIS</h2>
<p>slice [-v] [-y outputpolicy] [-o sliceterm:outputfile[@chmodcmd][#outputpolicy] ..] [inputfile]</p><p>slice [-V] [-h]</p><h2>VERSION</h2>
<p>@SLICE_VERSION@</p> <h2>DESCRIPTION</h2> <h3>Input Principle</h3>
<p>The <i>slice</i> program reads <i>inputfile</i> (or from <i>STDIN</i> if <i>inputfile</i> is not given or equal ``&quot;-&quot;'') and divides its already prepared ASCII contents into possibly overlapping areas, called <i>slices</i>. These slices are determined by enclosing blocks defined by begin and end delimiters which have to be <i>already</i> in the file. These block delimiters use the syntax</p>

<pre>  [NAME: ... :NAME]
</pre>
<p>or alternatively (if there is no misinterpretation possible, i.e. no overlapping or stacked slices)</p>

<pre>  [NAME: ... :]
</pre>
<p>The <i>NAME</i> identifier has to match against the regular expression ``&quot;[_A-Z0-9]+&quot;'', i.e. <i>NAME</i> is a string consisting only of uppercase letters, digits or underscore characters.</p>
<p>There can be as many such slice definitions as you like and there can be more than one slice with the same name. The resulting slice is the union of all equal named slices. Actually use this to spread a big slice over disjunct peaces of <i>inputfile</i>.</p> <h3>Output Selection Scheme</h3>
<p>The final output data gets calculated by a slice term consisting of slice names and set theory operators. The following syntax is recognized (in order of <b>LR</b>(1) grammar parsing) for slice terms:</p>
<dl> 
<dt>SLICE_TERM ::= &quot;NAME&quot;</dt> 
<dd>The slice NAME itself. This name has to match against the regex ``&quot;[_A-Z0-9*{}]+&quot;''. Here two cases are possible: &quot;NAME&quot; is either a plain slice name consisting only of uppercase letters, digits or an underscore character. Or it is a wildcarded slice name indicated by an asterisk character. <p>The first variant just expands to the union of all slices named exactly &quot;NAME&quot;. The second variant expands to the union of all slices which match against the wildcard pattern &quot;NAME&quot;. Here the asterisk has the semantical meaning of none or any number of characters. There is one special case, when the asterisk is immediately followed by characters enclosed within braces, it means none or any number of characters, but not this sequence of characters.</p> </dd> 
<dt>SLICE_TERM ::= &quot;!NAME&quot; | &quot;~NAME&quot;</dt> 
<dd>The <b>complement</b> of slice NAME (i.e. ALL\NAME). <p>In formula: {x in ALL: x <b>not</b> in NAME}</p> </dd> 
<dt>SLICE_TERM ::= &quot;NAME1xNAME2&quot;, &quot;NAME1^NAME2&quot;</dt> 
<dd>The <b>exclusive-or</b> relation between slice NAME1 and slice NAME2. In set theory also called <b>symmetric difference</b>: (NAME1uNAME2)\(NAME1nNAME2) or alternatively (NAME1n!NAME2)u(!NAME1nNAME2). <p>In formula: {x in ALL: (x in NAME1 or x in NAME2) and not (x in NAME1 and x in NAME2)}.</p> </dd> 
<dt>SLICE_TERM ::= &quot;NAME1\NAME2&quot;, &quot;NAME1-NAME2&quot;</dt> 
<dd>The <b>difference</b> of slice NAME1 and slice NAME2, i.e. NAME1 minus NAME2. <p>In formula: {x in ALL: x in NAME1 <b>and</b> x <b>not</b> in NAME2}</p> </dd> 
<dt>SLICE_TERM ::= &quot;NAME1nNAME2&quot; | &quot;NAME1%NAME2&quot;</dt> 
<dd>The <b>intersection</b> of slice NAME1 and slice NAME2. <p>In formula: {x in ALL: x in NAME1 <b>and</b> x in NAME2}</p> </dd> 
<dt>SLICE_TERM ::= &quot;NAME1uNAME2&quot;, &quot;NAME1+NAME2&quot;</dt> 
<dd>The <b>union</b> of slice NAME1 and slice NAME2. <p>In formula: {x in ALL: x in NAME1 <b>or</b> x in NAME2}</p> </dd> 
<dt>SLICE_TERM ::= &quot;(&quot; SLICE_TERM &quot;)&quot;</dt> 
<dd>A grouped slice term. Use this to force a different order of evaluation. By default, all operators are left-associative, except complement which is right-associative. Operators are listed below from lowest to highest precedence:  <pre>    -  u  x  n  !
    </pre> </dd>
</dl> <h3>Advanced Selection: Slice Levels</h3>
<p>Because slices can be overlapping and stacked, a definition level is assigned to each slice while the input is parsed. These levels range from 1 to the maximum encountered (the level 0 is the whole file, i.e. &quot;ALL&quot;). When a slice begins, it is assigned the lowest free level, beginning with level 1. As long as one level is in use, it cannot be assigned again until the end delimiter of the corresponding slice is seen.</p>
<p>An example:</p>

<pre>     [A:[B::B]:A][C:[D:[E::C]:D][F::E]:F]
  3                     E-----------E
  2      B--B        D--------D
  1   A--------A  C--------C     F-----F
  0
</pre>
<p>Here slice A is assigned level 1. Then B is assigned level 2 because level 1 is still in use by A. Then the end of B is reached, level 2 is freed. Then the end of A is reached and level 1 is also free now, so C is assigned level 1 again. Now only level 1 is in use, so D is assigned level 2. Then E is assigned level 3. Then the end of C is seen and level 1 freed. Then the end of D is seen and level 2 is freed. Now F begins and because only level 3 is in use, it gets level 1 assigned. Then the end of E frees level 3 and the end of F frees level 1. Finally no levels are still in use. This indicates that the slicing is correct.</p>
<p>If there are any used levels left at the end of this process this indicates an input error and <i>slice</i> responds with an error message displaying the still open slices.</p>
<p>This complicated level mechanism is needed for granular set operations where particular slices should be included or excluded only. So, to make life easier, a few pseudo-slices are automatically defined:</p>
<dl> 
<dt>&quot;DEFn&quot;</dt> 
<dd>The union of all user-defined slices at exactly level n (0 &lt;= n &lt;= oo).</dd> 
<dt>&quot;UNDEFn&quot;</dt> 
<dd>The union of all <b>non</b>-user-defined slices at exactly level n (0 &lt;= n &lt;= oo). This actually is just &quot;!DEFn&quot;.</dd> 
<dt>&quot;DEF&quot;</dt> 
<dd>The union of all user-defined slices at <b>all</b> levels, beginning at level <b>1</b>. This actually is the union of all &quot;DEFn&quot; slices.</dd> 
<dt>&quot;UNDEF&quot;</dt> 
<dd>The union of all <b>non</b>-user-defined slices at <b>all</b> levels, beginning with <b>1</b>. This actually is just &quot;!DEF&quot;.</dd> 
<dt>&quot;ALL&quot;</dt> 
<dd>The whole file. This actually is just &quot;UNDEF0&quot;, because at level 0 there are no user defined slices, so all is undefined.</dd> 
<dt><i>NAME</i>&quot;@&quot;</dt> 
<dd>This is the slice <i>NAME</i> minus the union of all &quot;DEFn&quot; slices with min(NAME) &lt;= n &lt;= oo. Here min(NAME) is the lowest level plus one where <i>NAME</i> ever occurred. You can read this as ``NAME without all other slices at higher levels which overwrite it''. This sounds a little bit crazy, but actually is the most important construct. Try to understand it or your slice terms become very complicated.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>[<b>-y</b> <i>outputpolicy</i>]</dt> 
<dd>This flag changes output policy depending on events: &quot;u&quot; when an undefined set is encountered, &quot;w&quot; for an unmatched wildcard set, &quot;z&quot; when output is empty and &quot;s&quot; if it only consists of whitespace characters. Each letter is followed by a digit telling which action is bound to such events: 0 to ignore such events, 1 to display a warning message and continue, 2 to skip concerned file and continue, and 3 to abort with an error message. <p>This flag consists of one or more events specifications, and default is &quot;u0w0s0z0&quot;.</p> </dd> 
<dt>[<b>-o</b> <i>sliceterm</i>:<i>outputfile</i>[@<i>chmodcmd</i>][#<i>outputpolicy</i>] ..]</dt> 
<dd>This redirects the output to a file. Usually the whole file will be send to &quot;STDOUT&quot; (same as &quot;ALL:-&quot;). You can use this option <i>more than once</i> to output to more than one file while the corresponding <i>sliceterm</i> determines which output data will be included into each output file. <p>The optional <i>chmodcmd</i> string is intended for specifying options for the <i>chmod</i> command, which is applied to <i>outputfile</i> after writing. For instance use ``&quot;a+r&quot;'' to make sure the file is readable by a webserver of ``&quot;u+x&quot;'' to create a file with the execution bit set (usually used for SSI files on a webserver with the &quot;XBitHack&quot; option available).</p> <p>The optional <i>outputpolicy</i> string allows changing output policy for only this output file without changing its global meaning. See above for more information about output policy.</p> <p>Be careful here: When you use parenthesis or asterisks inside <i>sliceterm</i> you have to make sure it is really passed to <i>slice</i> this way, i.e. usually you have to escape these characters from interpolation by the used shell. Do this either by adding backslashes in front of these characters or just surround the complete option argument with single quotes ('').</p> </dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console for debugging purpose.</dd> 
<dt><b>-V</b></dt> 
<dd>Displays the version identification string.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays the usage page.</dd>
</dl> <h2>SPECIAL FEATURE</h2>
<p>Sometimes it can be very useful to be able to provide command line options directly within the input file, for instance to setup one or more <b>-o</b> options. For this <i>slice</i> recognizes lines of the form</p>

<pre>   %!slice OPTIONS
</pre>
<p>in the input file and automatically adds OPTIONS to the argument line options. These lines have to start in column 0.</p>
<p>Example:</p>

<pre>   %!slice -oTOC:contents.txt
</pre> <h2>EXAMPLE</h2>
<p>Assume the following simple multi-language article file <i>article.src</i>, written in HTML:</p>

<pre>  &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;[EN:Titlepage:][DE:Titelseite:]&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;center&gt;
  &lt;h1&gt;[EN:The Title itself:][DE:Der Titel selbst:]&lt;/h1&gt;
  &lt;/center&gt;
  &lt;blockquote&gt;
  [EN:...English Abstract...:]
  [DE:...Deutsche Zusammenfassung...:]
  &lt;/blockquote&gt;
  [EN:...English Text...:]
  [DE:...Deutscher Text...:]
  &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The command</p>

<pre>  slice -o ENuUNDEF:article.html.en -o DEuUNDEF:article.html.de
</pre>
<p>then creates the following to files:</p>
<dl> 
<dt><i>article.html.en</i>:</dt> 
<dd> <pre>  &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Titlepage&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;center&gt;
  &lt;h1&gt;The Title itself&lt;/h1&gt;
  &lt;/center&gt;
  &lt;blockquote&gt;
  ...English Abstract...
  &lt;/blockquote&gt;
  ...English Text...
  &lt;/body&gt;
  &lt;/html&gt;
    </pre> </dd> 
<dt><i>article.html.de</i>:</dt> 
<dd> <pre>  &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Titelseite&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;center&gt;
  &lt;h1&gt;Der Titel selbst&lt;/h1&gt;
  &lt;/center&gt;
  &lt;blockquote&gt;
  ...Deutsche Zusammenfassung...
  &lt;/blockquote&gt;
  ...Deutscher Text...
  &lt;/body&gt;
  &lt;/html&gt;
    </pre> </dd>
</dl> <h2>RESTRICTION</h2>
<p>The current implementation only handles anonymous end delimiters ``&quot;:]&quot;'' correct in clear cases where no mis-interpretation is possible, i.e. when no overlapping occurs. For instance in</p>

<pre>   ...[A:...[B:...:A]...:]...
</pre>
<p>the end delimiter is not correctly assign to the `B' slice. So, be careful when using anonymous end delimiters in overlapping situations. Pure stacking like</p>

<pre>   ...[A:...[B:...:]...:]...
</pre>
<p>is allowed and handled correctly, but only when you interpret this as</p>

<pre>   ...[A:...[B:...:B]...:A]...
</pre> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 1997-2002 Ralf S. Engelschall.
  Copyright (c) 1999-2002 Denis Barbier.
</pre> <h2>SEE ALSO</h2>
<p>Slice Home: http://www.engelschall.com/sw/slice/</p> <h2>AUTHORS</h2>
<pre>  Ralf S. Engelschall
  rse@engelschall.com
  www.engelschall.com
  Denis Barbier
  barbier@engelschall.com
</pre>
