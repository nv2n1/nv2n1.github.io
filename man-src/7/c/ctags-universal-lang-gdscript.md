---
title: "ctags-universal-lang-gdscript(7)"
name: "ctags-universal-lang-gdscript"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-gdscript/"
description: "ctags-lang-gdscript – Random notes about tagging GDScript source code with Universal Ctags"
---

<p>ctags-lang-gdscript - Random notes about tagging GDScript source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+GDScript ...
ctags ... --language-force=GDScript ...
ctags ... --map-GDScript=+.gd ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging GDScript source code with Universal Ctags.</p> <h2>Storing Annotations</h2>
<p>Like the Python parser storing decorations to <b>decorations</b> field, the GDScript parser stores annotations starting from <i>@</i> to the language specific field, <b>annotations</b>. Though the field is enabled explicitly in following examples, the field is enabled by default.</p>
<p>&quot;input.gd&quot;</p> 
<pre>@export
var s = &quot;Hello&quot;
@master
func f(msg):
        print(msg)
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --sort=no --fields-GDScript=+{annotations} -o - input.gd&quot;</p> 
<pre>s       input.gd        /^var s = &quot;Hello&quot;$/;&quot;   v       annotations:export
f       input.gd        /^func f(msg):$/;&quot;      m       annotations:master
</pre>
<h2>Extracting func</h2>
<p>A language object defined with <i>func</i> keyword is tagged with <b>method</b> kind. Like annotations, the parser stores keywords modifying <i>func</i> like <i>static</i> to the <b>annotations</b> field.</p>
<p>&quot;input.gd&quot;</p> 
<pre>func f(x):
        return x
static func f_s(x):
        reutrn x
remote func f_r(x):
        return x
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --sort=no --fields=+K --fields-GDScript=+{annotations} -o - input.gd&quot;</p> 
<pre>f       input.gd        /^func f(x):$/;&quot;        method
f_s     input.gd        /^static func f_s(x):$/;&quot;       method  annotations:static
f_r     input.gd        /^remote func f_r(x):$/;&quot;       method  annotations:remote
</pre>
<h2>Tagging implicitly defined classes</h2>
<p>&quot;A file is a class!&quot; in GDScript. A class is implicitly defined. Functions, variables, constants, and signals are parts of the class though the class is unnamed by default.</p>
<p>If the language specific extra, <b>implicitClass</b>, is enabled, the parser makes a anonymous tag for the class. The parser fills the scope fields of the tags for all language objects defined in the file with the anonymous tag.</p>
<p>Let's see an example demonstrating the effect of the extra.</p>
<p>Turning off the extra:</p>
<p>&quot;input.gd&quot;</p> 
<pre>func f(x):
        return x
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+KZ --extras-GDScript=-{implicitClass} -o - input.gd&quot;</p> 
<pre>f       input.gd        /^func f(x):$/;&quot;        method
</pre>
<p>Turning on the extra:</p>
<p>&quot;input.gd&quot;</p> 
<pre>func g(x):
        return x
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+KZ --extras-GDScript=+{implicitClass} -o - input.gd&quot;</p> 
<pre>anon_class_84011bee0100 input.gd        /^func g(x):$/;&quot;        class
g       input.gd        /^func g(x):$/;&quot;        method  scope:class:anon_class_84011bee0100
</pre>
<h2>Tagging the name specified with class_name</h2>
<p><i>class_name</i> is a keyword for giving a name to the implicitly defined class. If <b>implicitClass</b> is turned off, the parser just extract the name coming after the keyword with <b>class</b> kind. If <b>implicitClass</b> is turned on, the parser converts the anonymous tag to a non-anonymous tag with the specified name. When converting, the parser also updates scope fields of the other tags in the file.</p>
<p>Turning off the extra:</p>
<p>&quot;input.gd&quot;</p> 
<pre>class_name c
func f(x):
        return x
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+KZ --extras-GDScript=-{implicitClass} -o - input.gd&quot;</p> 
<pre>c       input.gd        /^class_name c$/;&quot;      class
f       input.gd        /^func f(x):$/;&quot;        method
</pre>
<p>Turning on the extra:</p>
<p>&quot;input.gd&quot;</p> 
<pre>class_name C
func g(x):
        return x
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+KZ --extras-GDScript=+{implicitClass} -o - input.gd&quot;</p> 
<pre>C       input.gd        /^class_name C$/;&quot;      class
g       input.gd        /^func g(x):$/;&quot;        method  scope:class:C
</pre>
<h2>Filling inherits field</h2>
<p><i>extends</i> keyword specifies the super class for the implicitly defined class. If <i>implicitClass</i> extra is turned on, the parser fills <b>inherits</b> field of the tag for the implicitly defined class with the name of super class.</p>
<p>&quot;input.gd&quot;</p> 
<pre>extends B
class_name C
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+Ki --extras-GDScript=+{implicitClass} -o - input.gd&quot;</p> 
<pre>C       input.gd        /^class_name C$/;&quot;      class   inherits:B
</pre>
<p>When <i>--extras=+r</i> is given, the parser extracts the class specified with the <i>extends</i> keyword as a reference tag of <b>class</b> kind with <b>extended</b> role.</p>
<p>&quot;input.gd&quot;</p> 
<pre>extends B
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --fields=+rEK --extras=+r -o - input.gd&quot;</p> 
<pre>B       input.gd        /^extends B$/;&quot; class   roles:extended  extras:reference
</pre>
<h2>SEE ALSO</h2>
<p>ctags(1)</p>
