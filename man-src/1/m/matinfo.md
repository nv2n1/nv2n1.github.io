---
title: "matinfo(1)"
name: "matinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matinfo/"
description: "matinfo – filament material tools"
---

<p>matinfo – filament material tools</p> <h2>DESCRIPTION</h2>
<p>matinfo prints information about material files compiled with matc Usage:</p>
<dl> 
 
<dd>matinfo [options] &lt;material file&gt;</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--print-glsl</b>=<i>[index]</i>, <b>-g</b></p>
<dl> 
 
<dd>Print GLSL for the nth shader (0 is the first OpenGL shader)</dd>
</dl>
<p><b>--print-spirv</b>=<i>[index]</i>, <b>-s</b></p>
<dl> 
 
<dd>Validate and print disasm for the nth shader (0 is the first Vulkan shader)</dd>
</dl>
<p><b>--print-metal</b>=<i>[index]</i>, <b>-m</b></p>
<dl> 
 
<dd>Print Metal Shading Language for the nth shader (0 is the first Metal shader)</dd>
</dl>
<p><b>--print-vkglsl</b>=<i>[index]</i>, <b>-v</b></p>
<dl> 
 
<dd>Print the nth Vulkan shader transpiled into GLSL</dd>
</dl>
<p><b>--print-dic-glsl</b></p>
<dl> 
 
<dd>Print the GLSL dictionary</dd>
</dl>
<p><b>--print-dic-metal</b></p>
<dl> 
 
<dd>Print the Metal dictionary</dd>
</dl>
<p><b>--print-dic-vk</b></p>
<dl> 
 
<dd>Print the Vulkan dictionary</dd>
</dl>
<p><b>--web-server</b>=<i>[port]</i>, <b>-w</b></p>
<dl> 
 
<dd>Serve a web page at the given port (e.g. 8080)</dd>
</dl>
<p><b>--dump-binary</b>=<i>[index]</i>, <b>-b</b></p>
<dl> 
 
<dd>Dump binary SPIRV for the nth Vulkan shader to 'out.spv'</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--analyze-spirv</b>=<i>[index]</i>, <b>-a</b></p>
<dl> 
 
<dd>Print annotated GLSL for the nth shader (0 is the first Vulkan shader)</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>matinfo [options] &lt;material file&gt;</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--print-glsl</b>=<i>[index]</i>, <b>-g</b></p>
<dl> 
 
<dd>Print GLSL for the nth shader (0 is the first OpenGL shader)</dd>
</dl>
<p><b>--print-spirv</b>=<i>[index]</i>, <b>-s</b></p>
<dl> 
 
<dd>Validate and print disasm for the nth shader (0 is the first Vulkan shader)</dd>
</dl>
<p><b>--print-metal</b>=<i>[index]</i>, <b>-m</b></p>
<dl> 
 
<dd>Print Metal Shading Language for the nth shader (0 is the first Metal shader)</dd>
</dl>
<p><b>--print-vkglsl</b>=<i>[index]</i>, <b>-v</b></p>
<dl> 
 
<dd>Print the nth Vulkan shader transpiled into GLSL</dd>
</dl>
<p><b>--print-dic-glsl</b></p>
<dl> 
 
<dd>Print the GLSL dictionary</dd>
</dl>
<p><b>--print-dic-metal</b></p>
<dl> 
 
<dd>Print the Metal dictionary</dd>
</dl>
<p><b>--print-dic-vk</b></p>
<dl> 
 
<dd>Print the Vulkan dictionary</dd>
</dl>
<p><b>--web-server</b>=<i>[port]</i>, <b>-w</b></p>
<dl> 
 
<dd>Serve a web page at the given port (e.g. 8080)</dd>
</dl>
<p><b>--dump-binary</b>=<i>[index]</i>, <b>-b</b></p>
<dl> 
 
<dd>Dump binary SPIRV for the nth Vulkan shader to 'out.spv'</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--analyze-spirv</b>=<i>[index]</i>, <b>-a</b></p>
<dl> 
 
<dd>Print annotated GLSL for the nth shader (0 is the first Vulkan shader)</dd>
</dl>
