---
title: "dh_make(1)"
name: "dh_make"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_make/"
description: "dh_make – prepare upstream source for Debian packaging"
---

<p>dh_make – prepare upstream source for Debian packaging</p> <h2>SYNOPSIS</h2>
<pre><code>dh_make [option]...</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_make</b> is a tool that adds necessary files for making Debian source package from upstream source according to the requirements of the Debian Policy. <b>dh_make</b> must be invoked within a directory containing the source code, which must be named &lt;packagename&gt;-&lt;version&gt;. The &lt;packagename&gt; must be all lowercase, The &lt;packagename&gt; and &lt;version&gt; must be all lowercase, digits and dashes. The &lt;version&gt; can also contain digits, and the symbols plus, dot, tilde. The &lt;version&gt; must start with a digit. If the directory name does not conform to this scheme, you must rename it before using <b>dh_make.</b> Alternatively, you may be able to use the <b>--packagename</b> option to force the package name. <br/>
</p> <h3>PACKAGE CLASSES</h3>
<p>Classes can be set with the single direct options (such as --s for single) or with the -C,--packageclass option (-C=s for single).</p>
<dl> 
<dt><b>Single binary (s)</b></dt> 
<dd>The package will generate a single binary .deb package. It is the standard case, so if you don't know what to do, choose this.</dd> 
<dt><b>Arch-Independent (i)</b></dt> 
<dd>The package will generate a single package that is arch-independent.</dd> 
<dt><b>Library (l)</b></dt> 
<dd>The package will generate at least two binaries. One library package containing just the lib in <i>/usr/lib</i> and another *-dev_*.deb package containing documentation and C headers.</dd>
</dl> <h3>ACTIONS PERFORMED</h3>
<p>Unless <b>--native</b> was given, <b>dh_make</b> makes sure a original source archive (&lt;packagename&gt;_&lt;version&gt;.orig.tar.gz) exists. The archive can either end with .gz or one of the other supported compression extensions such as bz2 or lzma. If no such file exists, the file specified with <b>-f</b> is copied in place. If no <b>-f</b> is supplied either but <b>--createorig</b> is, the current directory is created into a new archive <i>../&lt;packagename&gt;-&lt;version&gt;.orig.tar.gz</i> The original archive is needed for other Debian tools to generate the diffs to the original sources required by the Debian packaging format. Unless there are reasons against it, this file should be the pristine upstream archive.</p>
<p>Then <b>dh_make</b> proceeds to generate a &quot;debian&quot; subdirectory and the necessary control files in the program source directory. Those control files are customized with the packagename and version extracted from the directory name.</p>
<p><b>dh_make</b> makes several attempts to obtain the username. It first checks for the environment variables <b>$DEBFULLNAME</b>, <b>$LOGNAME</b> is used to find a name in the <i>/etc/passwd</i> file, and through NIS, YP and LDAP.</p>
<p>The e-mail address can either be specified with the -fB--email option or <b>dh_make</b> will attempt to find it. It will first check the environment variables <b>$DEBEMAIL</b> and then <b>$EMAIL. If they are not set then</b> <b>dh_make</b> will search an available LDAP directory using <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1) using <b>$LOGNAME</b> as the uid to search under. Finally it will use <b>$LOGNAME</b> and <i>/etc/mailname</i> to generate an email address.</p>
<p><b>dh_make</b> will also generate example files that are also customized for the package generated. You can remove all files with *.ex if you wish. You can also delete the README.Debian file if you don't have anything to put in it. Renaming the example files to their name without the .ex at the end (and editing them if necessary) will activate that feature of debhelper.</p>
<p>If the <b>--templates</b> or <b>-o</b> (<b>--overlay</b>) option is used <b>dh_make</b> will apply a customizing template to the &quot;debian&quot; directory. See the templates described in the FILES section of this manpage for samples.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--copyright </b><i>license</i></dt> 
<dd>Use <i>license</i> type in copyright file. <i>license</i> can be apache, artistic, bsd, expat, gpl, gpl2, gpl3, isc, lgpl, lgpl2, lgpl3, or custom. If this field is not specified the copyright file has a space to fill in which sort of license is used. The field is case-insensitive so -c GPL works as well as -c gpl. gpl and lgpl will give you version 3 of the corresponding license, apache implies Apache v2.0. If you need a different version, change the license file afterwards or use the gpl2 and lgpl2 options. If you select custom here you will need to use the <b>--copyrightfile</b> option as well.</dd> 
<dt><b>--copyrightfile <i>filename</i></b></dt> 
<dd>When using the custom <b>--copyright</b> option this is the location of your custom copyright file. <b>dh_make</b> will process this file just like the standard copyright files. It is suggested you use one of the existing license files as a starting point.</dd> 
<dt><b>--createorig</b></dt> 
<dd>Create new archive <i>../&lt;packagename&gt;-&lt;version&gt;.orig.tar.gz</i> from the contents of the current directory. Can not be used together with <b>--native</b> nor <b>-f</b>.</dd> 
<dt><b>--docs</b></dt> 
<dd>Create a separate <i>PACKAGE-doc</i> binary package. All found documents in the source package will be installed here.</dd> 
<dt><b>-e</b>, <b>--email <i>address</i></b></dt> 
<dd>Use <i>address</i> as the e-mail address in the Maintainer: field of debian/control file.</dd> 
<dt><b>-n</b>, <b>--native</b></dt> 
<dd>Create a native Debian packages, i.e. do not generate a .orig archive, since it will be generated when building with dpkg-buildpackage. The version number will not have a Debian revision number (e.g. -1) appended to it.</dd> 
<dt><b>-f</b>, <b>--file <i>file</i></b></dt> 
<dd>Use <i>file</i> as the original source archive, and skip the copying of the current program tree to program.orig.</dd> 
<dt><b>-l</b>, <b>--library</b></dt> 
<dd>Automatically set the package class to Library, skipping the question.</dd> 
<dt><b>-s</b>, <b>--single</b></dt> 
<dd>Automatically set the package class to Single binary, skipping the question.</dd> 
<dt><b>-i</b>, <b>--indep</b></dt> 
<dd>Automatically set the package class to arch-independent binary, skipping the question.</dd> 
<dt><b>-a</b>, <b>--addmissing</b></dt> 
<dd>Adds missing example and control files on an existing debian source directory.</dd> 
<dt><b>-t</b>, <b>--templates <i>directory</i></b></dt> 
<dd>Applies the customizing templates in <i>directory</i> to the debian directory.</dd> 
<dt><b>-o</b>, <b>--overlay <i>directory</i></b></dt> 
<dd>Applies a customization template to an existing debian directory.</dd> 
<dt><b>-p</b>, <b>--packagename <i>name</i></b></dt> 
<dd>Force the package name to be <i>name</i>, good for packages with hyphens in their name or other strangeness. You can also make the parameter <i>name</i>_<i>version</i> which will set both the package name and version and bypass and directory checking.</dd> 
<dt><b>-d</b>, <b>--defaultless</b></dt> 
<dd>Skips applying the default templates to the target debian directory. Generally used in conjunction with either the <b>--overlay</b> or <b>--templates</b> options.</dd> 
<dt><b>--with-emacs</b></dt> 
<dd>Add files for emacsen.</dd> 
<dt><b>--python</b></dt> 
<dd>Set package class to Python to generate additional Python packaging specific definitions.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the name, version, available options and authors, and exit successfully.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the program name and version, and exit successfully.</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Automatic yes to prompts and run non-interactively. The package class needs to be set for <b>dh_make</b> to run fully automatically.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment settings are used by <b>dh_make</b>:</p>
<dl> 
<dt><b>DEBEMAIL</b></dt> 
<dd>Email address to use in control and changelog entries.</dd> 
<dt><b>DEBFULLNAME</b></dt> 
<dd>You full name, eg &quot;John Doe&quot; which will appear in the control and changelog entries.</dd> 
<dt><b>EMAIL</b></dt> 
<dd>Email address to use in control and changelog entries, only used if <b>DEBEMAIL</b> is no set.</dd> 
<dt><b>LOGNAME</b></dt> 
<dd>Default username used for looking up email and full name in other directories.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/debhelper/dh_make</i></dt> 
<dd>Directory that contains all the template files, separated in six directories:</dd> 
<dt><i>debian/</i></dt> 
<dd>with files for all package classes,</dd> 
<dt><i>debians/</i></dt> 
<dd>with files specific to the Single binary class,</dd> 
<dt><i>debianl/</i></dt> 
<dd>with files specific to the Library class, and finally,</dd> 
<dt><i>native/</i></dt> 
<dd>with files specific to the native Debian packages.</dd> 
<dt><i>licenses/</i></dt> 
<dd>template files for the more common licenses used in Debian packages</dd>
</dl> <h2>EXAMPLES</h2>
<p>To get <b>dh_make</b> to use the defaults and ask you various questions about the package <br/>
</p>
<pre>dh_make
</pre><p>Create your single class package using the with the GPL license: <br/>
</p>
<pre>dh_make -s -c gpl
</pre><p>A more involved example where you set your name in the environment, contact email and license in the options and specify the upstream file: <br/>
</p>
<pre>DEBFULLNAME=&quot;John Doe&quot;
dh_make --email contact@example.com --copyright=bsd \
 --file ../foo.tar.gz
</pre><h2>BUGS</h2>
<p><b>dh_make</b> may not detect your username and email address correctly when using sudo.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>make-kpkg</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p>
<p>You may also want to read the Debian Policy (in <i>/usr/share/doc/debian-policy</i>) and the New Maintainers' Guide (in <i>/usr/share/doc/maint-guide</i>).</p>
