---

title: "ghc-pkg(1)"
name: "ghc-pkg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghc-pkg/"
description: "ghc-pkg – GHC Haskell Cabal package manager"
---

<p>ghc-pkg – GHC Haskell Cabal package manager</p> <h2>SYNOPSIS</h2>
<pre><code>ghc-pkg action [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>A package is a library of Haskell modules known to the compiler. The <b>ghc-pkg</b> tool allows adding or removing them from a package database. By default, the system-wide package database is modified, but alternatively the user's local package database or another specified file can be used.</p>
<p>To make a package available for <b>ghc</b>, <b>ghc-pkg</b> can be used to register it. Unregistering it removes it from the database. Also, packages can be hidden, to make <b>ghc</b> ignore the package by default, without uninstalling it. Exposing a package makes a hidden package available. Additionally, <b>ghc-pkg</b> has various commands to query the package database.</p>
<p>Where a package name is required, the package can be named in full including the version number (e.g. <b>network-1.0</b>), or without the version number. Naming a package without the version number matches all versions of the package; the specified action will be applied to all the matching packages. A package specifier that matches all version of the package can also be written <b>pkg-*</b>, to make it clearer that multiple packages are being matched.</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>register</b> <i>filename</i>|<b>-</b></dt> 
<dd>Register the package using the specified installed package description.</dd> 
<dt><b>update</b> <i>filename</i>|<b>-</b></dt> 
<dd>Register the package, overwriting any other package with the same name.</dd> 
<dt><b>unregister</b> <i>pkg-id</i></dt> 
<dd>Unregister the specified package.</dd> 
<dt><b>expose</b> <i>pkg-id</i></dt> 
<dd>Expose the specified package.</dd> 
<dt><b>hide</b> <i>pkg-id</i></dt> 
<dd>Hide the specified package</dd> 
<dt><b>list</b> [<i>pkg</i>]...<i></i></dt> 
<dd>List registered packages in the global database, and also the user database if <b>--user</b> is given. If a package name is given all the registered versions will be listed in ascending order. Accepts the <b>--simple-output</b> flag.</dd> 
<dt><b>dot</b></dt> 
<dd>Generate a graph of the package dependencies in a form suitable for input for the graphviz tools. For example, to generate a PDF of the dependency graph: <br/> <b> dot tred dot -Tpdf &gt;pkgs.pdf</b></dd> 
<dt><b>find-module</b> <i>module</i></dt> 
<dd>List registered packages exposing module <i>module</i> in the global database, and also the user database if <b>--user</b> is given. All the registered versions will be listed in ascending order. Accepts the <b>--simple-output</b> flag.</dd> 
<dt><b>latest</b> <i>pkg-id</i></dt> 
<dd>Prints the highest registered version of a package.</dd> 
<dt><b>check</b></dt> 
<dd>Check the consistency of package dependencies and list broken packages. Accepts the <b>--simple-output</b> flag.</dd> 
<dt><b>describe</b> <i>pkg</i></dt> 
<dd>Give the registered description for the specified package. The description is returned in precisely the syntax required by ghc-pkg register.</dd> 
<dt><b>field</b> <i>pkg field</i></dt> 
<dd>Extract the specified field of the package description for the specified package. Accepts comma-separated multiple fields.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the registered description for every package. This is like <b>ghc-pkg describe '*'</b>, expect that it is intended to be used by tools that parse the results, rather than humans.</dd> 
<dt><b>recache</b></dt> 
<dd>Regenerate the package database cache. This command should only be necessary if you added a package to the database by dropping a file into the database directory manually. By default, the global DB is recached; to recache a different DB use <b>--user</b> or <b>--package-conf</b> as appropriate.</dd>
</dl> <h2>OPTIONS</h2>
<p>When asked to modify a database (<b>register</b>, <b>unregister</b>, <b>update</b>, <b>hide</b>, <b>expose</b>, and also <b>check</b>), <b>ghc-pkg</b> modifies the global database by default. Specifying <b>--user</b> causes it to act on the user database, or <b>--package-conf</b> can be used to act on another database entirely. When multiple of these options are given, the rightmost one is used as the database to act upon.</p>
<p>Commands that query the package database (<b>list</b>, <b>latest</b>, <b>describe</b>, <b>field</b>) operate on the list of databases specified by the flags <b>--user</b>, <b>--global</b>, and <b>--package-conf</b>. If none of these flags are given, the default is <b>--global --user</b>.</p>
<dl> 
<dt><b>--user</b></dt> 
<dd>Use the current user's package database.</dd> 
<dt><b>--global</b></dt> 
<dd>Use the global package database.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--package-conf=</b><i>FILE</i><b></b></dt> 
<dd>Use the specified package config file.</dd> 
<dt><b>--global-conf=</b><i>FILE</i></dt> 
<dd>Location of the global package config.</dd> 
<dt><b>--force</b></dt> 
<dd>Ignore missing dependencies, directories, and libraries.</dd> 
<dt><b>--force-files</b></dt> 
<dd>Ignore missing directories and libraries only.</dd> 
<dt><b>-g</b>, <b>--auto-ghc-libs</b></dt> 
<dd>Automatically build libs for GHCi (with register).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>--simple-output</b></dt> 
<dd>Print output in easy-to-parse format for some commands.</dd> 
<dt><b>--names-only</b></dt> 
<dd>Only print package names, not versions; can only be used with <b>list --simple-output</b>.</dd> 
<dt><b>--ignore-case</b></dt> 
<dd>Ignore case for substring matching.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>GHC_PACKAGE_PATH</b></dt> 
<dd>The <b>GHC_PACKAGE_PATH</b> environment variable may be set to a <b>:</b>-separated list of files containing package databases. This list of package databases is used by <b>ghc</b> and <b>ghc-pkg</b>, with earlier databases in the list overriding later ones. This order was chosen to match the behaviour of the <b>PATH</b> environment variable; think of it as a list of package databases that are searched left-to-right for packages. <p>If <b>GHC_PACKAGE_PATH</b> ends in a separator, then the default user and system package databases are appended, in that order. e.g. to augment the usual set of packages with a database of your own, you could say:</p> <p><b> export GHC_PACKAGE_PATH=$HOME/.my-ghc-packages.conf:</b></p> <p>To check whether your <b>GHC_PACKAGE_PATH</b> setting is doing the right thing, <b>ghc-pkg list</b> will list all the databases in use, in the reverse order they are searched.</p> </dd>
</dl> <h2>FILES</h2>
<p>Both of these locations are changed for Debian. Upstream still keeps these under <i>/usr</i>. Some programs may refer to that, but look in <i>/var</i> instead.</p>
<dl> 
<dt><i>/var/lib/ghc/package.conf</i></dt> 
<dd>Global package.conf file.</dd> 
<dt><i>/var/lib/ghc/package.conf.d/</i></dt> 
<dd>Directory for library specific package.conf files. These are added to the global registry.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ghc/">ghc</a></b>(1), <b><a href="/docs/linux/man/1-runghc/">runghc</a></b>(1), <b><a href="/docs/linux/man/1-hugs/">hugs</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Kari Pahula &lt;kaol@debian.org&gt;, for the Debian project (and may be used by others).</p>
