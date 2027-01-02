---
title: "dose-eclipsecheck(1)"
name: "dose-eclipsecheck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dose-eclipsecheck/"
description: "distcheck – check installability of packages according to metadata"
---

<p>distcheck – check installability of packages according to metadata</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>distcheck</b> [option] ... <i>uri</i></dt> 
 
<dt><b>debcheck</b> [option] ... [<i>file</i>]</dt> 
 
<dt><b>rpmcheck</b> [option] ... [<i>file</i>]</dt> 
 
<dt><b>eclipsecheck</b> [option] ... [<i>file</i>]</dt> 

</dl><h2>DESCRIPTION</h2>
<p>distcheck determines, for a set of package control stanzas, called the repository, whether packages of the repository can be installed relative to the repository according to the inter-package relationsships expressed in the package control stanzas. The exact set of relevant control fields and their meaning depends on the type of the repository. The constraint solving algorithm is complete, that is it finds a solution whenever there exists one, even for multiple disjunctive dependencies and deep package conflicts. This problem is computationally infeasible in theory (that is, NP-complete), but can be solved very efficiently for package repositories that actually occur in practice.</p>
<p>Packages are split into foreground and background: only packages in the foreground are checked for installability, but dependencies may be satisfied by foreground packages and by background packages. By default, all packages are in the foreground.</p> <h2>Input Specification</h2>
<p>Currently supported input types are debian, rpm, and eclipse. The <b>distcheck</b> tool expects its input specifiations in the form <i>type://pathname</i> where <i>type</i> is one of <b>deb</b>, <b>synthesis</b>, <b>hdlist</b> or <b>eclipse</b>, and <i>pathname</i> is the pathname of a file containing the input. The package metadata found in that file must correspond to the <i>type</i> given in the URI.</p>
<p>When invoked as <i>type</i><b><i>check</i></b> then the type of input is assumed to be <i>type</i>, and repositories (in positional arguments or in the values of options <b>--fg</b> and <b>--bg</b>) are simply given in form of a pathname of a file containing the repository. If no positional argument is given then input is read from standard input. <b>distcheck</b> also accepts compressed files (.gz , .bz2) as positional arguments. Input read on standard input cannot be in compressed form.</p> <h2>Input Formats</h2> <h3>Debian</h3>
<p>The input file has to contain stanzas in the format of <b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5), separated by one blank line. For instance, the Packages files as found on a Debian mirror server, or in the directory <i>/var/lib/apt/lists/</i> of a Debian system, are suitable as input to <b>debcheck</b>. Installability of packages is analyzed according to their <b>Depends</b>, <b>Conflicts</b>, and <b>Provides</b> fields with their meaning as of Debian policy version 3.9.0. <b>Pre-depends</b> are treated like <b>Depends</b>, and <b>Breaks</b> are treated like <b>Conflicts</b>.</p>
<p>If the input contains several packages with the same values of name, version, and architecture than only the last of these is taken into account, and a warning is issued.</p>
<p>In the case of Debian, it is not possible to install at the same time two packages with the same name but different versions.</p> <h3>Rpm</h3>
<p>The input file can be either a <i>synthesis</i> file or a <i>hdlist</i> file. By default rpmcheck expects a synthesis file as input. To specify a hdlist file distcheck must be invoked with a file argument of the form hdlist://</p> <h3>Npm</h3>
<p>The input file is a 822 encoding of an npm repository.</p> <h3>Opam</h3>
<p>The input file is a 822 encoding of an opam repository.</p> <h3>Pef</h3>
<p>The input is a generic 822 file. Versions are compared by default using the debian comparing function, or if provided the function specified by <b>--compare</b></p> <h3>Eclipse</h3>
<p>The input is a 822 file containing the encoding of OSGi plugins content.xml files.</p> <h2>OPTIONS</h2> <h3>MISC OPTIONS</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show program version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display this list of options.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable info / warnings / debug messages. This option may be repeated up to three times in order to increase verbosity.</dd> 
<dt><b>--progress</b></dt> 
<dd>Show progress bars.</dd> 
<dt><b>--timers</b></dt> 
<dd>Show timing information.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print warning messages</dd>
</dl> <h3>DISTCHECK OPTIONS</h3>
<dl> 
<dt><b>-e</b>, <b>--explain</b></dt> 
<dd>Give explanations. If used together with <b>--failures</b> then the explanation consists of dependency chains leading to a conflict or a dependency on a missing package. If used together with <b>--successes</b> then the explanation consists of an installation set.</dd> 
<dt><b>-m</b>, <b>--explain-minimal</b></dt> 
<dd>For all packages <b>P</b> that are found installable, and when used in conjunction with <b>--successes</b>, prints a reduced installation set containing only those packages in the dependency cone of <b>P</b>. When used with Debian repositories, all essential packages and their dependencies that are not in the cone of <b>P</b> are omitted. When used in conjunction with <b>--failures</b>, and <b>--explain</b>, all dependencies chains are not printed.</dd> 
<dt><b>-c</b>, <b>--explain-condense</b></dt> 
<dd>Compress explanation graph</dd> 
<dt><b>-f</b>, <b>--failures</b></dt> 
<dd>List all packages that are found not to be installable.</dd> 
<dt><b>-s</b>, <b>--successes</b></dt> 
<dd>List all packages that are found to be installable. May be used together with <b>--failures</b>, in this case the value of the status field in the output allows one to distinguish installable from non-installable packages.</dd> 
<dt><b>--summary</b></dt> 
<dd>Gives a more detailed summary of the findings.</dd> 
<dt><b>--coinst</b> <i>package</i> [,<i>package</i>] ...</dt> 
<dd>Takes a comma-separated list of package names, each of them possibly with a version constraint, as argument. If this list consists of n expressions, then co-installability will be checked independently for each set of n packages where the i-th element of the set matches the i-th expression. The initial distinction between foreground and background is ignored. This option must not be combined with <b>--checkonly</b>. <p>Example: --coinst &quot;a (&gt;1), b&quot;</p> <p>If we have package a in versions 1, 2 and 3, and package b in versions 11 and 12, then this will check 4 pairs of packages for co-installability, namely (a=2,b=11), (a=2,b=12), (a=3,b=11) and (a=3,b=12).</p> </dd> 
<dt><b>--fields=</b><i>strlst</i></dt> 
<dd>Print additional fields if available</dd> 
<dt><b>--lowmem</b></dt> 
<dd>Serialise multiple distcheck runs to save memory. This might take more time.</dd>
</dl> <h3>INPUT OPTIONS</h3>
<dl> 
<dt><b>-t </b><i>input-spec</i></dt> 
<dd>Select the input type. Possible values are:</dd> 
<dt>.</dt> 
<dd><b>cudf</b> for cudf files</dd> 
<dt>.</dt> 
<dd><b>csw</b></dd> 
<dt>.</dt> 
<dd><b>opam</b></dd> 
<dt>.</dt> 
<dd><b>deb</b> for Debian binary package files, also known as Packages files. Possibly compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) or <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), depending on compile-time options for dose3.</dd> 
<dt>.</dt> 
<dd><b>debsrc</b> for Debian source package files, also knows as Sources files. Possibly compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) or <a href="/docs/linux/man/1-xz/">xz</a>(1), depending on compile-time options for dose3.</dd> 
<dt>.</dt> 
<dd><b>edsp</b> for apt-get External Dependency Solver Protocol</dd> 
<dt>.</dt> 
<dd><b>eclipse</b> for Eclipse (p2) package files</dd> 
<dt>.</dt> 
<dd><b>hdlist</b> for RPM hdlists</dd> 
<dt>.</dt> 
<dd><b>synthesis</b> for urpmi synthesis hdlists</dd> 
<dt>.</dt> 
<dd><b>pef</b></dd> 
<dt><b>--checkonly</b> <i>package</i> [,<i>package</i>] ...</dt> 
<dd>Takes a comma-separated list of package names, each of them possibly with a version constraint, as argument. The foreground is constituted of all packages that match any of the expressions, all other packages are pushed into the background. The initial distinction between foreground and background is ignored. This option must not be combined with <b>--coinst</b>. <p>Example: --checkonly &quot;libc6 , 2ping (= 1.2.3-1)&quot;</p> </dd> 
<dt><b>--latest</b> <i>n</i></dt> 
<dd>Consider only the latest -<i>n</i> most recent versions of each package, older versions of packages are ignored.</dd> 
<dt><b>--fg=</b><i>file</i></dt> 
<dd>Add packages in <i>file</i> to the foreground.</dd> 
<dt><b>--bg=</b><i>file</i></dt> 
<dd>Add packages in <i>file</i> to the background.</dd> 
<dt><b>--compare</b></dt> 
<dd>When specified with a <b>pef</b> file, select the comparison function used by the pef -&gt; cudf encoding. Possible values are <b>deb</b> (&lt;https://www.debian.org/doc/debian-policy/ch-controlfields.html#s-f-Version&gt;) , <b>semver</b> (&lt;http://semver.org/&gt;) , <b>npm</b> (&lt;https://docs.npmjs.com/misc/semver&gt;)</dd>
</dl> <h3>OUTPUT OPTIONS</h3>
<dl> 
<dt><b>-o, --outfile=</b> <i>file</i></dt> 
<dd>Send output to <i>file</i>.</dd> 
<dt><b>-d, --outdir=</b> <i>directory</i></dt> 
<dd>Set the output directory (default current directory).</dd> 
<dt><b>--dot</b></dt> 
<dd>Save the explanation graph (one for each package) in dot format.</dd>
</dl> <h3>DEBIAN SPECIFIC OPTIONS</h3>
<p>Multi-arch annotations are correctly considered by distcheck. Packages whose's architecture is neither the native architecture nor in the list of foreign architectures (see below) are ignored.</p>
<dl> 
<dt><b>--deb-native-arch=</b><i>name</i></dt> 
<dd>Specify the native architecture. The default behavior is to deduce the native architecture from the first package stanza in the input that has an architecture different from all.</dd> 
<dt><b>--deb-foreign-archs=</b><i>name</i> [,<i>name</i>] ...</dt> 
<dd>Specify a comma-separated list of foreign architectures. The default is an empty list of foreign architectures.</dd> 
<dt><b>--deb-ignore-essential</b></dt> 
<dd>Do not consider essential packages as part of the installation problem. By default all essential package are considered as part of the installation problem for all packages, that is a package is installable if and only if it is co-installable with all essential packages. This option allows the user to test the installability with no essential packages installed.</dd> 
<dt><b>--deb-builds-from</b></dt> 
<dd>Add builds-from relationship of binary packages on source packages as dependency. This allows one to create graphs for bootstrapping purposes.</dd>
</dl> <h2>EXIT CODES</h2>
<p>Exit codes 0-63 indicate a normal termination of the program, codes 64-127 indicate abnormal termination of the program (such as parse errors, I/O errors).</p>
<p>In case of normal program termination:</p>
<p>- exit code 0 indicates that all foreground packages are found installable;</p>
<p>- exit code 1 indicates that at least one foreground package is found uninstallable.</p> <h2>EXAMPLE</h2>
<p>Check which packages in a particular distribution are not installable and why:</p>

<pre> dose-distcheck -v -f -e \
 --bg deb:///var/lib/apt/lists/ftp.fr.debian.org_debian_dists_sid_main_binary-amd64_Packages\
 --bg deb:///var/lib/apt/lists/ftp.fr.debian.org_debian_dists_sid_non-free_binary-amd64_Packages\
 --fg deb:///var/lib/apt/lists/ftp.fr.debian.org_debian_dists_sid_contrib_binary-amd64_Packages
</pre>
<p>where Packages is the file pertaining to that distribution, as for instance found in the directory <b>/var/lib/apt/lists</b>.</p>
<p>Check which packages in contrib are not installable when dependencies may be satisfied from main:</p>

<pre>  debcheck --failures --bg=main_Packages contrib_Packages
</pre> <h2>NOTE</h2>
<p>Distcheck is a complete reimplementation of edos-debcheck, written for the EDOS project.</p> <h2>AUTHOR</h2>
<p>The first version of debcheck was written by Jerome Vouillon for the EDOS project. The current version has been rewritten on the basis of the dose3 library by Pietro Abate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5)</p>
<p>&lt;http://www.edos-project.org&gt; is the home page of the EDOS project.</p>
<p>&lt;http://www.mancoosi.org&gt; is the home page of the Mancoosi project.</p>
