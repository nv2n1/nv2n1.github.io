---
title: "apxs2(1)"
name: "apxs2"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apxs2/"
description: "apxs – APache eXtenSion tool"
---

<p>apxs – APache eXtenSion tool</p>
 <h2>SYNOPSIS</h2>
<p>apxs -g [ -S name=value ] -n modname</p><p>apxs -q [ -v ] [ -S name=value ] query ...</p><p>apxs -c [ -S name=value ] [ -o dsofile ] [ -I incdir ] [ -D name=value ] [ -L libdir ] [ -l libname ] [ -Wc,compiler-flags ] [ -Wl,linker-flags ] files ...</p><p>apxs -i [ -S name=value ] [ -n modname ] [ -a ] [ -A ] dso-file ...</p><p>apxs -e [ -S name=value ] [ -n modname ] [ -a ] [ -A ] dso-file ...</p><h2>SUMMARY</h2>
<p><b>apxs</b> is a tool for building and installing extension modules for the Apache HyperText Transfer Protocol (HTTP) server. This is achieved by building a dynamic shared object (DSO) from one or more source or object <i>files</i> which then can be loaded into the Apache server under runtime via the LoadModule directive from mod_so.</p>

<p>So to use this extension mechanism your platform has to support the DSO feature and your Apache <b>httpd</b> binary has to be built with the mod_so module. The <b>apxs</b> tool automatically complains if this is not the case. You can check this yourself by manually running the command</p>

<pre> 
$ httpd -l
 </pre>

<p>The module mod_so should be part of the displayed list. If these requirements are fulfilled you can easily extend your Apache server's functionality by installing your own modules with the DSO mechanism by the help of this <b>apxs</b> tool:</p>

<pre> 
$ apxs -i -a -c mod_foo.c
gcc -fpic -DSHARED_MODULE -I/path/to/apache/include -c mod_foo.c
ld -Bshareable -o mod_foo.so mod_foo.o
cp mod_foo.so /path/to/apache/modules/mod_foo.so
chmod 755 /path/to/apache/modules/mod_foo.so
[activating module `foo' in /path/to/apache/etc/httpd.conf]
$ apachectl restart
/path/to/apache/sbin/apachectl restart: httpd not running, trying to start
[Tue Mar 31 11:27:55 1998] [debug] mod_so.c(303): loaded module foo_module
/path/to/apache/sbin/apachectl restart: httpd started
$ _
 </pre>

<p>The arguments <i>files</i> can be any C source file (.c), a object file (.o) or even a library archive (.a). The <b>apxs</b> tool automatically recognizes these extensions and automatically used the C source files for compilation while just using the object and archive files for the linking phase. But when using such pre-compiled objects make sure they are compiled for position independent code (PIC) to be able to use them for a dynamically loaded shared object. For instance with GCC you always just have to use <b>-fpic</b>. For other C compilers consult its manual page or at watch for the flags <b>apxs</b> uses to compile the object files.</p>

<p>For more details about DSO support in Apache read the documentation of mod_so or perhaps even read the <b>src/modules/standard/mod_so.c</b> source file.</p>

 <h2>OPTIONS</h2> <h3>Common Options</h3>
<dl> 
<dt><b>-n </b><i>modname</i></dt> 
<dd>This explicitly sets the module name for the <b>-i</b> (install) and <b>-g</b> (template generation) option. Use this to explicitly specify the module name. For option <b>-g</b> this is required, for option <b>-i</b> the <b>apxs</b> tool tries to determine the name from the source or (as a fallback) at least by guessing it from the filename.  </dd>
</dl> <h3>Query Options</h3>
<dl> 
<dt><b>-q</b></dt> 
<dd>Performs a query for variables and environment settings used to build <b>httpd</b>. When invoked without <i>query</i> parameters, it prints all known variables and their values. The optional <b>-v</b> parameter formats the list output.</dd>
<dd>Use this to manually determine settings used to build the <b>httpd</b> that will load your module. For instance use INC=-I`apxs -q INCLUDEDIR` inside your own Makefiles if you need manual access to Apache's C header files.  </dd>
</dl> <h3>Configuration Options</h3>
<dl> 
<dt><b>-S </b><i>name</i>=<i>value</i></dt> 
<dd>This option changes the apxs settings described above.  </dd>
</dl> <h3>Template Generation Options</h3>
<dl> 
<dt><b>-g</b></dt> 
<dd>This generates a subdirectory <i>name</i> (see option <b>-n</b>) and there two files: A sample module source file named <b>mod_</b><i>name</i>.c which can be used as a template for creating your own modules or as a quick start for playing with the apxs mechanism. And a corresponding <b>Makefile</b> for even easier build and installing of this module.  </dd>
</dl> <h3>DSO Compilation Options</h3>
<dl> 
<dt><b>-c</b></dt> 
<dd>This indicates the compilation operation. It first compiles the C source files (.c) of <i>files</i> into corresponding object files (.o) and then builds a dynamically shared object in <i>dsofile</i> by linking these object files plus the remaining object files (.o and .a) of <i>files</i>. If no <b>-o</b> option is specified the output file is guessed from the first filename in <i>files</i> and thus usually defaults to <b>mod_</b><i>name</i>.so.</dd> 
<dt><b>-o </b><i>dsofile</i></dt> 
<dd>Explicitly specifies the filename of the created dynamically shared object. If not specified and the name cannot be guessed from the <i>files</i> list, the fallback name <b>mod_unknown.so</b> is used.</dd> 
<dt><b>-D </b><i>name</i>=<i>value</i></dt> 
<dd>This option is directly passed through to the compilation command(s). Use this to add your own defines to the build process.</dd> 
<dt><b>-I </b><i>incdir</i></dt> 
<dd>This option is directly passed through to the compilation command(s). Use this to add your own include directories to search to the build process.</dd> 
<dt><b>-L </b><i>libdir</i></dt> 
<dd>This option is directly passed through to the linker command. Use this to add your own library directories to search to the build process.</dd> 
<dt><b>-l </b><i>libname</i></dt> 
<dd>This option is directly passed through to the linker command. Use this to add your own libraries to search to the build process.</dd> 
<dt><b>-Wc,</b><i>compiler-flags</i></dt> 
<dd>This option passes <i>compiler-flags</i> as additional flags to the <b>libtool --mode=compile</b> command. Use this to add local compiler-specific options.</dd> 
<dt><b>-Wl,</b><i>linker-flags</i></dt> 
<dd>This option passes <i>linker-flags</i> as additional flags to the <b>libtool --mode=link</b> command. Use this to add local linker-specific options.</dd> 
<dt><b>-p</b></dt> 
<dd>This option causes apxs to link against the apr/apr-util libraries. This is useful when compiling helper programs that use the apr/apr-util libraries.  </dd>
</dl> <h3>DSO Installation and Configuration Options</h3>
<dl> 
<dt><b>-i</b></dt> 
<dd>This indicates the installation operation and installs one or more dynamically shared objects into the server's <i>modules</i> directory.</dd> 
<dt><b>-a</b></dt> 
<dd>This activates the module by automatically adding a corresponding LoadModule line to Apache's <b>httpd.conf</b> configuration file, or by enabling it if it already exists.</dd> 
<dt><b>-A</b></dt> 
<dd>Same as option <b>-a</b> but the created LoadModule directive is prefixed with a hash sign (<b>#</b>), <i>i.e.</i>, the module is just prepared for later activation but initially disabled.</dd> 
<dt><b>-e</b></dt> 
<dd>This indicates the editing operation, which can be used with the <b>-a</b> and <b>-A</b> options similarly to the <b>-i</b> operation to edit Apache's <b>httpd.conf</b> configuration file without attempting to install the module.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Assume you have an Apache module named <b>mod_foo.c</b> available which should extend Apache's server functionality. To accomplish this you first have to compile the C source into a shared object suitable for loading into the Apache server under runtime via the following command:</p>

<pre> 
$ apxs -c mod_foo.c
/path/to/libtool --mode=compile gcc ... -c mod_foo.c
/path/to/libtool --mode=link gcc ... -o mod_foo.la mod_foo.slo
$ _
 </pre>

<p>Then you have to update the Apache configuration by making sure a LoadModule directive is present to load this shared object. To simplify this step <b>apxs</b> provides an automatic way to install the shared object in its &quot;modules&quot; directory and updating the <b>httpd.conf</b> file accordingly. This can be achieved by running:</p>

<pre> 
$ apxs -i -a mod_foo.la
/path/to/instdso.sh mod_foo.la /path/to/apache/modules
/path/to/libtool --mode=install cp mod_foo.la /path/to/apache/modules
...
chmod 755 /path/to/apache/modules/mod_foo.so
[activating module `foo' in /path/to/apache/conf/httpd.conf]
$ _
 </pre>

<p>This way a line named</p>

<pre> 
LoadModule foo_module modules/mod_foo.so
 </pre>

<p>is added to the configuration file if still not present. If you want to have this disabled per default use the <b>-A</b> option, <i>i.e.</i></p>

<pre> 
$ apxs -i -A mod_foo.c
 </pre>

<p>For a quick test of the apxs mechanism you can create a sample Apache module template plus a corresponding Makefile via:</p>

<pre> 
$ apxs -g -n foo
Creating [DIR]  foo
Creating [FILE] foo/Makefile
Creating [FILE] foo/modules.mk
Creating [FILE] foo/mod_foo.c
Creating [FILE] foo/.deps
$ _
 </pre>

<p>Then you can immediately compile this sample module into a shared object and load it into the Apache server:</p>

<pre> 
$ cd foo
$ make all reload
apxs -c mod_foo.c
/path/to/libtool --mode=compile gcc ... -c mod_foo.c
/path/to/libtool --mode=link gcc ... -o mod_foo.la mod_foo.slo
apxs -i -a -n &quot;foo&quot; mod_foo.la
/path/to/instdso.sh mod_foo.la /path/to/apache/modules
/path/to/libtool --mode=install cp mod_foo.la /path/to/apache/modules
...
chmod 755 /path/to/apache/modules/mod_foo.so
[activating module `foo' in /path/to/apache/conf/httpd.conf]
apachectl restart
/path/to/apache/sbin/apachectl restart: httpd not running, trying to start
[Tue Mar 31 11:27:55 1998] [debug] mod_so.c(303): loaded module foo_module
/path/to/apache/sbin/apachectl restart: httpd started
$ _
 </pre>
