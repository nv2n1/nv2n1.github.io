---
title: "jh_compilefeatures(1)"
name: "jh_compilefeatures"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_compilefeatures/"
description: "jh_compilefeatures – Compiles eclipse features using pde-build."
---

<p>jh_compilefeatures – Compiles eclipse features using pde-build.</p> <h2>SYNOPSIS</h2>
<pre><code>jh_compilefeatures [debhelper options] [options] [--pde-build-dir=dir] [feature [...]]</code></pre><h2>DESCRIPTION</h2>
<p>jh_compilefeatures is a javahelper program that handles compiling features using pde-build. These features can be specified either in debian/eclipse.features or via command-line.</p>
<p>jh_compilefeatures uses debhelper behind the scenes and are therefore subject to the compat level (e.g. when parsing the eclipse.features file).</p>
<p>When specifying the dependencies for a feature, jh_compilefeatures will see if this feature has just been compiled and will use the dependency if it is among the results. This can be used together with debian/eclipse.features.</p>
<p>Dependencies are always resolved by first checking if it is a recently built feature and if not, then the system installed eclipse's dropins folders will be checked.</p>
<p>Currently jh_compilefeatures do not clean up between builds, which means the dependencies for previous builds are present for the current build. Nevertheless, do not rely on this, as this behavior is subject to change.</p>
<p>Note: jh_compilefeatures will <i>not</i> rearrange the build order for you in order to do this.</p>
<p>Note: that jh_compilefeatures will not error out if it cannot find a missing dependency. This is due to the underlying builder being unable to detect this.</p> <h2>FILES</h2>
<dl> 
<dt>debian/eclipse.features</dt> 
<dd>List the eclipse features to compile and their dependencies. The first item on the line is the feature to compile and the following items are considered dependencies. <p>A dependency can either be a dropins folder or a previous built feature. jh_compilefeatures will find it as long as it is installed in the system eclipse's dropins folder or it has just been compiled.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--pde-build-dir=</b><i>dir</i></dt> 
<dd>Specifies the directory from where pde-build is to be run. Defaults to &quot;debian/.eclipse_build&quot;.</dd> 
<dt><b>--feature-deps=</b><i>deps</i></dt> 
<dd>A space separated list of dependencies. These dependencies will be used to compile all features passed by command-line. Features read from debian/eclipse.features are unaffected by this.</dd> 
<dt><b>--build-opts=</b><i>args</i></dt> 
<dd>Pass args to the underlying builder. These options are passed to all features built. <p>This defaults to &quot;-DjavacTarget=1.5 -DjavacSource=1.5&quot; if not set. This can be disabled by passing the empty string.</p> </dd> 
<dt><b>--jvm-args=</b><i>args</i></dt> 
<dd>Pass args to the JVM. These options are passed to all features built.</dd> 
<dt><b>--orbit-dir=</b><i>dir</i></dt> 
<dd>Specifies where the Orbit dependencies can be found. This is only needed if the orbit dir is in an unusual location.</dd> 
<dt><b>--pde-build=</b><i>cmd</i></dt> 
<dd>Use a non-standard pde-build command to compile the features.</dd> 
<dt><b>--pde-args=args</b></dt> 
<dd>Passes args directly to pde-build. Note, jh_compilefeatures have specialised options for some of pde-build options and these should be used whenever possible. <p>These options are passed to all features built.</p> </dd> 
<dt><b>--ignore-java-home</b></dt> 
<dd>Skip the check of JAVA_HOME. Since the underlying builder uses ant (and therefore java), the build should ensure it always uses the expected java implementation. <p>Use this if you (for whatever reason) need to declare the specific java implementation without being able to use JAVA_HOME.</p> <p>Note: You still have to tell the underlying builder which java to use.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>A sample debian/eclipse.features</p>

<pre>  org.eclipse.tm.terminal emf
  org.eclipse.rse.sdk
</pre>
<p>org.eclipse.tm.terminal depends on &quot;emf&quot;, which is expected to be found in eclipse's dropins folder. org.eclipse.rse.sdk on the other hand has no dependencies beyond the eclipse platform.</p>
<p>If needed you can also specify a previously built feature as a dependency:</p>

<pre>  org.eclipse.some.feature
  org.eclipse.another.feature org.eclipse.some.feature rse
</pre>
<p>Here org.eclipse.another.feature depends org.eclipse.some.feature, which was just built and also rse, which is expected to be in system installed eclipse's dropins.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This tool is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
