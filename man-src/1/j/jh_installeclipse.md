---
title: "jh_installeclipse(1)"
name: "jh_installeclipse"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_installeclipse/"
description: "jh_installeclipse – Installs eclipse features built by pde-build into package build directories"
---

<p>jh_installeclipse – Installs eclipse features built by pde-build into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>jh_installeclipse [debhelper options] [--install-name=name] [--pde-build-dir=dir] [feature [...]]</code></pre><h2>DESCRIPTION</h2>
<p>jh_installeclipse is a javahelper program that handles installing eclipse features built by pde-build into package build directories. These features can be specified either in the package's eh-install file or via command-line.</p>
<p>jh_installeclipse uses debhelper behind the scenes and are therefore subject to the compat level (e.g. when parsing eh-install files).</p>
<p>jh_installeclipse will replace all the embedded orbit depends imported by jh_generateorbitdeps with symlinks post install. The symlinked jar files will also be used to populate ${orbit:Depends} variable.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.eh-install</dt> 
<dd>List the eclipse features to install into each package and optionally under which name. The format is a set of lines, where each line lists a file or files to install, and at the end of the line tells the name it should be installed under. You may use wildcards in the names of the files to install. <p>If name is not present, eh_install will either use the install name given on the command line or attempt to guess it from the package name. It is perfectly legal for two or more features to be installed under the same name.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--install-name=</b><i>name</i></dt> 
<dd>Specifies the name to install under if it is not given in the file. It is perfectly legal to install more than one feature under the same name.</dd> 
<dt><b>--pde-build-dir=</b><i>dir</i></dt> 
<dd>Specifies the directory from where pde-build was run. Defaults to &quot;debian/.eclipse_build&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Suppose your package builds org.eclipse.emf and org.eclipse.xsd and you want to put org.eclipse.emf into eclipse-emf and org.eclipse.xsd into eclipse-xsd. Then make debian/eclipse-emf.eh-install contain:</p>

<pre>  org.eclipse.emf
</pre>
<p>and debian/eclipse-xsd.eh-install contain:</p>

<pre>  org.eclipse.xsd
</pre>
<p>jh_installeclipse will then install org.eclipse.emf into usr/share/eclipse/dropins/emf/ and xsd into usr/share/eclipse/dropins/xsd/.</p>
<p>In case your package is not called eclipse-<i>name</i>, or you want to install two different features into the same package, you will have to provide a name. Suppose you wanted to install both eclipse above into a single package called foo, then debian/foo.eh-install should contain:</p>

<pre>  org.eclipse.emf emf
  org.eclipse.xsf xsd
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This tool is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
