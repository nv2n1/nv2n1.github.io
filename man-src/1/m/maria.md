---
title: "maria(1)"
name: "maria"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maria/"
description: "maria – Modular Reachability Analyzer for high-level Petri nets"
---

<p>maria – Modular Reachability Analyzer for high-level Petri nets</p> <h2>SYNOPSIS</h2>
<pre><code>maria [options] ﬁles...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>maria</b> command. More complete documentation is available in the GNU Info format; see below.</p>
<p><b>maria</b> is a program that analyzes models of concurrent systems, described in its input language that is based on Algebraic System Nets. The formalism was presented by Ekkart Kindler and Hagen Völzer at ICATPN'98, <i>Flexibility in Algebraic Nets</i>. <br/> Algebraic System Nets is a framework that does not deﬁne any data types or algebraic operations. The data type system and the operations in Maria are designed with high-level programming and speciﬁcation languages in mind. Despite that, each Maria model has a ﬁnite unfolding. <br/> To ensure interoperability with low-level Petri net tools, Maria translates identiﬁers in unfolded nets to strings of alpha-numerical characters and underscores. The ﬁlter <b>foldname.pl</b> can be used or adapted to improve the readability of the identiﬁers.</p> <h2>OPTIONS</h2>
<p>Maria follows the usual GNU command line syntax, with long options starting with two dashes (`<b>-</b>'). A summary of options is included below. For a complete description, see the Info ﬁles.</p>
<dl> 
<dt><b>-a <i>limit</i>, --array-limit=<i>limit</i></b></dt> 
<dd>Limit the size of array index types to <i>limit</i> possible values. A limit of 0 disables the checks.</dd> 
<dt><b>-b <i>model</i>, --breadth-first-search=<i>model</i></b></dt> 
<dd>Generate the reachability graph of <i>model</i> using breadth-ﬁrst search.</dd> 
<dt><b>-C <i>directory</i>, --compile=<i>directory</i></b></dt> 
<dd>Generate C code in <i>directory</i> for evaluating expressions and for the low-level routines of the transition instance analysis algorithm. When this option is used, evaluation errors are reported in a slightly diﬀerent way. The interpreter displays the valuation and expression that caused the ﬁrst error in a state; the compiled code displays the number of errors. For performance reasons, the generated code does not check for overﬂow errors when adding items to multi-sets.</dd> 
<dt><b>-c, --no-compile</b></dt> 
<dd>The opposite of <b>-C</b>. Evaluate all expressions in the built-in interpreter. This is the default behavior.</dd> 
<dt><b>-D <i>symbol</i>, --define=<i>symbol</i></b></dt> 
<dd>Deﬁne the preprocessor symbol <i>symbol</i>.</dd> 
<dt><b>-d <i>model</i>, --depth-first-search=<i>model</i></b></dt> 
<dd>Generate the reachability graph of <i>model</i> using depth-ﬁrst search.</dd> 
<dt><b>-E <i>interval</i>, --edges=<i>interval</i></b></dt> 
<dd>When generating the reachability graph, report the size of the graph after every <i>interval</i> generated edges.</dd> 
<dt><b>-e <i>string</i>, --execute=<i>string</i></b></dt> 
<dd>Execute <i>string</i>.</dd> 
<dt><b>-g <i>graphﬁle</i>, --graph=<i>graphﬁle</i></b></dt> 
<dd>Load a previously generated reachability graph from <i>graphﬁle</i><b>.rgh</b>.</dd> 
<dt><b>-H <i>h</i>[,<i>f</i>[,<i>t</i>]], --hashes=<i>h</i>[,<i>f</i>[,<i>t</i>]]</b></dt> 
<dd>Conﬁgure the parameters for probabilistic veriﬁcation (<b>-P</b>). Allocate <i>t</i> universal hash functions of <i>f</i> elements and corresponding hash tables of <i>h</i> bits each. Both <i>h</i> and <i>f</i> will be rounded up to next suitable values.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print a summary of the command-line options to Maria and exit.</dd> 
<dt><b>-I <i>directory</i>, --include=<i>directory</i></b></dt> 
<dd>Append <i>directory</i> to the list of directories searched for include ﬁles.</dd> 
<dt><b>-i <i>columns</i>, --width=<i>columns</i></b></dt> 
<dd>Set the right margin of the output to <i>columns</i>. The default is 80.</dd> 
<dt><b>-j <i>processes</i>, --jobs=<i>processes</i></b></dt> 
<dd>When checking safety properties (options <b>-L</b>, <b>-M</b> and <b>-P</b>), use this many worker processes to speed up the analysis on a multiprocessor computer. See also <b>-k</b> and <b>-Z</b>.</dd> 
<dt><b>-k <i>port</i>[/<i>host</i>], --connect=<i>port</i>[/<i>host</i>]</b></dt> 
<dd>Distribute safety model checking (options <b>-L</b>, <b>-M</b> and <b>-P</b>) in a TCP/IP network. For the server, only <i>port</i> is speciﬁed as a 16-bit unsigned integer, usually between 1024 and 65535. For the worker processes, <i>port</i><b>/</b><i>host</i> speciﬁes the port and the address of the server. See also <b>-j</b>.</dd> 
<dt><b>-L <i>model</i>, --lossless=<i>model</i></b></dt> 
<dd>Load <i>model</i> and prepare for analyzing it by constructing a set of reachable states in disk ﬁles. See also <b>-M</b>, <b>-P</b>, <b>-j</b> and <b>-k</b>.</dd> 
<dt><b>-m <i>model</i>, --model=<i>model</i></b></dt> 
<dd>Load <i>model</i> and clear its reachability graph.</dd> 
<dt><b>-M <i>model</i>, --md5-compacted=<i>model</i></b></dt> 
<dd>Load <i>model</i> and prepare for analyzing it by constructing an over-approximation of set of reachable states in the main memory. See also <b>-P</b>, <b>-L</b>, <b>-j</b> and <b>-k</b>.</dd> 
<dt><b>-N <i>c</i><i>regexp</i>, --name=<i>c</i><i>regexp</i></b></dt> 
<dd>Specify the names allowed in context <i>c</i> as the extended regular expression <i>regexp</i>. The context is identiﬁed by the ﬁrst character of the parameter string; the succeeding characters constitute the regular expression that allowed names must match.</dd> 
<dt><b>-n <i>c</i><i>regexp</i>, --no-name=<i>c</i><i>regexp</i></b></dt> 
<dd>Specify the names not allowed in context <i>c</i> as the extended regular expression <i>regexp</i>. <br/> If both <b>-N</b> and and <b>-n</b> are speciﬁed for a context <i>c</i>, then the allowing match takes precedence. For instance, to require that all user deﬁned type names be terminated with <b>_t</b>, specify <b>-nt -Nt'_t$'</b>. The quotes in the latter parameter are required to remove the special meaning from <b>$</b> in the command line shell you are probably using to invoke Maria.</dd> 
<dt><b>-P <i>model</i>, --probabilistic=<i>model</i></b></dt> 
<dd>Load <i>model</i> and prepare for analyzing it by constructing a set of reachable states in the main memory by using a technique called <i>bitstate hashing</i>.</dd> 
<dt><b>-p <i>command</i>, --property-translator=<i>command</i></b></dt> 
<dd>Specify the command to use for translating property automata. The command should read a formula from the standard input and write a corresponding automaton description to the standard output. The translator <b>lbt</b> is compatible with this option.</dd> 
<dt><b>-q <i>limit</i>, --quantification-limit=<i>limit</i></b></dt> 
<dd>Prevent quantiﬁcation (multi-set sum) of types having more than <i>limit</i> possible values. A limit of 0 disables the checks.</dd> 
<dt><b>-U <i>symbol</i>, --undefine=<i>symbol</i></b></dt> 
<dd>Undeﬁne the preprocessor symbol <i>symbol</i>.</dd> 
<dt><b>-u [<i>a</i>][<i>f</i>[<i>outﬁle</i>]], --unfold=[<i>a</i>][<i>f</i>[<i>outﬁle</i>]]</b></dt> 
<dd>Unfold the net using algorithm <i>a</i> and write it in format <i>f</i> to <i>outﬁle</i>. If <i>outﬁle</i> is not speciﬁed, dump the unfolded net to the standard output. Possible formats are <b>m</b> (Maria (human-readable), default), <b>l</b> (LoLA), <b>p</b> (PEP), and <b>r</b> (PROD). There are two algorithms: traditional (default) and reduced by constructing a <i>coverable marking</i> (<b>M</b>).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number of Maria and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display verbose information on diﬀerent stages of the analysis.</dd> 
<dt><b>-W, --warnings</b></dt> 
<dd>Enable warnings about suspicious net constructs. This is the default behavior.</dd> 
<dt><b>-w, --no-warnings</b></dt> 
<dd>The opposite of <b>-W</b>. Disable all warnings.</dd> 
<dt><b>-x <i>numberbase</i>, --radix=<i>numberbase</i></b></dt> 
<dd>Specify the number base for diagnostic output. Allowed values for <i>numberbase</i> are <b>oct</b>, <b>octal</b>, <b>8</b>, <b>hex</b>, <b>hexadecimal</b>, <b>16</b>, <b>dec</b>, <b>decimal</b> and <b>10</b>. The default is to use decimal numbers.</dd> 
<dt><b>-Y, --compress-hidden</b></dt> 
<dd>Reduce the set of reachable states by not storing the successor states of transitions instances for which a <b>hide</b> condition holds. The hidden successors are stored to a separate state set. This option may save memory (<b>-L</b> or <b>-m</b>) or reduce the probability that states are omitted (<b>-M</b> or <b>-P</b>), and it may improve the eﬃciency of parallel analysis (<b>-j</b> or <b>-k</b>), but it may also considerably increase the processor time requirement. The option also works with liveness model checking, but there is no guarantee that the truth values of liveness properties remain unchanged. This option can be combined with <b>-Z</b>.</dd> 
<dt><b>-y, --no-compress-hidden</b></dt> 
<dd>The opposite of <b>-Y</b>. This is the default behavior.</dd> 
<dt><b>-Z, --compress-paths</b></dt> 
<dd>Reduce the set of reachable states by not storing intermediate states that have at most one successor. This option may save memory (<b>-L</b> or <b>-m</b>) or reduce the probability that states are omitted (<b>-M</b> or <b>-P</b>), and it may improve the eﬃciency of parallel analysis (<b>-j</b> or <b>-k</b>), but it may also considerably increase the processor time requirement. The option also works with liveness model checking, but there is no guarantee that the truth values of liveness properties remain unchanged. This option can be combined with <b>-Y</b>.</dd> 
<dt><b>-z, --no-compress-paths</b></dt> 
<dd>The opposite of <b>-Z</b>. This is the default behavior.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lbt</b>(1), <b>maria-vis</b>(1), <b>maria-cso</b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/maria/runtime/*.h</i></dt> 
<dd>The run-time library for the compilation option</dd> 
<dt><i>/usr/share/doc/maria/foldname.pl</i></dt> 
<dd>Script for demangling identiﬁers in unfolded net output <br/> The programs are documented fully by <i>Maria</i>, available via the Info system.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Marko Mäkelä &lt;msmakela@tcs.hut.fi&gt;. Maria was written by <b>Marko Mäkelä,</b> and some algorithms were designed by <b>Kimmo Varpaaniemi,</b> <b>Timo Latvala</b> and <b>Emil Falck.</b> Please see the copyright ﬁle in <i>/usr/share/doc/maria</i> for details.</p>
