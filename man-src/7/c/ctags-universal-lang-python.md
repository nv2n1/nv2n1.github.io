---
title: "ctags-universal-lang-python(7)"
name: "ctags-universal-lang-python"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-python/"
description: "ctags-lang-python – Random notes about tagging python source code with Universal Ctags"
---

<p>ctags-lang-python - Random notes about tagging python source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Python ...
ctags ... --language-force=Python ...
ctags ... --map-Python=+.py ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging python source code.</p> <h2>TAGGING import STATEMENTS</h2> <h3>Summary</h3>
<p><i>import X</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">imported</td> <td>N/A</td> </tr>
</table>
<p><i>import X as Y</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">indirectlyImported</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">namespace</td> <td style="border-right-style: solid;">definition</td> <td>nameref:module:X</td> </tr>
</table>
<p><i>from X import *</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr> <td style="border-right-style: solid;"><i>X</i></td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr>
</table>
<p><i>from X import Y</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>X</i></td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;"><i>Y</i></td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">imported</td> <td>scope:module:<i>X</i></td> </tr>
</table>
<p><i>from X import Y as Z</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>X</i></td> <td style="border-right-style: solid;">module</td> <td style="border-right-style: solid;">namespace</td> <td>N/A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>Y</i></td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">indirectlyImported</td> <td>scope:module:<i>X</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>Z</i></td> <td style="border-right-style: solid;">unknown</td> <td style="border-right-style: solid;">definition</td> <td>nameref:unknown:<i>Y</i></td> </tr>
</table>
<h3>Examples</h3>
<p>&quot;input.py&quot;</p> 
<pre>import X0
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzK input.py&quot;</p> 
<pre>X0      input.py        /^import X0$/;&quot; kind:module     roles:imported
</pre>
<p>A tag for an imported module has <b>module</b> kind with <b>imported</b> role. The module is not defined here; it is defined in another file. So the tag for the imported module is a reference tag; specify <b>--extras=+r</b> (or <b>--extras=+{reference}</b>) option for tagging it. &quot;roles:&quot; field enabled with <b>--fields=+r</b> is for recording the module is &quot;imported&quot; to the tag file.</p>
<p>&quot;input.py&quot;</p> 
<pre>import X1 as Y1
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzK --fields-Python=+{nameref} input.py&quot;</p> 
<pre>X1      input.py        /^import X1 as Y1$/;&quot;   kind:module     roles:indirectlyImported
Y1      input.py        /^import X1 as Y1$/;&quot;   kind:namespace  roles:def       nameref:module:X1
</pre>
<p>&quot;Y1&quot; introduces a new name and is defined here. So &quot;Y1&quot; is tagged as a definition tag. &quot;X1&quot; is imported in a way that its name cannot be used in this source file. For letting client tools know that the name cannot be used, <b>indirectlyImported</b> role is assigned for &quot;X1&quot;. &quot;Y1&quot; is the name for accessing objects defined in the module imported via &quot;X1&quot;. For recording this relationship, <b>nameref:</b> field is attached to the tag of &quot;Y1&quot;. Instead of <b>module</b> kind, <b>namespace</b> kind is assigned to &quot;Y1&quot; because &quot;Y1&quot; itself isn't a module.</p>
<p>&quot;input.py&quot;</p> 
<pre>from X2 import *
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzK input.py&quot;</p> 
<pre>X2      input.py        /^from X2 import *$/;&quot;  kind:module     roles:namespace
</pre>
<p>The module is not defined here; it is defined in another file. So the tag for the imported module is a reference tag. Unlike &quot;X0&quot; in &quot;import X0&quot;, &quot;X2&quot; may not be used because the names defined in &quot;X2&quot; can be used in this source file. To represent the difference <b>namespace</b> role is attached to &quot;X2&quot; instead of <b>imported</b>.</p>
<p>&quot;input.py&quot;</p> 
<pre>from X3 import Y3
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzKZ input.py&quot;</p> 
<pre>X3      input.py        /^from X3 import Y3$/;&quot; kind:module     roles:namespace
Y3      input.py        /^from X3 import Y3$/;&quot; kind:unknown    scope:module:X3 roles:imported
</pre>
<p>&quot;Y3&quot; is a name for a language object defined in &quot;X3&quot; module. &quot;scope:module:X3&quot; attached to &quot;Y3&quot; represents this relation between &quot;Y3&quot; and &quot;X3&quot;. ctags assigns <b>unknown</b> kind to &quot;Y3&quot; because ctags cannot know whether &quot;Y3&quot; is a class, a variable, or a function from the input file.</p>
<p>&quot;input.py&quot;</p> 
<pre>from X4 import Y4 as Z4
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --extras=+r --fields=+rzKZ input.py&quot;</p> 
<pre>X4      input.py        /^from X4 import Y4 as Z4$/;&quot;   kind:module     roles:namespace
Y4      input.py        /^from X4 import Y4 as Z4$/;&quot;   kind:unknown    scope:module:X4 roles:indirectlyImported
Z4      input.py        /^from X4 import Y4 as Z4$/;&quot;   kind:unknown    roles:def       nameref:unknown:Y4
</pre>
<p>&quot;Y4&quot; is similar to &quot;Y3&quot; of &quot;from X3 import Y3&quot; but the name cannot be used here. <b>indirectlyImported</b> role assigned to &quot;Y4&quot; representing this. &quot;Z4&quot; is the name for accessing the language object named in &quot;Y4&quot; in &quot;X4&quot; module. &quot;nameref:unknown:Y4&quot; attached to &quot;Z4&quot; and &quot;scope:module:X4&quot; attached to &quot;Y4&quot; represent the relations.</p> <h2>LAMBDA EXPRESSION AND TYPE HINT</h2> <h3>Summary</h3>
<p><i>id = lambda var0: var0</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr> <td style="border-right-style: solid;"><i>id</i></td> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">definition</td> <td>signature:(<i>var0</i>)</td> </tr>
</table>
<p><i>id_t: Callable[[int], int] = lambda var1: var1</i></p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">kind</td> <td style="border-right-style: solid;">role</td> <td>other noticeable fields</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>id_t</i></td> <td style="border-right-style: solid;">variable</td> <td style="border-right-style: solid;">definition</td> <td>typeref:typename:<i>Callable[[int], int]</i> nameref:function:anonFuncN</td> </tr> <tr> <td style="border-right-style: solid;">anonFuncN</td> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">definition</td> <td>signature:(<i>var1</i>)</td> </tr>
</table>
<h3>Examples</h3>
<p>&quot;input.py&quot;</p> 
<pre>from typing import Callable
id = lambda var0: var0
id_t: Callable[[int], int] = lambda var1: var1
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --fields=+KS --fields-Python=+{nameref} --extras=+{anonymous} input.py&quot;</p> 
<pre>id      input.py        /^id = lambda var0: var0$/;&quot;    function        signature:(var0)
id_t    input.py        /^id_t: Callable[[int], int] = lambda var1: var1$/;&quot;\
        variable        typeref:typename:Callable[[int], int]   nameref:function:anonFunc84011d2c0101
anonFunc84011d2c0101    input.py        /^id_t: Callable[[int], int] = lambda var1: var1$/;&quot;\
        function        signature:(var1)
</pre>
<p>If a variable (&quot;id&quot;) with no type hint is initialized with a lambda expression, ctags assigns <b>function</b> kind for the tag of &quot;id&quot;.</p>
<p>If a variable (&quot;id_t&quot;) with a type hint is initialized with a lambda expression, ctags assigns <b>variable</b> kind for the tag of &quot;id_t&quot; with <b>typeref:</b> and <b>nameref:</b> fields. ctags fills <b>typeref:</b> field with the value of the type hint. The way of filling <b>nameref:</b> is a bit complicated.</p>
<p>For the lambda expression used in initializing the type-hint'ed variable, ctags creates <b>anonymous</b> extra tag (&quot;anonFunc84011d2c0101&quot;). ctags fills the <b>nameref:</b> field of &quot;id_t&quot; with the name of <b>anonymous</b> extra tag: &quot;nameref:function:anonFunc84011d2c0101&quot;.</p>
<p>You may think why ctags does so complicated, and why ctags doesn't emit following tags output for the input:</p> 
<pre>id      input.py        /^id = \\$/;&quot;   function        signature:(var0)
id_t    input.py        /^id_t: \\$/;&quot;  function        typeref:typename:Callable[[int], int]   signature:(var1)
</pre>
<p>There is a reason. The other languages of ctags obey the following rule: ctags fills <b>typeref:</b> field for a tag of a callable object (like function) with the type of its return value. If we consider &quot;id_t&quot; is a function, its <b>typeref:</b> field should have &quot;typename:int&quot;. However, for filling <b>typeref:</b> with &quot;typename:int&quot;, ctags has to analyze &quot;Callable[[int], int]&quot; deeper. We don't want to do so.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <ul> <li>New role <b>entryPoint</b> for <b>module</b> kind <p>PythonEntryPoints parser emits tag entries having this role.</p> </li> <li>New role <b>entryPoint</b> for <b>function</b> kind <p>PythonEntryPoints parser emits tag entries having this role.</p> </li>
</ul><h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7), ctags-lang-iPythonCell(7)</p>
