---
title: "Paranoid::Module(3)"
name: "paranoid-module"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-module/"
description: "Paranoid::Module – Paranoid Module Loading Routines"
---

<p>Paranoid::Module -- Paranoid Module Loading Routines</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Module.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Module;
  $rv = loadModule($module, qw(:all));</code></pre><h2>DESCRIPTION</h2>
<p>This provides a single function that allows you to do dynamic loading of modules at runtime, along with importation of the exported symbol table. Specific functions and/or tag sets can be declared, just as you would in a normal <b>use</b> or <b>import</b> statement.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    loadModule
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>loadModule</h3>
<pre>  $rv = loadModule($module, qw(:all));
</pre>
<p>Accepts a module name and an optional list of arguments to use with the import function. Returns a true or false depending whether the require was successful.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>The <b>loadModule</b> cannot be used to require external files, it can only be used to load modules in the existing library path. In addition, while we track what symbol sets (if any) were imported to the caller's name space the return value doesn't reflect the value of the <b>import</b> method. This is intentional because not every module out there offers a properly coded <b>import</b> function or inherits it from <b><a href="/docs/linux/man/3-exporter/">Exporter</a></b>(3)). The return value from <b>import</b> is ignored.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
