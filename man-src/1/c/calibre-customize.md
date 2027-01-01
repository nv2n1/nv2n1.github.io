---
title: "calibre-customize(1)"
name: "calibre-customize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibre-customize/"
description: "calibre-customize – calibre-customize"
---

<p>calibre-customize – calibre-customize</p> 
<pre>calibre-customize options
</pre>
<p>Customize calibre by loading external plugins.</p>
<p>Whenever you pass arguments to <b>calibre-customize</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--add-plugin, -a</b></dt> 
<dd>Add a plugin by specifying the path to the ZIP file containing it.</dd>
</dl><dl> 
<dt><b>--build-plugin, -b</b></dt> 
<dd>For plugin developers: Path to the folder where you are developing the plugin. This command will automatically zip up the plugin and update it in calibre.</dd>
</dl><dl> 
<dt><b>--customize-plugin</b></dt> 
<dd>Customize plugin. Specify name of plugin and customization string separated by a comma. The customization string is the same as you would enter when customizing the plugin in the main calibre GUI.</dd>
</dl><dl> 
<dt><b>--disable-plugin</b></dt> 
<dd>Disable the named plugin</dd>
</dl><dl> 
<dt><b>--enable-plugin</b></dt> 
<dd>Enable the named plugin</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--list-plugins, -l</b></dt> 
<dd>List all installed plugins</dd>
</dl><dl> 
<dt><b>--remove-plugin, -r</b></dt> 
<dd>Remove a custom plugin by name. Has no effect on builtin plugins</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
