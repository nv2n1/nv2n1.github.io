---
title: "gegl(1)"
name: "gegl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gegl/"
description: "gegl – GEGL library manual page"
---

<p>gegl – GEGL library manual page</p> <h2>DESCRIPTION</h2>
<p>usage: gegl [options] &lt;file | <b>--</b> [op [op] ..]&gt;</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>this help information</dd> 
<dt><b>--list-all</b></dt> 
<dd>list all known operations</dd> 
<dt><b>--exists</b></dt> 
<dd>return 0 if the operation(s) exist</dd> 
<dt><b>--properties</b></dt> 
<dd>output the properties (name, type, description) of the operation</dd> 
<dt><b>-i</b>, <b>--file</b></dt> 
<dd>read xml from named file</dd> 
<dt><b>-x</b>, <b>--xml</b></dt> 
<dd>use xml provided in next argument</dd> 
<dt><b>--dot</b></dt> 
<dd>output a graphviz graph description</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>output generated image to named file, type based on extension.</dd> 
<dt><b>-p</b></dt> 
<dd>increment frame counters of various elements when processing is done.</dd> 
<dt><b>-s</b> scale, <b>--scale</b> scale</dt> 
<dd>scale output dimensions by this factor.</dd> 
<dt><b>-X</b></dt> 
<dd>output the XML that was read in</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print diagnostics while running</dd>
</dl>
<p>All parameters following <b>--</b> are considered ops to be chained together into a small composition instead of using an xml file, this allows for easy testing of filters. Be aware that the default value will be used for all properties.</p>
<p>unknown parameter '--version' giving you help instead</p>
<p>usage: gegl [options] &lt;file | <b>--</b> [op [op] ..]&gt;</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>this help information</dd> 
<dt><b>--list-all</b></dt> 
<dd>list all known operations</dd> 
<dt><b>--exists</b></dt> 
<dd>return 0 if the operation(s) exist</dd> 
<dt><b>--properties</b></dt> 
<dd>output the properties (name, type, description) of the operation</dd> 
<dt><b>-i</b>, <b>--file</b></dt> 
<dd>read xml from named file</dd> 
<dt><b>-x</b>, <b>--xml</b></dt> 
<dd>use xml provided in next argument</dd> 
<dt><b>--dot</b></dt> 
<dd>output a graphviz graph description</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>output generated image to named file, type based on extension.</dd> 
<dt><b>-p</b></dt> 
<dd>increment frame counters of various elements when processing is done.</dd> 
<dt><b>-s</b> scale, <b>--scale</b> scale</dt> 
<dd>scale output dimensions by this factor.</dd> 
<dt><b>-X</b></dt> 
<dd>output the XML that was read in</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print diagnostics while running</dd>
</dl>
<p>All parameters following <b>--</b> are considered ops to be chained together into a small composition instead of using an xml file, this allows for easy testing of filters. Be aware that the default value will be used for all properties.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gegl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gegl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gegl</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
