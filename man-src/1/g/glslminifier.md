---
title: "glslminifier(1)"
name: "glslminifier"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glslminifier/"
description: "glslminifier – filament material tools"
---

<p>glslminifier – filament material tools</p> <h2>DESCRIPTION</h2>
<p>glslminifier minifies GLSL shader code by removing comments, blank lines and indentation.</p> <h3>Usage:</h3>
<dl> 
 
<dd>glslminifier [options] &lt;input file&gt;</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message.</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>Print copyright and license information.</dd>
</dl>
<p><b>--output</b>, <b>-o</b></p>
<dl> 
 
<dd>Specify path to output file. If none provided, writes to stdout.</dd>
</dl>
<p><b>--optimization</b>, <b>-O</b> [none]</p>
<dl> 
 
<dd>Set the level of optimization. &quot;none&quot; performs a simple passthrough.</dd>
</dl>
<p><b>--line</b>, <b>-l</b> [name]</p>
<dl> 
 
<dd>Insert a #line directive on the first line of the shader with the given name. For example, <b>--line</b> foobar.h will insert the following:</dd> 
 
<dd>#if defined(GL_GOOGLE_cpp_style_line_directive) #line 0 &quot;foobar.h&quot; #endif</dd> 
 
<dd>This option is meant to be used with <b>-Onone</b> optimization.</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>glslminifier <b>-o</b> output.fs.min input.fs &gt; Output file: output.fs.min</dd>
</dl>
<p>glslminifier minifies GLSL shader code by removing comments, blank lines and indentation.</p> <h3>Usage:</h3>
<dl> 
 
<dd>glslminifier [options] &lt;input file&gt;</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message.</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>Print copyright and license information.</dd>
</dl>
<p><b>--output</b>, <b>-o</b></p>
<dl> 
 
<dd>Specify path to output file. If none provided, writes to stdout.</dd>
</dl>
<p><b>--optimization</b>, <b>-O</b> [none]</p>
<dl> 
 
<dd>Set the level of optimization. &quot;none&quot; performs a simple passthrough.</dd>
</dl>
<p><b>--line</b>, <b>-l</b> [name]</p>
<dl> 
 
<dd>Insert a #line directive on the first line of the shader with the given name. For example, <b>--line</b> foobar.h will insert the following:</dd> 
 
<dd>#if defined(GL_GOOGLE_cpp_style_line_directive) #line 0 &quot;foobar.h&quot; #endif</dd> 
 
<dd>This option is meant to be used with <b>-Onone</b> optimization.</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>glslminifier <b>-o</b> output.fs.min input.fs &gt; Output file: output.fs.min</dd>
</dl>
