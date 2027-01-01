---
title: "gnmanalyse(1)"
name: "gnmanalyse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnmanalyse/"
description: "gnmanalyse – Analyses networks"
---

<p>gnmanalyse – Analyses networks</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gnmanalyse [--help][--help-general][-q][-quiet][--long-usage]
                  [dijkstra &lt;start_gfid&gt; &lt;end_gfid [-alo &lt;NAME&gt;=&lt;VALUE&gt;]...]
                  [kpaths &lt;start_gfid&gt; &lt;end_gfid&gt; &lt;k&gt; [-alo NAME=VALUE]...]
                  [resource [-alo &lt;NAME&gt;=&lt;VALUE&gt;]...]
                  [-ds &lt;ds_name&gt;][-f &lt;ds_format&gt;][-l &lt;layer_name&gt;]
                  [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
                  &lt;gnm_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnmanalyse</b> program provides analysing capabilities of geographical networks in GDAL. The results of calculations are return in an OGRLayer format or as a console text output if such layer is undefined. All calculations are made considering the blocking state of features.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>dijkstra &lt;start_gfid&gt; &lt;end_gfid&gt;</b></dt> 
<dd>Calculates the best path between two points using Dijkstra algorithm from start_gfid point to end_gfid point.</dd>
</dl><dl> 
<dt><b>kpaths &lt;start_gfid&gt; &lt;end_gfid&gt;</b></dt> 
<dd>Calculates K shortest paths between two points using Yen's algorithm (which internally uses Dijkstra algorithm for single path calculating) from start_gfid point to end_gfid point.</dd>
</dl><dl> 
<dt><b>resource</b></dt> 
<dd>Calculates the &quot;resource distribution&quot;. The connected components search is performed using breadth-first search and starting from that features which are marked by rules as 'EMITTERS'.</dd>
</dl><dl> 
<dt><b>-d &lt;ds_name&gt;</b></dt> 
<dd>The name and path of the dataset to save the layer with resulting paths. Not need to be existed dataset.</dd>
</dl><dl> 
<dt><b>-f &lt;ds_format&gt;</b></dt> 
<dd>Define this to set the format of newly created dataset.</dd>
</dl><dl> 
<dt><b>-l &lt;layer_name&gt;</b></dt> 
<dd>The name of the resulting layer. If the layer exist already - it will be rewritten.</dd>
</dl><dl> 
<dt><b>&lt;gnm_name&gt;</b></dt> 
<dd>The network to work with (path and name).</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific)</dd>
</dl><dl> 
<dt><b>-alo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Algorithm option (format specific)</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Mikhail Gusev &lt;gusevmihs@gmail.com&gt;, Dmitry Baryshnikov &lt;polimax@mail.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
