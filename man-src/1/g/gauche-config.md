---

title: "gauche-config(1)"
name: "gauche-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gauche-config/"
description: "gauche-config – retrieve configuration parameters of Gauche"
---

<p>gauche-config – retrieve configuration parameters of Gauche</p> <h2>SYNOPSIS</h2>
<pre><code>gauche-config option</code></pre><h2>DESCRIPTION</h2>
<p><i>Gauche-config</i> displays various parameters specified at the configuration time of the Gauche Scheme implementation. It can be used in Makefile and other configuration scripts that uses Gauche.</p>
 <h2>OPTIONS</h2> <h3>General parameter</h3>
<dl> 
<dt><b>-V</b></dt> 
<dd>The current Gauche version.  </dd>
</dl> <h3>Parameters to compile applications using Gauche</h3>
<dl> 
<dt><b>-I</b></dt> 
<dd>Include path options required to compile programs using Gauche (Note: This doesn't work if Gauche installation directory path contains whitespaces. See --incdirs below.)</dd> 
<dt><b>-L</b></dt> 
<dd>Library path options required to link programs using Gauche (Note: This doesn't work if Gauche installation directory path contains whitespaces. See --archdirs below.)</dd> 
<dt><b>-l</b></dt> 
<dd>Link library options required to link programs using Gauche.</dd> 
<dt><b>--cc</b></dt> 
<dd>The name of the C compiler used to compile this Gauche.</dd> 
<dt><b>--cpp</b></dt> 
<dd>The command to run the C preprocessor.</dd> 
<dt><b>--ac</b></dt> 
<dd>The directory that contains Gauche-specific autoconf macros.</dd> 
<dt><b>--reconfigure</b></dt> 
<dd>The command line used to configure the current installation.</dd> 
<dt><b>--arch</b></dt> 
<dd>The autoconf-style architecture signature (cpu-vendor-kernel-os).</dd> 
<dt><b>--incdirs, --archdirs</b></dt> 
<dd>The list of directory names to be looked for include files and libraries, respectively. Each directory name may be quoted if it contains whitespaces, and separated by ':' on Unix platforms, or by ';' on Windows platforms.</dd> 
<dt><b>--local-incdir, --local-libdir</b></dt> 
<dd>These are '-I' and '-L' flags for additional local headers/libraries to search, given by '--with-local' configure flags. Note that those are also included in '-I', '-L', '--incdirs', and '--archdirs'.  </dd>
</dl> <h3>Parameters to install files</h3>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>The directory prefix set by configure.</dd> 
<dt><b>--sysincdir, --siteincdir, --pkgincdir</b></dt> 
<dd>Directories where system|site|package header files of extensions go.</dd> 
<dt><b>--syslibdir, --sitelibdir, --pkglibdir</b></dt> 
<dd>Directories where system|site|package scheme files go.</dd> 
<dt><b>--sysarchdir, --sitearchdir, --pkgarchdir</b></dt> 
<dd>Directories where system|site|package DSO files go.</dd> 
<dt><b>--mandir, --infodir</b></dt> 
<dd>Directories where gauche manpage and info docs are installed.  </dd>
</dl> <h3>Parameters to help building extensions</h3>
<dl> 
<dt><b>--object-suffix</b></dt> 
<dd>The extension of the compiled objects (e.g. 'o' or 'obj').</dd> 
<dt><b>--executable-suffix</b></dt> 
<dd>The extension of the executable including a period (empty on Unix systems,</dd> 
<dt><b>--so-suffix</b></dt> 
<dd>The extension for dynamically loadable (dlopen-able) modules (e.g. 'so').</dd> 
<dt><b>--so-cflags</b></dt> 
<dd>Additional CFLAGS to create dynamically loadable modules.</dd> 
<dt><b>--so-ldflags</b></dt> 
<dd>Additional LDFLAGS to create dynamically loadable modules.</dd> 
<dt><b>--so-libs</b></dt> 
<dd>Additional libraries required to create dynamically loadable modules.</dd> 
<dt><b>--dylib-suffix</b></dt> 
<dd>The extension for dynamically linked libraries (as opposed to dlopen()ed) Usually the same as --so-suffix, but OSX wants 'dylib'.</dd> 
<dt><b>--dylib-ldflags</b></dt> 
<dd>LDFLAGS to create dynamically linked libraries.</dd> 
<dt><b>--rpath-flag</b></dt> 
<dd>Compiler flag(s) to embed RPATH</dd> 
<dt><b>--default-cflags</b></dt> 
<dd>This is the CFLAGS used to compile Gauche, and to be used to compile extensions as well.</dd> 
<dt><b>--cppflags</b></dt> 
<dd>Compiler flag(s) passed to C preprocessor</dd> 
<dt><b>--static-libs</b></dt> 
<dd>List of library link flags ('-llib') required to link Gauche statically. Similar to '-l', but this includes the libraries that are used for extension modules, and also the static library itself, that is -lgauche-static-X.X.</dd> 
<dt><b>--libgauche-so</b></dt> 
<dd>The base name of dynamically linked libgauche.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Shiro Kawai (shiro @ acm . org)</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gosh/">gosh</a>(1), gauche-package(1)</p>
<p>Gauche Scheme script engine: <br/> https://practical-scheme.net/gauche/</p>
