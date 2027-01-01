---

title: "gnulib-tool(1)"
name: "gnulib-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnulib-tool/"
description: "gnulib-tool – program for authors or maintainers which want to import modules from gnulib into their packages."
---

<p>gnulib-tool – program for authors or maintainers which want to import modules from gnulib into their packages.</p>
 <h2>SYNOPSIS</h2>
<p>gnulib-tool --list</p><p>gnulib-tool --import [module1 ... moduleN]</p><p>gnulib-tool --update</p><p>gnulib-tool --create-testdir --dir=directory module1 ... moduleN</p><p>gnulib-tool --create-megatestdir --dir=directory [module1 ... moduleN]</p><p>gnulib-tool --test --dir=directory module1 ... moduleN</p><p>gnulib-tool --megatest --dir=directory [module1 ... moduleN]</p><p>gnulib-tool --extract-description module</p><p>gnulib-tool --extract-filelist module</p><p>gnulib-tool --extract-dependencies module</p><p>gnulib-tool --extract-autoconf-snippet module</p><p>gnulib-tool --extract-automake-snippet module</p><p>gnulib-tool --extract-include-directive module</p><p>gnulib-tool --extract-license module</p><p>gnulib-tool --extract-maintainer module</p><p>gnulib-tool --extract-tests-module module</p><h2>DESCRIPTION</h2>
<p>The GNU portability library is a macro system and C declarations and definitions for commonly-used API elements and abstracted system behaviors. It can be used to improve portability and other functionality in your programs.</p> <h2>OPTIONS</h2>
<p>Operation modes:</p>
<dl> 
<dt><b>--list</b></dt> 
<dd>print the available module names.</dd> 
<dt><b>--import</b></dt> 
<dd>import the given modules into the current package; if no modules are specified, update the current package from the current gnulib.</dd> 
<dt><b>--update</b></dt> 
<dd>update the current package, restore files omitted from CVS.</dd> 
<dt><b>--create-testdir</b></dt> 
<dd>create a scratch package with the given modules.</dd> 
<dt><b>--create-megatestdir</b></dt> 
<dd>create a mega scratch package with the given modules one by one and all together.</dd> 
<dt><b>--test</b></dt> 
<dd>test the combination of the given modules (recommended to use CC=&quot;gcc -Wall&quot; here).</dd> 
<dt><b>--megatest</b></dt> 
<dd>test the given modules one by one and all together (recommended to use CC=&quot;gcc -Wall&quot; here).</dd> 
<dt><b>--extract-description</b></dt> 
<dd>extract the description.</dd> 
<dt><b>--extract-filelist</b></dt> 
<dd>extract the list of files.</dd> 
<dt><b>--extract-dependencies</b></dt> 
<dd>extract the dependencies.</dd> 
<dt><b>--extract-autoconf-snippet</b></dt> 
<dd>extract the snippet for configure.ac.</dd> 
<dt><b>--extract-automake-snippet</b></dt> 
<dd>extract the snippet for lib/Makefile.am.</dd> 
<dt><b>--extract-include-directive</b></dt> 
<dd>extract the #include directive.</dd> 
<dt><b>--extract-license</b></dt> 
<dd>report the license terms of the source files under lib/.</dd> 
<dt><b>--extract-maintainer</b></dt> 
<dd>report the maintainer(s) inside gnulib.</dd> 
<dt><b>--extract-tests-module</b></dt> 
<dd>report the unit test module, if it exists.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt><b>--dir=DIRECTORY</b></dt> 
<dd>specify the target directory. For --import, this specifies where your configure.ac can be found. Defaults to current directory.</dd> 
<dt><b>--lib=LIBRARY</b></dt> 
<dd>Specify the library name. Defaults to 'libgnu'.</dd> 
<dt><b>--source-base=DIRECTORY</b></dt> 
<dd>Directory relative --dir where source code is placed (default &quot;lib&quot;), for --import.</dd> 
<dt><b>--m4-base=DIRECTORY</b></dt> 
<dd>Directory relative --dir where *.m4 macros are placed (default &quot;m4&quot;), for --import.</dd> 
<dt><b>--tests-base=DIRECTORY</b></dt> 
<dd>Directory relative --dir where unit tests are placed (default &quot;tests&quot;), for --import.</dd> 
<dt><b>--aux-dir=DIRECTORY</b></dt> 
<dd>Directory relative --dir where auxiliary build tools are placed (default &quot;build-aux&quot;).</dd> 
<dt><b>--with-tests</b></dt> 
<dd>Include unit tests for the included modules.</dd> 
<dt><b>--avoid=MODULE</b></dt> 
<dd>Avoid including the given MODULE. Useful if you have code that provides equivalent functionality. This option can be repeated.</dd> 
<dt><b>--lgpl</b></dt> 
<dd>Abort if modules aren't available under the LGPL. Also modify license template from GPL to LGPL.</dd> 
<dt><b>--libtool</b></dt> 
<dd>Use libtool rules, for --import.</dd> 
<dt><b>--macro-prefix=PREFIX</b></dt> 
<dd>Specify the prefix of the macros 'gl_EARLY' and 'gl_INIT'. Default is 'gl'.</dd> 
<dt><b>--no-changelog</b></dt> 
<dd>don't update or create ChangeLog files.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>For --import, only print what would have been done.</dd> 
<dt><b>-s, --symbolic, --symlink</b></dt> 
<dd>Make symbolic links instead of copying files.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.  </dd>
</dl> <h2>BUGS</h2>
<p>Report bugs to &lt;bug-gnulib@gnu.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-check-module/">check-module</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p>gnulib was written by the Free Software Foundation and others (sources of various origins).</p>
<p>This manual page was written by Daniel Baumann &lt;daniel@debian.org&gt;, for the Debian project (but may be used by others).</p>
