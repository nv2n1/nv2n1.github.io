---

title: "chem(1)"
name: "chem"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chem/"
description: "chem – embed chemical structure diagrams in groff documents"
---

<p>chem - embed chemical structure diagrams in <i>groff</i> documents</p> <h2>Synopsis</h2>
<table> <tr> <td><code>chem</code></td> <td>[<b>--</b>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>chem</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>chem</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>chem</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>chem</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>chem</i> produces chemical structure diagrams. Today's version is best suited for organic chemistry (bonds, rings). The <i>chem</i> program is a <i>groff</i> preprocessor like <i>eqn</i>, <i>pic</i>, <i>tbl</i>, etc. It generates <i>pic</i> output such that all <i>chem</i> parts are translated into diagrams of the <i>pic</i> language.</p>
<p>If no operands are given, or if <i>file</i> is “<b>-</b>”, <i>chem</i> reads the standard input stream. <b>-h</b> and <b>--help</b> display a usage message, whereas <b>-v</b> and <b>--version</b> display version information; all exit.</p>
<p>The program <i>chem</i> originates from the Perl source file <i>chem.pl</i>. It tells <i>pic</i> to include a copy of the macro file <i>chem.pic</i>. Moreover the <i>groff</i> source file <i>pic.tmac</i> is loaded.</p>
<p>In a style reminiscent of <i>eqn</i> and <i>pic</i>, the <i>chem</i> diagrams are written in a special language.</p>
<p>A set of <i>chem</i> lines looks like this</p>
<dl> 
 
<dd> <pre>.cstart
<i>chem data</i>
.cend
    </pre> </dd>
</dl>
<p>Lines containing the keywords <b>.cstart</b> and <b>.cend</b> start and end the input for <i>chem</i>, respectively. In <i>pic</i> context, i.e., after the call of <b>.PS</b>, <i>chem</i> input can optionally be started by the line <b>begin chem</b> and ended by the line with the single word <b>end</b> instead.</p>
<p>Anything outside these initialization lines is copied through without modification; all data between the initialization lines is converted into <i>pic</i> commands to draw the diagram.</p>
<p>As an example,</p>
<dl> 
 
<dd> <pre>.cstart
CH3
bond
CH3
.cend
    </pre> </dd>
</dl>
<p>prints two <b>CH3</b> groups with a bond between them.</p>
<p>If you want to create just <i>groff</i> output, you must run <i>chem</i> followed by <i>groff</i> with the option <b>-p</b> for the activation of <i>pic</i>:</p>
<dl> 
 
<dd><i>chem</i> [<i>file </i>...] <b>| groff -p </b>...</dd>
</dl>
<p><i>chem</i> requires the <i>Math::Trig</i> Perl module, available via <a href="https://www.cpan.org/">CPAN</a>.</p> <h2>Language</h2>
<p>The <i>chem</i> input language is rather small. It provides rings of several styles and a way to glue them together as desired, bonds of several styles, moieties (e.g., <b>C</b>, <b>NH3</b>, ..., and strings.</p> <h3>Setting variables</h3>
<p>There are some variables that can be set by commands. Such commands have two possible forms, either</p> <p><i>variable value</i></p> <p>or</p> <p><i>variable </i><b>=</b><i> value</i></p> <p>This sets the given <i>variable</i> to the argument <i>value</i>. If more arguments are given only the last argument is taken, all other arguments are ignored.</p>
<p>There are only a few variables to be set by these commands:</p>
<dl> 
<dt><b>textht</b><i> arg</i></dt> 
<dd>Set the height of the text to <i>arg</i>; default is 0.16.</dd> 
<dt><b>cwid</b><i> arg</i></dt> 
<dd>Set the character width to <i>arg</i>; default is 0.12.</dd> 
<dt><b>db</b><i> arg</i></dt> 
<dd>Set the bond length to <i>arg</i>; default is 0.2.</dd> 
<dt><b>size</b><i> arg</i></dt> 
<dd>Scale the diagram to make it look plausible at point size <i>arg</i>; default is 10 point.</dd>
</dl> <h3>Bonds</h3>
<table> <tr> <td><code>bond</code></td> <td>[<i>direction</i>] [<i>length n</i>] [<b>from </b><i>Name</i>|<i>picstuff</i>]</td> </tr>
</table>
<p>The <b>bond</b> command draws a single bond in direction from nearest corner of <i>Name</i>. <b>bond</b> can also be <b>double bond</b>, <b>front bond</b>, <b>back bond</b>, etc. (We will get back to <i>Name</i> soon.)</p>
<p><i>direction</i> is the angle in degrees (0 up, positive clockwise) or a direction word like <b>up</b>, <b>down</b>, <b>sw</b> (= southwest), etc. If no direction is specified, the bond goes in the current direction (usually that of the last bond).</p>
<p>Normally the bond begins at the last object placed; this can be changed by naming a <b>from</b> place. For instance, to make a simple alkyl chain:</p> <table> <tr> <td><b>CH3</b></td> </tr> <tr> <td><b>bond</b></td> <td>(this one goes right from the CH3)</td> </tr> <tr> <td><b>C</b></td> <td>(at the right end of the bond)</td> </tr> <tr> <td><b>double bond up</b></td> <td>(from the C)</td> </tr> <tr> <td><b>O</b></td> <td>(at the end of the double bond)</td> </tr> <tr> <td><b>bond right from C</b></td> </tr> <tr> <td><b>CH3</b></td> </tr>
</table> <p>A length in inches may be specified to override the default length. Other <i>pic</i> commands can be tacked on to the end of a bond command, to created dotted or dashed bonds or to specify a <b>to</b> place.</p> <h3>Rings</h3>
<p>There are lots of rings, but only five- and six-sided rings get much support. <b>ring</b> by itself is a six-sided ring; <b>benzene</b> is the benzene ring with a circle inside. <b>aromatic</b> puts a circle into any kind of ring.</p>
<table> <tr> <td><code>ring</code></td> <td>[<b>pointing </b>(<b>up</b>|<b>right</b>|<b>left</b>|<b>down</b>)] [<b>aromatic</b>] [<b>put Mol at <i>n</i></b>] [<b>double </b><i>i</i>,<i>j </i><i>k</i>,<i>l </i>... [<i>picstuff</i>]</td> </tr>
</table>
<p>The vertices of a ring are numbered 1, 2, ... from the vertex that points in the natural compass direction. So for a hexagonal ring with the point at the top, the top vertex is 1, while if the ring has a point at the east side, that is vertex 1. This is expressed as</p>
<dl> 
 
<dd> <pre>R1: ring pointing up
R2: ring pointing right
    </pre> </dd>
</dl>
<p>The ring vertices are named <b>.V1</b>, ..., <b>.V</b><i>n,</i> with <b>.V1</b> in the pointing direction. So the corners of <b>R1</b> are <b>R1.V1</b> (the <i>top</i>), <b>R1.V2</b>, <b>R1.V3</b>, <b>R1.V4</b> (the <i>bottom</i>), etc., whereas for <b>R2</b>, <b>R2.V1</b> is the rightmost vertex and <b>R2.V4</b> the leftmost. These vertex names are used for connecting bonds or other rings. For example,</p>
<dl> 
 
<dd> <pre>R1: benzene pointing right
R2: benzene pointing right with .V6 at R1.V2
    </pre> </dd>
</dl>
<p>creates two benzene rings connected along a side.</p>
<p>Interior double bonds are specified as <b>double</b> <i>n1</i><b>,</b><i>n2 n3</i><b>,</b><i>n4</i> ...<b>;</b> each number pair adds an interior bond. So the alternate form of a benzene ring is</p>
<dl> 
 
<dd><b>ring double 1,2 3,4 5,6</b></dd>
</dl>
<p>Heterocycles (rings with something other than carbon at a vertex) are written as <b>put </b><i>X </i><b>at </b><i>V,</i> as in</p>
<dl> 
 
<dd><b>R: ring put N at 1 put O at 2</b></dd>
</dl>
<p>In this heterocycle, <b>R.N</b> and <b>R.O</b> become synonyms for <b>R.V1</b> and <b>R.V2</b>.</p>
<p>There are two five-sided rings. <b>ring5</b> is pentagonal with a side that matches the six-sided ring; it has four natural directions. A <b>flatring</b> is a five-sided ring created by chopping one corner of a six-sided ring so that it exactly matches the six-sided rings.</p>
<p>The description of a ring has to fit on a single line.</p> <h3>Moieties and strings</h3>
<p>A moiety is a string of characters beginning with a capital letter, such as N(C2H5)2. Numbers are converted to subscripts (unless they appear to be fractional values, as in N2.5H). The name of a moiety is determined from the moiety after special characters have been stripped out: e.g., N(C2H5)2) has the name NC2H52.</p>
<p>Moieties can be specified in two kinds. Normally a moiety is placed right after the last thing mentioned, separated by a semicolon surrounded by spaces, e.g.,</p>
<dl> 
 
<dd><b>B1: bond ; OH</b></dd>
</dl>
<p>Here the moiety is <b>OH</b>; it is set after a bond.</p>
<p>As the second kind a moiety can be positioned as the first word in a <i>pic</i>-like command, e.g.,</p>
<dl> 
 
<dd><b>CH3 at C + (0.5,0.5)</b></dd>
</dl>
<p>Here the moiety is <b>CH3</b>. It is placed at a position relative to <b>C</b>, a moiety used earlier in the chemical structure.</p>
<p>So moiety names can be specified as <i>chem</i> positions everywhere in the <i>chem</i> code. Beneath their printing moieties are names for places.</p>
<p>The moiety <b>BP</b> is special. It is not printed but just serves as a mark to be referred to in later <i>chem</i> commands. For example,</p>
<dl> 
 
<dd><b>bond ; BP</b></dd>
</dl>
<p>sets a mark at the end of the bond. This can be used then for specifying a place. The name <b>BP</b> is derived from <i>branch point</i> (i.e., line crossing).</p>
<p>A string within double quotes <b>&quot;</b> is interpreted as a part of a <i>chem</i> command. It represents a string that should be printed (without the quotes). Text within quotes <b>&quot;</b>...<b>&quot;</b> is treated more or less like a moiety except that no changes are made to the quoted part.</p> <h3>Names</h3>
<p>In the alkyl chain above, notice that the carbon atom <b>C</b> was used both to draw something and as the name for a place. A moiety always defines a name for a place; you can use your own names for places instead, and indeed, for rings you will have to. A name is just</p>
<dl> 
 
<dd><i>Name</i><b>:</b> ...</dd>
</dl>
<p><i>Name</i> is often the name of a moiety like <b>CH3</b>, but it need not to be. Any name that begins with a capital letter and which contains only letters and numbers is valid.</p>
 <pre>First: bond
       &quot;bond 30 from First&quot;
</pre> <h3>Miscellaneous</h3>
<p>The specific construction</p> <dl> 
<dt><b>bond</b> ... <b>; moiety</b></dt> 

</dl> <p>is equivalent to</p>
<dl> 
 
<dd> <pre>bond
moiety
    </pre> </dd>
</dl>
<p>Otherwise, each item has to be on a separate line (and only one line). Note that there must be whitespace after the semicolon which separates the commands.</p>
<p>A period character <b>.</b> or a single quote <b>'</b> in the first column of a line signals a <i>troff</i> command, which is copied through as-is.</p>
<p>A line whose first non-blank character is a hash character (<b>#</b>) is treated as a comment and thus ignored. However, hash characters within a word are kept.</p>
<p>A line whose first word is <b>pic</b> is copied through as-is after the word <b>pic</b> has been removed.</p>
<p>The command</p>
<dl> 
 
<dd><b>size</b> <i>n</i></dd>
</dl>
<p>scales the diagram to make it look plausible at point size <i>n</i> (default is 10 point).</p>
<p>Anything else is assumed to be <i>pic</i> code, which is copied through with a label.</p>
<p>Since <i>chem</i> is a <i>pic</i> preprocessor, it is possible to include <i>pic</i> statements in the middle of a diagram to draw things not provided for by <i>chem</i> itself. Such <i>pic</i> statements should be included in <i>chem</i> code by adding <b>pic</b> as the first word of this line for clarity.</p>
<p>The following <i>pic</i> commands are accepted as <i>chem</i> commands, so no <b>pic</b> command word is needed:</p>
<dl> 
 
<dd><b>define</b> Start the definition of <i>pic</i> macro within <i>chem</i>.</dd>
</dl> <dl> 
<dt><b>[</b></dt> 
<dd>Start a block composite.</dd> 
<dt><b>]</b></dt> 
<dd>End a block composite.</dd> 
<dt><b>{</b></dt> 
<dd>Start a macro definition block.</dd> 
<dt><b>}</b></dt> 
<dd>End a macro definition block.</dd>
</dl> <p>The macro names from <b>define</b> statements are stored and their call is accepted as a <i>chem</i> command as well.</p> <h3>Wish list</h3>
<p>This TODO list was collected by Brian Kernighan.</p>
<p>Error checking is minimal; errors are usually detected and reported in an oblique fashion by <i>pic</i>.</p>
<p>There is no library or file inclusion mechanism, and there is no shorthand for repetitive structures.</p>
<p>The extension mechanism is to create <i>pic</i> macros, but these are tricky to get right and don't have all the properties of built-in objects.</p>
<p>There is no in-line chemistry yet (e.g., analogous to the <b>$</b>...<b>$</b> construct of <i>eqn</i>).</p>
<p>There is no way to control entry point for bonds on groups. Normally a bond connects to the carbon atom if entering from the top or bottom and otherwise to the nearest corner.</p>
<p>Bonds from substituted atoms on heterocycles do not join at the proper place without adding a bit of <i>pic</i>.</p>
<p>There is no decent primitive for brackets.</p>
<p>Text (quoted strings) doesn't work very well.</p>
<p>A squiggle bond is needed.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/pic/chem.pic</i></dt> 
<dd>A collection of <i>pic</i> macros needed by <i>chem</i>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/pic.tmac</i></dt> 
<dd>A macro file which redefines <b>.PS</b>, <b>.PE</b>, and <b>.PF</b> to center <i>pic</i> diagrams.</dd> 
<dt><i>/usr/share/doc/groff-base/examples/chem/</i>*<i>.chem</i></dt> 
<dd>Example files for <i>chem</i>.</dd> 
<dt><i>/usr/share/doc/groff-base/examples/chem/122/</i>*<i>.chem</i></dt> 
<dd>Example files from the <i>chem</i> article by its authors, “CHEM—A Program for Typesetting Chemical Structure Diagrams: User Manual” (CSTR #122).</dd>
</dl> <h2>Authors</h2>
<p>The GNU version of <i>chem</i> was written by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>. It is based on the documentation of Brian Kernighan's original <i>awk</i> version of <i>chem</i>.</p> <h2>See also</h2>
<p>“CHEM—A Program for Typesetting Chemical Diagrams: User Manual” by Jon L. Bentley, Lynn W. Jelinski, and Brian W. Kernighan, 1992, AT&amp;T Bell Laboratories Computing Science Technical Report No. 122</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1)</p>
