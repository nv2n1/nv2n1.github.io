---
title: "matc(1)"
name: "matc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matc/"
description: "matc – filament material tools"
---

<p>matc – filament material tools</p> <h2>DESCRIPTION</h2>
<p>matc is a command-line tool to compile material definition. Usages:</p>
<dl> 
 
<dd>matc [options] &lt;input-file&gt;</dd>
</dl> <h3>Supported input formats:</h3>
<dl> 
 
<dd>Filament material definition (.mat)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--output</b>, <b>-o</b></p>
<dl> 
 
<dd>Specify path to output file</dd>
</dl>
<p><b>--platform</b>, <b>-p</b></p>
<dl> 
 
<dd>Shader family to generate: desktop, mobile or all (default)</dd>
</dl>
<p><b>--optimize-size</b>, <b>-S</b></p>
<dl> 
 
<dd>Optimize generated shader code for size instead of just performance</dd>
</dl>
<p><b>--api</b>, <b>-a</b></p>
<dl> 
 
<dd>Specify the target API: opengl (default), vulkan, metal, or all This flag can be repeated to individually select APIs for inclusion:</dd> 
 
<dd>matc <b>--api</b> opengl <b>--api</b> metal ...</dd>
</dl>
<p><b>--define</b>, <b>-D</b></p>
<dl> 
 
<dd>Add a preprocessor define macro via &lt;macro&gt;=&lt;value&gt;. &lt;value&gt; defaults to 1 if omitted. Can be repeated to specify multiple definitions:</dd> 
 
<dd>matc <b>-Dfoo</b>=<i>1</i> <b>-Dbar</b> <b>-Dbuzz</b>=<i>100</i> ...</dd>
</dl>
<p><b>--reflect</b>, <b>-r</b></p>
<dl> 
 
<dd>Reflect the specified metadata as JSON: parameters</dd>
</dl>
<p><b>--variant-filter=</b>&lt;filter&gt;, <b>-V</b> &lt;filter&gt;</p>
<dl> 
 
<dd>Filter out specified comma-separated variants:</dd> 
 
<dd>directionalLighting, dynamicLighting, shadowReceiver, skinning, vsm, fog</dd> 
 
<dd>This variant filter is merged with the filter from the material, if any</dd>
</dl>
<p><b>--version</b>, <b>-v</b></p>
<dl> 
 
<dd>Print the material version number</dd>
</dl> <h3>Internal use and debugging only:</h3>
<p><b>--optimize-none</b>, <b>-g</b></p>
<dl> 
 
<dd>Disable all shader optimizations, for debugging</dd>
</dl>
<p><b>--preprocessor-only</b>, <b>-E</b></p>
<dl> 
 
<dd>Optimize shaders by running only the preprocessor</dd>
</dl>
<p><b>--raw</b>, <b>-w</b></p>
<dl> 
 
<dd>Compile a raw GLSL shader into a SPIRV binary chunk</dd>
</dl>
<p><b>--output-format</b>, <b>-f</b></p>
<dl> 
 
<dd>Specify output format: blob (default) or header</dd>
</dl>
<p><b>--debug</b>, <b>-d</b></p>
<dl> 
 
<dd>Generate extra data for debugging</dd>
</dl>
<p><b>--print</b>, <b>-t</b></p>
<dl> 
 
<dd>Print generated shaders for debugging</dd>
</dl>
