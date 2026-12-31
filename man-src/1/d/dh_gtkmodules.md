---

title: "dh_gtkmodules(1)"
name: "dh_gtkmodules"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_gtkmodules/"
description: "dh_gtkmodules – create Gtk module files for Gtk modules"
---

<p>dh_gtkmodules – create Gtk module files for Gtk modules</p> <h2>SYNOPSIS</h2>
<pre><code>dh_gtkmodules [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_gtkmodules</b> is a debhelper program that handles correctly generating a dependency on the versionned Gtk+ module ABI and indexes for GdkPixbuf loaders and IM modules that it finds in the Gtk+ module directories.</p>
<p>This command automatically adds a &quot;&lt;package&gt;.loaders&quot; file to the current package with the package name or &quot;&lt;package&gt;.immodules&quot; if it finds any GdkPixbuf loaders or IM modules.</p>
<p>If this command finds the versionned standard module directory in the current package, it will generate a dependency on the earliest Gtk version that Gtk currently has compatibility for in ${misc:Depends} (&quot;binary version&quot;).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b></dt> 
<dd>Do not generate any dependencies in ${misc:Depends}.</dd>
</dl> <h2>SEE ALSO</h2>
<p>debhelper</p>
<p>This program relies on Debhelper, but is shipped with the Gtk development files.</p> <h2>AUTHOR</h2>
<p>Loic Minier &lt;lool@dooz.org&gt;</p>
