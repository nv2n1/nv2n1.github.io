---
title: "ctags-universal-lang-r(7)"
name: "ctags-universal-lang-r"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-r/"
description: "ctags-lang-r – Random notes about tagging R source code with Universal Ctags"
---

<p>ctags-lang-r - Random notes about tagging R source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+R ...
ctags ... --language-force=R ...
ctags ... --map-R=+.r ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging R source code with Universal Ctags.</p> <h2>Kinds</h2>
<p>If a variable gets a value returned from a <i>well-known constructor</i> and the variable appears for the first time in the current input file, the R parser makes a tag for the variable and attaches a kind associated with the constructor to the tag regardless of whether the variable appears in the top-level context or a function.</p>
<p>Well-known constructor and kind mapping</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constructor</td> <td>kind</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">function()</td> <td>function</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">c()</td> <td>vector</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">list()</td> <td>list</td> </tr> <tr> <td style="border-right-style: solid;">data.frame()</td> <td>dataframe</td> </tr>
</table>
<p>If a variable doesn't get a value returned from one of well-known constructors, the R parser attaches <b>globalVar</b> or <b>functionVar</b> kind to the tag for the variable depending on the context.</p>
<p>Here is an example demonstrating the usage of the kinds:</p>
<p>&quot;input.r&quot;</p> 
<pre>G &lt;- 1
v &lt;- c(1, 2)
l &lt;- list(3, 4)
d &lt;- data.frame(n = v)
f &lt;- function(a) {
        g &lt;- function (b) a + b
        w &lt;- c(1, 2)
        m &lt;- list (3, 4)
        e &lt;- data.frame(n = w)
        L &lt;- 2
}
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --sort=no --fields=+KZ -o - input.r&quot;</p> 
<pre>G       input.r /^G &lt;- 1$/;&quot;    globalVar
v       input.r /^v &lt;- c(1, 2)$/;&quot;      vector
l       input.r /^l &lt;- list(3, 4)$/;&quot;   list
d       input.r /^d &lt;- data.frame(n = v)$/;&quot;    dataframe
n       input.r /^d &lt;- data.frame(n = v)$/;&quot;    nameattr        scope:dataframe:d
f       input.r /^f &lt;- function(a) {$/;&quot;        function
g       input.r /^      g &lt;- function (b) a + b$/;&quot;     function        scope:function:f
w       input.r /^      w &lt;- c(1, 2)$/;&quot;        vector  scope:function:f
m       input.r /^      m &lt;- list (3, 4)$/;&quot;    list    scope:function:f
e       input.r /^      e &lt;- data.frame(n = w)$/;&quot;      dataframe       scope:function:f
n       input.r /^      e &lt;- data.frame(n = w)$/;&quot;      nameattr        scope:dataframe:f.e
L       input.r /^      L &lt;- 2$/;&quot;      functionVar     scope:function:f
</pre>
<h2>SEE ALSO</h2>
<p>ctags(1)</p>
