---
title: "algotutor(1)"
name: "algotutor"
section: "1"
letter: "a"
url: "/docs/linux/man/1-algotutor/"
description: "algotutor – an interactive program for observing the intermediate steps of algorithms."
---

<p>algotutor – an interactive program for observing the intermediate steps of algorithms.</p> <h2>SYNOPSIS</h2>
<pre><code>algotutor [OPTION] ... DATA ...</code></pre><h2>DESCRIPTION</h2>
<p>algotutor is an interactive program for observing the intermediate steps of algorithms. The target audience is computer science students and/or anyone who studies algorithms and/or data structures. One can create data files in plain text format (actually perl anonymous hashes, but one need not care) and let algotutor runs through some predefined algorithm. Then one can step backward and forward through the execution sequence of the algorithm at different levels of details. It requires perl-Tk.</p>
<p><i>DATA</i> is the input data. For the dynamic programming algorithms such as lcs and matc, please see the respective entries in the following list; for other algorithms, it is the file name containing the actual input data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>ALGO</i></dt> 
<dd>Runs the algorithm ALGO. Currently ALGO can be one of:</dd>
</dl> <dl> 
<dt><b>bst</b> operations on binary search trees</dt> 
 
<dt><b>rbt</b> operations on red-black trees (<b>remove()</b> is not implemented yet)</dt> 
 
<dt><b>heap</b> operations on heaps -- the remove operation on a heap always removes the top element regardless of the argument</dt> 
 
<dt><b>sbs</b> stack-based search on graphs, a variant of depth first search</dt> 
 
<dt><b>bfs</b> breadth first search on graphs</dt> 
 
<dt><b>prim</b> Prim's minimal spanning tree on graphs</dt> 
 
<dt><b>dijk</b> Dijkstra's single-source shortest path on graphs</dt> 
 
<dt><b>flwa</b> Floyd-Warshall's all-pair shortest path on graphs (very, very slow)</dt> 
 
<dt><b>dom</b> 2-dimensional point domination</dt> 
 
<dt><b>graham</b> Graham's scan for convex hull</dt> 
 
<dt><b>lcs</b> longest common subsequence -- it requires two strings as the command line arguments. For example, &quot;algotutor -a lcs AGCTATACGATGACT GTCAGTATAGTCATATG&quot;</dt> 
 
<dt><b>matc</b> optimal matrix chain multiplication -- it requires an alternating sequence of integers and matrix names as the command line arguments. For example, &quot;algotutor -a matc 32 A 35 B 24 C 30 D 36 E 25 F 40 G 34 H 35&quot; means finding the optimal multiplication sequence of the chain of matrices: A of size 32 by 35, B of size 35 by 24, ... H of size 34 by 35.</dt> 

</dl> 
<dl> 
<dt><b>-s</b> <i>VERTEX</i></dt> 
<dd>Use VERTEX as the starting vertex (for sbs, bfs, prim, and dijk)</dd> 
<dt><b>-i</b> <i>STEP</i></dt> 
<dd>Display step STEP as the initial image.</dd> 
<dt><b>-d</b> <i>FILENAME</i></dt> 
<dd>Dump the picture into FILENAME as a ps file and exit immediately without going into interactive mode.</dd>
</dl> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License</p> <h2>AUTHOR</h2>
<p><b>Chao-Kuei Hung</b> ckhung AT ofset DOT org</p> <h2>SEE ALSO</h2>
<p>Please see /usr/share/doc/algotutor/doc/ for examples and the full set of documentations.</p>
