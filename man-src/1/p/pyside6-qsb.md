---
title: "pyside6-qsb(1)"
name: "pyside6-qsb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qsb/"
description: "pyside6-qsb – qsb"
---

<p>pyside6-qsb – qsb</p> <h2>SYNOPSIS</h2>
<pre><code>qsb [options] file</code></pre><h2>DESCRIPTION</h2>
<p>Qt Shader Baker (using QShader from Qt 6.11.2)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-b</b>, <b>--batchable</b></dt> 
<dd>Also generates rewritten vertex shader for Qt Quick scene graph batching.</dd> 
<dt><b>--zorder-loc</b> &lt;location&gt;</dt> 
<dd>The extra vertex input location when rewriting for batching. Defaults to 7.</dd> 
<dt><b>--glsl</b> &lt;versions&gt;</dt> 
<dd>Comma separated list of GLSL versions to generate. (for example, &quot;100 es,120,330&quot;)</dd> 
<dt><b>--hlsl</b> &lt;versions&gt;</dt> 
<dd>Comma separated list of HLSL (Shader Model) versions to generate. F.ex. 50 is 5.0, 51 is 5.1.</dd> 
<dt><b>--msl</b> &lt;versions&gt;</dt> 
<dd>Comma separated list of Metal Shading Language versions to generate. F.ex. 12 is 1.2, 20 is 2.0.</dd> 
<dt><b>--qt6</b></dt> 
<dd>Equivalent to <b>--glsl</b> &quot;100 es,120,150&quot; <b>--hlsl</b> 50 <b>--msl</b> 12. This set is commonly used with shaders for Qt Quick materials and effects.</dd> 
<dt><b>--msltess</b></dt> 
<dd>Indicates that a vertex shader is going to be used in a pipeline with tessellation. Mandatory for vertex shaders planned to be used with tessellation when targeting Metal (<b>--msl</b>).</dd> 
<dt><b>--tess-vertex-count</b> &lt;count&gt;</dt> 
<dd>The output vertex count from the tessellation control stage. Mandatory for tessellation evaluation shaders planned to be used with Metal. The default value is 3. If it does not match the tess.control stage, the generated MSL code will not function as expected.</dd> 
<dt><b>--tess-mode</b> &lt;mode&gt;</dt> 
<dd>The tessellation mode: triangles or quads. Mandatory for tessellation control shaders planned to be used with Metal. The default value is triangles. Isolines are not supported with Metal. If it does not match the tess.evaluation stage, the generated MSL code will not function as expected.</dd> 
<dt><b>--view-count</b> &lt;num_views&gt;</dt> 
<dd>The number of views the shader is used with. num_views must be &gt;= 2. Mandatory when multiview rendering is used (gl_ViewIndex). Set only for vertex shaders that really do rely on multiview (as the resulting asset is tied to num_views). Can be set for fragment shaders too, to get QSHADER_VIEW_COUNT auto-defined. (useful for ensuring uniform buffer layouts)</dd> 
<dt><b>-g</b></dt> 
<dd>Generate full debug info for SPIR-V and DXBC</dd> 
<dt><b>-O</b></dt> 
<dd>Invoke spirv-opt (external tool) to optimize SPIR-V for performance.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;filename&gt;</dt> 
<dd>Output file for the shader pack.</dd> 
<dt><b>--orig-file</b> &lt;filename&gt;</dt> 
<dd>Filename to be be used for dependency tracking instead of &lt;file&gt;.</dd> 
<dt><b>--qsbversion</b> &lt;version&gt;</dt> 
<dd>QSB version to use for the output file. By default the latest version is automatically used, use only to bake compatibility versions. F.ex. 64 is Qt 6.4.</dd> 
<dt><b>-c</b>, <b>--fxc</b></dt> 
<dd>In combination with <b>--hlsl</b> invokes fxc (SM 5.0/5.1) or dxc (SM 6.0+) to store DXBC or DXIL instead of HLSL.</dd> 
<dt><b>-t</b>, <b>--metallib</b></dt> 
<dd>In combination with <b>--msl</b> builds a Metal library with xcrun metal(lib) and stores that instead of the source. Suitable only when targeting macOS, not iOS.</dd> 
<dt><b>-T</b>, <b>--metallib-ios</b></dt> 
<dd>In combination with <b>--msl</b> builds a Metal library with xcrun metal(lib) and stores that instead of the source. Suitable only when targeting iOS, not macOS.</dd> 
<dt><b>-D</b>, <b>--define</b> &lt;name[=value]&gt;</dt> 
<dd>Define macro. This argument can be specified multiple times.</dd> 
<dt><b>-p</b>, <b>--per-target</b></dt> 
<dd>Enable per-target compilation. (instead of source-&gt;SPIRV-&gt;targets, do source-&gt;SPIRV-&gt;target separately for each target)</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>Switches to dump mode. Input file is expected to be a shader pack.</dd> 
<dt><b>-x</b>, <b>--extract</b> &lt;what&gt;</dt> 
<dd>Switches to extract mode. Input file is expected to be a shader pack. Result is written to the output specified by <b>-o</b>. Pass <b>-b</b> to choose the batchable variant. &lt;what&gt;=reflect|spirv,&lt;version&gt;|glsl,&lt;version&gt;|...</dd> 
<dt><b>-r</b>, <b>--replace</b> &lt;what&gt;</dt> 
<dd>Switches to replace mode. Replaces the specified shader in the shader pack with the contents of a file. This argument can be specified multiple times. Pass <b>-b</b> to choose the batchable variant. Also supports adding a shader for a target/variant that was not present before. &lt;what&gt;=&lt;target&gt;,&lt;filename&gt; where &lt;target&gt;=spirv,&lt;version&gt;|glsl,&lt;version&gt;|...</dd> 
<dt><b>-e</b>, <b>--erase</b> &lt;what&gt;</dt> 
<dd>Switches to erase mode. Removes the specified shader from the shader pack. Pass <b>-b</b> to choose the batchable variant. &lt;what&gt;=spirv,&lt;version&gt;|glsl,&lt;version&gt;|...</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Enables silent mode. Only fatal errors will be printed.</dd> 
<dt><b>--mediump</b></dt> 
<dd>Default to medium precision for floats in fragment shaders instead of high. GLSL ES only; ignored for everything else, including GLSL.</dd> 
<dt><b>--depfile</b> &lt;depfile&gt;</dt> 
<dd>Enables generating the depfile for the input shaders, using the #include statements.</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>file</dt> 
<dd>Vulkan GLSL source file to compile. The file extension determines the shader stage, and can be one of .vert, .tesc, .tese, .geom, .frag, .comp. Note: Tessellation control/evaluation is not supported with HLSL, instead use <b>-r</b> to inject handcrafted hull/domain shaders. Some targets may need special arguments to be set, e.g. MSL tessellation will likely need <b>--msltess</b>, <b>--tess-vertex-count</b>, <b>--tess-mode</b>, depending on the stage. Geometry shaders are not supported with Metal.</dd>
</dl>
