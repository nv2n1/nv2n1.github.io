---
title: "ctags-universal-lang-julia(7)"
name: "ctags-universal-lang-julia"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-julia/"
description: "ctags-lang-julia – Random notes about tagging Julia source code with Universal-ctags"
---

<p>ctags-lang-julia - Random notes about tagging Julia source code with Universal-ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Julia ...
ctags ... --language-force=Julia ...
ctags ... --map-Julia=+.jl ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging Julia source code.</p> <h2>TAGGING import AND using EXPRESSIONS</h2> <h3>Summary</h3>
<p><i>using X</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">used</td> <td>N/A</td> </tr>
</table>
<p><i>using X: a, b</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;">a, b</td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">used</td> <td>scope:module:X</td> </tr>
</table>
<p><i>import X</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">imported</td> <td>N/A</td> </tr>
</table>
<p><i>import X.a, Y.b</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">X, Y</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">a</td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">imported</td> <td>scope:module:X</td> </tr> <tr> <td style="border-right-style: solid;">b</td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">imported</td> <td>scope:module:Y</td> </tr>
</table>
<p><i>import X: a, b</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;">a,b</td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">imported</td> <td>scope:module:X</td> </tr>
</table>
<h3>Examples</h3>
<p>&quot;input.jl&quot;</p> 
<pre>using X0
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzK input.jl&quot;</p> 
<pre>X0      input.jl        /^using X0$/;&quot;  kind:module     roles:used
</pre>
<p><b>--extras=+r</b> (or <b>--extras=+{reference}</b>) option is needed for this tag, since it's a reference tag. This is because module <b>X</b> is not defined here. It is defined in another file. Enable <b>roles:</b> field with <b>--fields=+r</b> is for recording that the module is &quot;used&quot;, i.e., loaded by <b>using</b>.</p>
<p>&quot;input.jl&quot;</p> 
<pre>import X1.a, X2.b, X3
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzKZ input.jl&quot;</p> 
<pre>X1      input.jl        /^import X1.a, X2.b, X3$/;&quot;     kind:module     roles:namespace
X2      input.jl        /^import X1.a, X2.b, X3$/;&quot;     kind:module     roles:namespace
X3      input.jl        /^import X1.a, X2.b, X3$/;&quot;     kind:module     roles:imported
a       input.jl        /^import X1.a, X2.b, X3$/;&quot;     kind:unknown    scope:module:X1 roles:imported
b       input.jl        /^import X1.a, X2.b, X3$/;&quot;     kind:unknown    scope:module:X2 roles:imported
</pre>
<p>Why <b>X1</b> and <b>X2</b> have role &quot;namespace&quot;, while <b>X3</b> have role &quot;imported&quot;? It's because the symbol <b>a</b> in module <b>X1</b>, and <b>b</b> in module <b>X2</b> are brought to the current scope, but <b>X1</b> and <b>X2</b> themselves are not. We use &quot;namespace&quot; role for such modules.</p>
<p><b>X3</b> is different. The symbol <b>X3</b>, together with all exported symbols in <b>X3</b>, is brought to current scope. For such modules, we use &quot;imported&quot; or &quot;used&quot; role depending whether they are loaded by <b>import</b> or <b>using</b>.</p>
<p>Also, notice that <b>a</b> and <b>b</b> have the &quot;unknown&quot; kind. This is because we cannot know whether it's a function, constant, or macro, etc.</p> <h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7)</p>
