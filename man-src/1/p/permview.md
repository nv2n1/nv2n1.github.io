---

title: "permview(1)"
name: "permview"
section: "1"
letter: "p"
url: "/docs/linux/man/1-permview/"
description: "permview – Viewer for declarative security permission sets inside assemblies."
---

<p>permview – Viewer for declarative security permission sets inside assemblies.</p> <h2>SYNOPSIS</h2>
<pre><code>permview [options] assembly</code></pre><h2>DESCRIPTION</h2>
<p>This tools allow to list the declarative security attributes present in an assembly. The security attributes are either found on the assembly level, on the classes and the methods. This tool is useful to diagnose why an assembly won't load or why some class/method throws SecurityException.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-output filename</i></dt> 
<dd>Output all declarative security attributes related informations into the specified file.</dd> 
<dt><i>-xml | --xml | /XML</i></dt> 
<dd>Output all declarative security attributes in an XML format.</dd> 
<dt><i>-decl | --decl | /DECL</i></dt> 
<dd>Show declarative security attributes on classes and methods. The default, without the <b>-decl</b> option, is to show only the assembly level permission sets.</dd> 
<dt><i>-? | /? | -h[elp] | /h[elp]</i></dt> 
<dd>Display help informations about the permview tool.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><i>permview mscorlib.dll</i></dt> 
<dd>This will show the minimum, optional and refused permissions sets (i.e. the assembly level security actions) that are compiled inside the mscorlib assembly.</dd> 
<dt><i>permview -decl permview.exe</i></dt> 
<dd>This will show all (assembly, class or method level) declarative security attributes present in the permview.exe assembly.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Sebastien Pouliot</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2005 Novell, Inc (http://www.novell.com)</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com for details</p>
