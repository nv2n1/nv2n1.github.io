---

title: "drawtiming(1)"
name: "drawtiming"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drawtiming/"
description: "drawtiming – generate timing diagram from signal description"
---

<p><code>drawtiming</code> – generate timing diagram from signal description</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>drawtiming</code></td> <td>[<code>--verbose</code>] [<code>--scale</code> <var>factor</var>] [<code>--pagesize</code> <var>WxH</var>] [<code>--aspect</code>] [<code>--cell-height</code> <var>H</var>] [<code>--cell-width</code> <var>W</var>] [<code>--font-size</code> <var>pts</var>] [<code>--line-width</code> <var>W</var>] <code>--output</code> <var>target</var> <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This application provides a command line tool for documenting hardware and software designs through ideal timing diagrams. It reads signal descriptions from a text file with an intuitive syntax, and outputs an ideal timing diagram to an image file. Notation typical of timing diagrams found in the Electrical Engineering discipline is used, including arrows indicating causal relationships between signal transitions.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Show usage reminder.</dd> 
<dt><code>--verbose</code></dt> 
<dd>Increase diagnostic output.</dd> 
<dt><code>--scale</code> <var>factor</var></dt> 
<dd>Scale the diagram by the given <var>factor</var>. The default scaling factor is 1.0.</dd> 
<dt><code>--pagesize</code> <var>WidthxHeight</var></dt> 
<dd>Scale the diagram to fit given image size.</dd> 
<dt><code>--aspect</code></dt> 
<dd>Maintain fixed aspect ratio if --pagesize given.</dd> 
<dt><code>--cell-height</code> <var>H</var></dt> 
<dd>Height of the each signal in pixels. Default is 32.</dd> 
<dt><code>--cell-width</code> <var>W</var></dt> 
<dd>Width for the time unit in pixels. Defaults is 64.</dd> 
<dt><code>--font-size</code> <var>pts</var></dt> 
<dd>Font size in pts. Default is 18.</dd> 
<dt><code>--line-width</code> <var>W</var></dt> 
<dd>Line width for drawings in pixels. Default is 1.</dd> 
<dt><code>--output</code> <var>target</var></dt> 
<dd>The name and format of the output image is determined by <var>target</var>.</dd> 
<dt><var>file ...</var></dt> 
<dd>The input files describe the signals to be diagrammed. See the FILES and EXAMPLES sections for a description of their format.</dd>
</dl> <h2>FILES</h2>
<p>The following is a technical description of the input file syntax and semantics. If you are reading this for the first time, you may want to skip ahead to the EXAMPLES section.</p>
<p>The input file consists of a series of statements describing the signal transitions during each clock period of the timing diagram. Whitespace and comments following a ‘<code>#</code>’ are ignored.</p>
<dl> 
<dt>SIGNAL=VALUE</dt> 
<dd>This statement changes the value of a signal at the beginning of the current clock, and adds it to the list of signal dependencies. The signal name may consist of one or more words consisting of alphanumerics and underscores joined by periods, ‘<code>signal.name</code>’, for example. The signal value format is described further on.</dd> 
<dt>SIGNAL</dt> 
<dd>This statement adds a signal to the list of dependencies without changing its value.</dd>
</dl>
<p>Statements are separated by the following symbols:</p>
<dl> 
<dt>,</dt> 
<dd>The comma separator is used to separate statements without affecting the dependency list or clock (ie: the next statement will add to the dependency list).</dd> 
<dt>;</dt> 
<dd>The semicolon separator resets the list of dependencies without incrementing the clock</dd> 
<dt>.</dt> 
<dd>The period separator resets the list of dependencies and increments the clock.</dd> 
<dt>=&gt;</dt> 
<dd>The &quot;causes&quot; separator renders dependency arrows based on the current list of dependencies and then resets the dependency list.</dd> 
<dt>-tD&gt;</dt> 
<dd>The &quot;delay&quot; separator renders a delay arrow from the last dependency with the annotation <i>tD</i>.</dd>
</dl>
<p>Signal values are rendered according to the following rules:</p>
<dl> 
<dt>0, 1, true, false</dt> 
<dd>A binary high/low signal.</dd> 
<dt>tick</dt> 
<dd>A clock pulse which repeats.</dd> 
<dt>pulse</dt> 
<dd>A one-shot clock pulse.</dd> 
<dt>X</dt> 
<dd>A don't care value.</dd> 
<dt>Z</dt> 
<dd>A tristate value.</dd> 
<dt>&quot;ABC&quot;</dt> 
<dd>Any other alphanumeric token, or text enclosed in quotes is rendered as a state. For example, ‘<code>&quot;1&quot;</code>’, is rendered as a state, whereas, ‘<code>1</code>’, is rendered as a high signal.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Let's look at an example input file, and parse its meaning.</p> <pre>POWER=0, FIRE=0, ARMED=0, LED=OFF, COUNT=N.
POWER=1 =&gt; LED=GREEN.
FIRE=1.
FIRE =&gt; ARMED=1.
FIRE=0.
FIRE=1.
FIRE, ARMED =&gt; LED=RED;
FIRE =&gt; COUNT=&quot;N+1&quot;.</pre> <p>This input file describes the changes in five signals over a period of seven clock cycles. The end of each clock cycle is indicated with a period. For example, the following line indicates a single signal, named ‘<code>FIRE</code>’ became true during a clock cycle:</p>

<p><code>FIRE=1.</code></p>
<p>The first clock period of the input file provides the initial value for all signals to be diagrammed. The signals will appear on the timing diagram in the order they first appear in the input file. Signals are assumed to have the &quot;don't care&quot; value if their initial value is not given.</p>
<p>Independent signal transitions which occur simultaneously are normally separated by commas. Since signals aren't normally expected to change simultaneously, the initial state is a good example of this:</p>

<p><code>POWER=0, FIRE=0, ARMED=0, LED=OFF, COUNT=N.</code></p>
<p>Dependencies can also be indicated for a signal transition. Dependencies are rendered as arrows on the timing diagram from the last change in each dependency to the dependent signal transition. Here, the previous change in the state of ‘<code>FIRE</code>’ causes a change in the ‘<code>ARMED</code>’ signal.</p>

<p><code>FIRE =&gt; ARMED=1.</code></p>
<p>To indicate that a change in one signal causes an immediate change in another signal, list both signal changes in the same clock period:</p>

<p><code>POWER=1 =&gt; LED=GREEN.</code></p>
<p>For signal state changes with multiple dependencies, separate the dependencies with commas:</p>

<p><code>FIRE, ARMED =&gt; LED=RED.</code></p>
<p>Sometimes, a single dependency causes multiple independent signals to change. Use a semicolon to start a new list of dependencies. Modifying the previous line to indicate that ‘<code>FIRE</code>’ also causes ‘<code>COUNT</code>’ to increment yields:</p>

<p><code>FIRE, ARMED =&gt; LED=RED;</code></p>
<p><code>FIRE =&gt; COUNT=&quot;N+1&quot;.</code></p>
<p>You can find this example and others along with their generated timing diagrams on the homepage for <code>drawtiming</code> at ‘<code>http://drawtiming.sourceforge.net</code>’.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 on success, and 2 if the command fails.</p> <h2>COMPATIBILITY</h2>
<p>The <code>drawtiming</code> command has been tested on FreeBSD, Linux, and Cygwin.</p> <h2>AUTHORS</h2>
<p>This software package was written by Edward Counce ⟨ecounce@users.sourceforge.net⟩ Additional modifications by <br/> Salvador E. Tropea ⟨set@users.sourceforge.net⟩ <br/> Daniel Beer</p> <h2>BUGS</h2>
<p>None reported.</p>
