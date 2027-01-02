---
title: "jx_repl(1)"
name: "jx_repl"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jx_repl/"
description: "jx_repl – interactive command line tool to explore the JX expression language."
---

<p><b>jx_repl</b> - interactive command line tool to explore the JX expression language.</p>
 <h2>SYNOPSIS</h2>
<pre><code>jx_repl</code></pre><h2>DESCRIPTION</h2>
<p><b>jx_repl</b> is an interactive tool to explore the JX expression language. <b>jx_repl</b> will read in a JX expression, evaluate it, print the result, then save both the query and the result to the context. Results of previous expressions can be referenced via the out_%d` symbol, and their corresponding query via the `in_%d` symbol. The program will exit on EOF or when the user enters 'quit' or 'exit.</p>
<p><b>jx_repl</b> also reserves certain symbols in the context to act as commands when entered:</p>

<ul> <li><b>help</b> display a help message which lists details on reserved commands.</li> <li><b>functions</b> display a list of functions supported by JX.</li> <li><b>values</b> display a list of values supported by JX.</li> <li><b>operators</b> display a list of operators supported by JX.</li> <li><b>catalog</b> fetch the catalog data.</li> <li><b>exit</b> exit the program.</li> <li><b>quit</b> same as 'exit'.   </li>
</ul> <h2>EXIT STATUS</h2>
<p>Will always return 0</p>
 <h2>EXAMPLES</h2>
<p>Simply run <b>jx_repl</b> with no parameters:</p>

<dl> 
 
<dd> <pre>% jx_repl
Welcome to the JX Language Explorer.
Type 'help' for help
in_0 :</pre> </dd>
</dl>
<p>Enter any valid JX expression:</p>

<dl> 
 
<dd> <pre>% jx_repl
in_0  : [ &quot;file&quot; + x + &quot;.txt&quot; for x in range(3) ]
out_0 :
[
  &quot;file0.txt&quot;,
  &quot;file1.txt&quot;,
  &quot;file2.txt&quot;
]</pre> </dd>
</dl>
<p>Fetch the catalog data:</p>

<dl> 
 
<dd> <pre>% jx_repl
in_1  : catalog
out_1 :
[
  {
    &quot;name&quot;:NAME,
    &quot;lastheardfrom&quot;:1620308581,
    &quot;address&quot;:ADDRESS,
    ...
    &quot;type&quot;:&quot;wq_factory&quot;
  },
  ...
]</pre> </dd>
</dl>
<p>Perform operations on previous output</p>

<dl> 
 
<dd> <pre>% jx_repl
in_2  : select(out_1, type==&quot;wq_master&quot;)
out_2 :
[
  {
    &quot;name&quot;:NAME,
    &quot;lastheardfrom&quot;:1620308755,
    &quot;address&quot;:ADDRESS,
    &quot;tasks_total_disk&quot;:0,
    &quot;tasks_total_memory&quot;:0,
    ...
    &quot;type&quot;: wq_master
  }
  ...
]</pre> </dd>
</dl>
<p>Do more operations on previous output</p>

<dl> 
 
<dd> <pre>% jx_repl
in_3  : join(project(out_2, name), &quot;, &quot;)
out_3 : NAME_1, NAME_2, NAME_3, ..., NAME_N</pre> </dd>
</dl>
<p>Now, fetch the query used to attain that output</p>

<dl> 
 
<dd> <pre>% jx_repl
in_4  : in_4
out_4 : join(project(select(fetch(&quot;http://catalog.cse.nd.edu:9097/query.json&quot;),type==&quot;wq_master&quot;),name),&quot;, &quot;)</pre> </dd>
</dl>
<p>Call one of reserved commands</p>

<dl> 
 
<dd> <pre>% jx_repl
in_5  : help
  help          display this message
  functions     display a list of functions supported by the JX language
  values        display a list of values supported by the JX language
  operators     display a list of operators supported by the JX language
  in_#          the #'th input query
  out_#         result of in_#
  catalog       alias to fetch catalog data
  quit|exit     exit program
    </pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
