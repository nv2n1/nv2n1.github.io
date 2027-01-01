---

title: "mona(1)"
name: "mona"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mona/"
description: "mona – a decision procedure for the logics WS1S and WS2S"
---

<p>mona – a decision procedure for the logics WS1S and WS2S</p> <h2>SYNOPSIS</h2>
<pre><code>mona [ options ] mona-file</code></pre><h2>DESCRIPTION</h2>
<p><b>MONA</b> is a tool that translates formulas in the logics WS1S or WS2S into finite-state automata represented by BDDs. The formulas may express search patterns, temporal properties of reactive systems, parse tree constraints, etc. MONA also analyses the automaton resulting from the compilation, and determines whether the formula is valid and, if the formula is not valid, generates a counter-example.</p>
<p>The MONA project is a research project at Department of Computer Science, Aarhus University.</p>
<p>Full documentation, GPL source code, and related research papers are available from the MONA project home page at <b>http://www.brics.dk/mona</b></p> <h2>OPTIONS</h2>
<dl> 
<dt>-w</dt> 
<dd>Output whole automaton. Default is to only output its size.</dd> 
<dt>-n</dt> 
<dd>Don't analyze automaton. Default is to analyze for validity and unsatisfiability and to generate a satisfying example and counter-example.</dd> 
<dt>-t</dt> 
<dd>Print elapsed time for each phase. If -s is also used, the time for each automaton operation is also printed.</dd> 
<dt>-s</dt> 
<dd>Print statistics. Prints information for each automaton operation and a summary.</dd> 
<dt>-i</dt> 
<dd>Print intermediate automata (implies -s).</dd> 
<dt>-d</dt> 
<dd>Dump AST, symboltable, and code DAG. Useful for debugging.</dd> 
<dt>-q</dt> 
<dd>Quiet, don't print progress.</dd> 
<dt>-e</dt> 
<dd>Enable separate compilation. (See the MONALIB environment variable below.)</dd> 
<dt>-oN</dt> 
<dd>Code optimization level N (0=none, 1=safe, 2=heuristic) (default 1).</dd> 
<dt>-r</dt> 
<dd>Disable BDD index reordering, use order of declaration as index ordering. Default is to reorder BDD indices heuristically.</dd> 
<dt>-f</dt> 
<dd>Force normal tree-mode output style. Only applicable for WSRT mode.</dd> 
<dt>-m</dt> 
<dd>Alternative M2L-Str emulation (v1.3 style).</dd> 
<dt>-h</dt> 
<dd>Enable inherited acceptance analysis.</dd> 
<dt>-u</dt> 
<dd>Unrestrict output automata. Create conventional automata by converting &quot;don't-care&quot; states to &quot;reject&quot; states and minimizes.</dd> 
<dt>-gw</dt> 
<dd>Output whole automaton in Graphviz format (implies -n -q). (Graphviz is available at http://www.graphviz.org/)</dd> 
<dt>-gs</dt> 
<dd>Output satisfying example tree in Graphviz format (implies -q).</dd> 
<dt>-gc</dt> 
<dd>Output counter-example tree in Graphviz format (implies -q).</dd> 
<dt>-gd</dt> 
<dd>Dump code DAG in Graphviz format (implies -n -q).</dd> 
<dt>-xw</dt> 
<dd>Output whole automaton in external format (implies -n -q). &quot;External format&quot; is the format used by dfalib and gtalib, see the source package.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>MONALIB</dt> 
<dd>Defines the directory used for separate-compilation automata (default is current directory).</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to &lt;amoeller@cs.au.dk&gt;</p> <h2>AUTHORS</h2>
<p>Anders Moeller, Nils Klarlund, Jacob Elgaard, Theis Rauhe, and Morten Biehl.</p>
