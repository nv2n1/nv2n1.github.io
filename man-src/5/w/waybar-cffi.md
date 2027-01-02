---
title: "waybar-cffi(5)"
name: "waybar-cffi"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-cffi/"
description: "waybar – cffi module"
---

<p>waybar – cffi module</p> <h2>DESCRIPTION</h2>
<p>The <b>cffi</b> module gives full control of a GTK widget to a third-party dynamic library, to create more complex modules using different programming languages.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>cffi/&lt;name&gt;</b></p>
<p><b>module_path</b>: <br/> typeof: string <br/> The path to the dynamic library to load to control the widget.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p>
<p>Some additional configuration may be required depending on the cffi dynamic library being used.</p> <h2>EXAMPLES</h2> <h3>C example:</h3>
<p>An example module written in C can be found at https://github.com/Alexays/Waybar/resources/custom_modules/cffi_example/</p>
<p>Waybar config to enable the module:</p> <pre>&quot;cffi/c_example&quot;: {
	&quot;module_path&quot;: &quot;.config/waybar/cffi/wb_cffi_example.so&quot;
}</pre> <h2>STYLE</h2>
<p>The classes and IDs are managed by the cffi dynamic library.</p>
