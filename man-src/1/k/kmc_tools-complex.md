---
title: "kmc_tools-complex(1)"
name: "kmc_tools-complex"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-complex/"
description: "kmc_tools-complex – complex operations with a number of input databases"
---

<p>kmc_tools-complex – complex operations with a number of input databases</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools complex &lt;operations_definition_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command executes a combination of operations as defined by &lt;operations_definition_file&gt;. It is text file with following syntax:</p>
 <pre> __________________________________________________________________
|INPUT:                                                            |
|&lt;input1&gt;=&lt;input1_db_path&gt; [params]                                |
|&lt;input2&gt;=&lt;input2_db_path&gt; [params]                                |
|...                                                               |
|&lt;inputN&gt;=&lt;inputN_db_path&gt; [params]                                |
|OUTPUT:                                                           |
|&lt;out_db_path&gt;=&lt;ref_input&gt;&lt;oper&gt;&lt;ref_input&gt;[&lt;oper&gt;&lt;ref_input&gt;[...] |
|[OUTPUT_PARAMS:                                                 __|
|&lt;output_params&gt;]                                               |  /
|                                                               | /
|_______________________________________________________________|/</pre> <h2>PARAMETERS</h2>
<p><b>input1, input2, ..., inputN</b></p>
<p>names of inputs used to define equation</p>
<p><b>input1_db_path, input2_db_path, ..., inputN_db_path</b></p>
<p>paths to k-mers sets</p>
<p>For each input there are additional parameters which can be set:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p><b>out_db_path</b></p>
<p>path to output database</p>
<p><b>ref_input</b></p>
<p>one of input1, input2, ..., inputN</p>
<p><b>oper</b></p>
<p>one of {*,-,~,+}, which refers to {intersect, kmers_subtract, counters_subtract, union}</p>
<p>Operator '*' has the highest priority. Other operators have equal priorities. The order of operations can be changed with parentheses.</p>
<p>Output parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p><b>-cs&lt;value&gt;</b></p>
<p>maximal value of a counter</p> <h2>EXAMPLE</h2> <pre> __________________________________________________________________
|INPUT:                                                            |
|set1 = kmc_o1 -ci5                                                |
|set2 = kmc_o2                                                     |
|set3 = kmc_o3 -ci10 -cx100                                      __|
|OUTPUT:                                                        |  /
|result = (set3+set1)*set2                                      | /
|_______________________________________________________________|/</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
