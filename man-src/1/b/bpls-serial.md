---
title: "bpls.serial(1)"
name: "bpls-serial"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpls-serial/"
description: "bpls.serial – ADIOS2 utility"
---

<p>bpls.serial – ADIOS2 utility</p> <h2>DESCRIPTION</h2>
<p>usage: bpls [OPTIONS] file [mask1 mask2 ...]</p>
<p>List/dump content of a BP/HDF5 file. A mask can be a shell pattern like with 'ls' e.g. &quot;*/x?&quot;. Variables with multiple timesteps are reported with an extra dimensions. The time dimension is the first dimension then.</p>
<dl> 
<dt><b>--long</b></dt> 
<dd>| <b>-l</b> Print values of all scalars and attributes and min/max values of arrays (no overhead to get them!)</dd> 
<dt><b>--attrs</b></dt> 
<dd>| <b>-a</b> List/match attributes too</dd> 
<dt><b>--attrsonly</b> | <b>-A</b></dt> 
<dd>List attributes only</dd> 
<dt><b>--meshes</b></dt> 
<dd>| <b>-m</b> List meshes</dd> 
<dt><b>--timestep</b></dt> 
<dd>| <b>-t</b> Read content step by step (stream reading)</dd> 
<dt><b>--ignore_flatten</b></dt> 
<dd>Display steps as written (don't flatten, even if writer said to)</dd> 
<dt><b>--dump</b></dt> 
<dd>| <b>-d</b> Dump matched variables/attributes To match attributes too, add option <b>-a</b></dd> 
<dt><b>--regexp</b></dt> 
<dd>| <b>-e</b> Treat masks as extended regular expressions</dd> 
<dt><b>--output</b></dt> 
<dd>| <b>-o</b> &lt;path&gt; Print to a file instead of stdout</dd> 
<dt><b>--start</b></dt> 
<dd>| <b>-s</b> &quot;spec&quot; Offset indices in each dimension (default is 0 for all dimensions) &lt;0 is handled as in python (<b>-1</b> is last)</dd> 
<dt><b>--count</b></dt> 
<dd>| <b>-c</b> &quot;spec&quot; Number of elements in each dimension <b>-1</b> denotes 'until end' of dimension (default is <b>-1</b> for all dimensions)</dd> 
<dt><b>--noindex</b></dt> 
<dd>| <b>-y</b> Print data without array indices</dd> 
<dt><b>--string</b></dt> 
<dd>| <b>-S</b> Print 8bit integer arrays as strings</dd> 
<dt><b>--columns</b></dt> 
<dd>| <b>-n</b> &quot;cols&quot; Number of data elements per row to print</dd> 
<dt><b>--format</b></dt> 
<dd>| <b>-f</b> &quot;str&quot; Format string to use for one data item in print instead of the default. E.g. &quot;%6.3f&quot;</dd> 
<dt><b>--hidden_attrs</b></dt> 
<dd>Show hidden ADIOS attributes in the file</dd> 
<dt><b>--decomp</b></dt> 
<dd>| <b>-D</b> Show decomposition of variables as layed out in file</dd> 
<dt><b>--error</b></dt> 
<dd>| <b>-X</b> string Specify read accuracy (error,norm,rel|abs) e.g. error=&quot;0.0,0.0,abs&quot; L2 norm = 0.0, Linf = inf</dd> 
<dt><b>--transport-parameters</b> | <b>-T</b></dt> 
<dd>Specify File transport parameters e.g. &quot;Library=stdio&quot;</dd> 
<dt><b>--engine</b></dt> 
<dd>| <b>-E</b> &lt;name&gt; Specify ADIOS Engine</dd> 
<dt><b>--engine-params</b></dt> 
<dd>| <b>-P</b> string Specify ADIOS Engine Parameters e.g. &quot;SelectSteps=0:n:2&quot;</dd>
<dd>Examples for slicing: <b>-s</b> &quot;0,0,0&quot; <b>-c</b> &quot;1,99,1&quot;: Print 100 elements (of the 2nd dimension). <b>-s</b> &quot;0,0&quot; <b>-c</b> &quot;1,-1&quot;: Print the whole 2nd dimension however large it is. <b>-s</b> &quot;-1,-1&quot; <b>-c</b> &quot;1,1&quot;: Print the very last element (of a 2D array)</dd></dl>
<p>Help options</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>| <b>-h</b> Print this help.</dd> 
<dt><b>--verbose</b></dt> 
<dd>| <b>-v</b> Print log about what this program is doing. Use multiple <b>-v</b> to increase logging level.</dd> 
<dt><b>--version</b></dt> 
<dd>| <b>-V</b> Print version information; compatible with <b>--verbose</b> for additional information, i.e. <b>-v</b> <b>--version</b>.</dd>
</dl>
<p>Typical use: bpls <b>-lav</b> &lt;file&gt;</p>
