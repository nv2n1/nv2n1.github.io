---

title: "pkgdata(1)"
name: "pkgdata"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgdata/"
description: "pkgdata – package data for use by ICU"
---

<p><b>pkgdata</b> - package data for use by ICU</p> <h2>SYNOPSIS</h2>
<pre><code>pkgdata [ -h, -?, --help ] [ -v, --verbose ] [ -c, --copyright | -C, --comment comment ] [ -m, --mode mode ] -p, --name name -O, --bldopt options [ -e, --entrypoint name ] [ -r, --revision version ] [ -F, --rebuild ] [ -I, --install ] [ -s, --sourcedir source ] [ -d, --destdir destination ] [ -T, --tempdir directory ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgdata</b> takes a set of data files and packages them for use by ICU or applications that use ICU. The typical reason to package files using <b>pkgdata</b> is to make their distribution easier and their loading by ICU faster and less consuming of limited system resources such as file descriptors. Packaged data also allow applications to be distributed with fewer resource files, or even with none at all if they link against the packaged data directly.</p>
<p><b>pkgdata</b> supports a few different methods of packaging data that serve different purposes.</p>
<p>The default packaging <i>mode</i> is <b>common</b>, or <b>archive</b>. In this mode, the different data files are bundled together as an architecture-dependent file that can later be memory mapped for use by ICU. Data packaged using this mode will be looked up under the ICU data directory. Such packaging is easy to use for applications resource bundles, for example, as long as the application can install the packaged file in the ICU data directory.</p>
<p>Another packaging mode is the <b>dll</b>, or <b>library</b>, mode, where the data files are compiled into a shared library. ICU used to be able to dynamically load these shared libraries, but as of ICU 2.0, such support has been removed. This mode is still useful for two main purposes: to build ICU itself, as the ICU data is packaged as a shared library by default; and to build resource bundles that are linked to the application that uses them. Such resource bundles can then be placed anywhere where the system's dynamic linker will be looking for shared libraries, instead of being forced to live inside the ICU data directory.</p>
<p>The <b>static</b> packaging mode is similar to the shared library one except that it produces a static library.</p>
<p>Finally, <b>pkgdata</b> supports a <b>files</b> mode which simply copies the data files instead of packaging them as a single file or library. This mode is mainly intended to provide support for building ICU before it is packaged as separate small packages for distribution with operating systems such as Debian GNU/Linux for example. Please refer to the packaging documentation in the ICU source distribution for further information on the use of this mode.</p>
<p><b>pkgdata</b> builds, packages, installs, or cleans the appropriate data based on the options given without the need to call GNU <b>make</b> anymore.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Include a copyright notice in the binary data.</dd> 
<dt><b>-C<b>, </b><b>--comment</b></b><i><b> comment</b></i></dt> 
<dd>Includes the specified <i>comment</i> in the resulting data instead of the ICU copyright notice.</dd> 
<dt><b>-m<b>, </b><b>--mode</b></b><i><b> mode</b></i></dt> 
<dd>Set the packaging <i>mode</i> to be used by <b>pkgdata</b>. The different modes and their meaning are explained in the <b>DESCRIPTION</b> section above. The valid mode names are <b>common</b> (or <b>archive</b>), <b>dll</b> (or <b>library</b>), and <b>files</b>.</dd> 
<dt><b>-O<b>, </b><b>--bldopt</b></b><i><b> options</b></i></dt> 
<dd>Specify options for the builder. The builder is used internally by <b>pkgdata</b> to generate the correct packaged file. Such options include, but are not limited to, setting variables used by <b><a href="/docs/linux/man/1-make/">make</a></b>(1) during the build of the packaged file. Note: If <b>icu-config</b> is available, then this option is not needed.</dd> 
<dt><b>-p<b>, </b><b>--name</b></b><i><b> name</b></i></dt> 
<dd>Set the packaged file name to <i>name</i>. This name is also used as the default entry point name after having been turned into a valid C identifier.</dd> 
<dt><b>-e<b>, </b><b>--entrypoint</b></b><i><b> name</b></i></dt> 
<dd>Set the data entry point (used for linking against the data in a shared library form) to <i>name</i>. The default entry point name is the name set by the <b>-n<b>, </b><b>--name</b></b> <b>option.</b></dd> 
<dt><b>-r<b>, </b><b>--revision</b></b><i><b> version</b></i></dt> 
<dd>Enable versioning of the shared library produced in <b>dll</b>, or <b>library</b>, mode. The version number has the format <i>major<b>.</b><i>minor</i><b>.</b><i>patchlevel</i></i> <i>and all parts except for</i> <i>major</i> are optional. If only <i>major</i> is supplied then the version is assumed to be <i>major</i>.0 for versioning purposes.</dd> 
<dt><b>-F<i>, </i><b>--rebuild</b></b></dt> 
<dd>Force the rebuilding of all data and their repackaging.</dd> 
<dt><b>-I<b>, </b><b>--install</b></b></dt> 
<dd>Install the packaged file (or all the files in the <b>files</b> mode). If the variable <b>DESTDIR</b> is set it will be used for installation.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is the current directory.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is the current directory.</dd> 
<dt><b>-T<b>, </b><b>--tempdir</b></b><i><b> directory</b></i></dt> 
<dd>Set the directory used to generate temporary files to <i>directory</i>. The default temporary directory is the same as the destination directory as set by the <b>-d<b>, </b><b>--destdir</b></b> <b>option.</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Steven Loomis <br/> Yves Arrouye</p> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2009 IBM, Inc. and others.</p>
