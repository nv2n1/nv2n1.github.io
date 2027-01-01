---

title: "module_info(1)"
name: "module_info"
section: "1"
letter: "m"
url: "/docs/linux/man/1-module_info/"
description: "module_info – find information about modules"
---

<p>module_info – find information about modules</p> <h2>SYNOPSIS</h2>
<pre><code>  module_info [B&lt;-a&gt;] [B&lt;-s&gt;] [B&lt;-p&gt;] [B&lt;-m&gt;] MODULE|FILE...</code></pre><h2>DESCRIPTION</h2>
<p>List information about the arguments (either module names in the form &quot;Module::Name&quot; or paths in the form &quot;Foo/Bar.pm&quot; or &quot;foo/bar.pl&quot;).</p>
<p>By default only shows module name, version, directory, absolute path and a flag indicating if it is a core module. Additional information can be requested through command line switches.</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Show subroutines created by the module.</dd> 
<dt><b>-p</b></dt> 
<dd>Show packages created by the module.</dd> 
<dt><b>-m</b></dt> 
<dd>Show modules use()d by the module.</dd> 
<dt><b>-a</b></dt> 
<dd>Equivalent to &quot;-s -p -m&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mattia Barbon &lt;mbarbon@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Module::Info</p>
