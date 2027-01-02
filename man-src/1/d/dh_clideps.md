---
title: "dh_clideps(1)"
name: "dh_clideps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_clideps/"
description: "dh_clideps – calculates CLI (.NET) dependencies"
---

<p>dh_clideps – calculates CLI (.NET) dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dh_clideps [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_clideps is a debhelper program that is responsible for generating the ${cli:Depends} substitutions and adding them to substvars files.</p>
<p>The program will look at .dll/.exe and .config files in your package, and will use the embedded dependency information to generate a dependency string on assembly and shared libs packages, including the setting of version ranges (as declared by the shlibs/clilibs files of the used packages). The dependency on a certain CLR (Common Language Runtime) version will be also added to the final variable.</p>
<p>Note: the dependencies on shared libraries may be not resolved correctly if there are no .config files associated with the the .exe/.dll file which refers to the particular shared library (by its SONAME).</p>
<p>If you use this program, your package should build-depend on cli-common-dev (&gt;= 0.4.0).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Attempt to predict and avoid duplicates that may appear if you package both, native shared libraries and DLL assemblies in one package. The list of possibly duplicating candidates is expected to be in the variable shlib:Depends from debian/package.substvars.</dd> 
<dt><b>-r</b></dt> 
<dd>Don't set a strong versioned dependency on mono-runtime or other CLR packages. This option can be used to specify a relaxed dependency on the VM/CLR by-hand in the control file, eg. &quot;mono-runtime | cli-runtime&quot;.</dd> 
<dt><b>-l</b>directory[:directory:directory:..]</dt> 
<dd>Before mondis is run, MONO_GAC_PREFIX and MONO_PATH are set to the specified directory (or directories -- separate with colons). This is useful for multi-binary packages where a library is built in one package and another package contains binaries linked against said library. Relative paths will be made absolute for the benefit of ikdasm. <p>Note that the directory given should be the complete or relative path to a directory that contains the library. See example below.</p> </dd> 
<dt><b>-X</b>path <b>--exclude=</b>path</dt> 
<dd>Paths to exclude from the .dll/.exe search. Assemblies in these paths or their subdirectories will not be searched for dependencies, and assemblies missing references will not cause dh_clideps to fail.</dd> 
<dt><b>--exclude-moduleref=</b>moduleref</dt> 
<dd>ModuleRef to exclude from dependency resolution. dh_clideps will not attempt to resolve dependencies of these ModuleRefs. In particular, dh_clideps will not fail if these modulerefs are unresolvable. <p>May be specified multiple times. Each time it excludes a new ModuleRef.</p> <p>ModuleRefs to be excluded can be optionally prefixed with &quot;i:&quot; to specify a case-insensitive match.</p> <p>If foo is excluded, both foo and foo.dll will be considered when matching the exclude.</p> </dd> 
<dt><b>internal-mono</b></dt> 
<dd>Uses the mono runtime in . (used for bootstrapping mono packages)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose that your source package produces libfoo1.0-cil and libbar1.0-cil binary packages. In your rules file, first run dh_makeclilibs, then dh_clideps: <br/> (MONO_GAC_PREFIX example) <br/> dh_makeclilibs -V <br/> dh_clideps -l debian/libfoo1.0-cil/usr:debian/libbar1.0-cil/usr or <br/> (MONO_PATH example) <br/> dh_clideps -l debian/foo-application/usr/lib/foo-application or <br/> (MONO_GAC_PREFIX example) <br/> dh_clideps -l debian/tmp/usr</p>
<p>Suppose your source package libquux1.0-cil also ships some examples in /usr/share, and you don't want to pull in those dependencies. <br/> dh_clideps -X/usr/share</p>
<p>Suppose your source package has a ModuleRef on libbaz but works correctly without it. Excluding this ModuleRef will prevent dh_clideps from adding a package dependency or failing if the libbaz dependency is unresolvable. <br/> dh_clideps --exclude-moduleref=libbaz</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of cli-common-dev.</p> <h2>AUTHOR</h2>
<p>Mirco Bauer &lt;meebey@meebey.net&gt;, Eduard Bloch &lt;blade@debian.org&gt;, partialy based on code from Brendan O'Dea &lt;bod@debian.org&gt; and Joey Hess &lt;joeyh@debian.org&gt;.</p>
