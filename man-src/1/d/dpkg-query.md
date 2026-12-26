---

title: "dpkg-query(1)"
name: "dpkg-query"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-query/"
description: "dpkg-query – a tool to query the dpkg database"
---

<p>dpkg-query – a tool to query the dpkg database</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-query [option...] command</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-query</b> is a tool to show information about packages listed in the <b>dpkg</b> database.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>-l</b>, <b>--list</b> [<i>package-name-pattern</i>...]</dt> 
<dd>List all known packages matching one or more patterns, regardless of their status, which includes any real or virtual package referenced in any dependency relationship field (such as <b>Breaks</b>, <b>Enhances</b>, etc.). If no <i>package-name-pattern</i> is given, list all packages in <i>/var/lib/dpkg/status</i>, excluding the ones marked as not-installed (i.e. those which have been previously purged). Normal shell wildcard characters are allowed in <i>package-name-pattern</i>. Please note you will probably have to quote <i>package-name-pattern</i> to prevent the shell from performing filename expansion. For example this will list all package names starting with “libc6”:</dd>
</dl> 
<pre> dpkg-query -l 'libc6*'
</pre> <p>The first three columns of the output show the desired action, the package status, and errors, in that order.</p>
<p>Desired action:</p>
<dl> 
<dt>u = Unknown</dt> 
 
<dt>i = Install</dt> 
 
<dt>h = Hold</dt> 
 
<dt>r = Remove</dt> 
 
<dt>p = Purge</dt> 

</dl> <p>Package status:</p>
<dl> 
<dt>n = Not-installed</dt> 
 
<dt>c = Config-files</dt> 
 
<dt>H = Half-installed</dt> 
 
<dt>U = Unpacked</dt> 
 
<dt>F = Half-configured</dt> 
 
<dt>W = Triggers-awaiting</dt> 
 
<dt>t = Triggers-pending</dt> 
 
<dt>i = Installed</dt> 

</dl> <p>Error flags:</p>
<dl> 
<dt>&lt;empty&gt; = (none)</dt> 
 
<dt>R = Reinst-required</dt> 

</dl> <p>An uppercase status or error letter indicates the package is likely to cause severe problems. Please refer to <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) for information about the above states and flags.</p>
<p>The output format of this option is not configurable, but varies automatically to fit the terminal width. It is intended for human readers, and is not easily machine-readable. See <b>-W</b> (<b>--show</b>) and <b>--showformat</b> for a way to configure the output format.</p> <dl> 
<dt><b>-W</b>, <b>--show</b> [<i>package-name-pattern</i>...]</dt> 
<dd>Just like the <b>--list</b> option this will list all packages matching the given patterns. However the output can be customized using the <b>--showformat</b> option. <p>The default output format gives one line per matching package, each line consisting of the package name and its installed version, separated by a tab. The package name will be architecture qualified for packages with a <b>Multi-Arch</b> field with the value <b>same</b> or with a foreign architecture, which is an architecture that is neither the native one nor <b>all</b>.</p> </dd> 
<dt><b>-s</b>, <b>--status</b> [<i>package-name</i>...]</dt> 
<dd>Report status of specified packages. This just displays the entry in the installed package status database. If no <i>package-name</i> is specified it will display all package entries in the status database (since dpkg 1.19.1). When multiple <i>package-name</i> entries are listed, the requested status entries are separated by an empty line, with the same order as specified on the argument list.</dd> 
<dt><b>-L</b>, <b>--listfiles</b> <i>package-name</i>...</dt> 
<dd>List files installed to your system from <i>package-name</i>. When multiple <i>package-name</i>s are listed, the requested lists of files are separated by an empty line, with the same order as specified on the argument list. <p>Each file diversion is printed on its own line after its diverted file, prefixed with one of the following localized strings:</p>  <p> <br/> locally diverted to: <i>diverted-to</i> <br/> package diverts others to: <i>diverted-to</i> <br/> diverted by <i>pkg</i> to: <i>diverted-to</i></p> <p><b>Hint</b>: When machine parsing the output, it is customary to set the locale to <b>C.UTF-8</b> to get reproducible results. On some systems this might also require adapting the <b>LANGUAGE</b> environment variable appropriately if it is already set (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)).</p> <p>This command will not list extra files created by maintainer scripts, nor will it list alternatives.</p> </dd> 
<dt><b>--control-list</b> <i>package-name</i></dt> 
<dd>List control files installed to your system from <i>package-name</i> (since dpkg 1.16.5). These can be used as input arguments to <b>--control-show</b>.</dd> 
<dt><b>--control-show</b> <i>package-name</i> <i>control-file</i></dt> 
<dd>Print the <i>control-file</i> installed to your system from <i>package-name</i> to the standard output (since dpkg 1.16.5).</dd> 
<dt><b>-c</b>, <b>--control-path</b> <i>package-name</i> [<i>control-file</i>]</dt> 
<dd>List paths for control files installed to your system from <i>package-name</i> (since dpkg 1.15.4). If <i>control-file</i> is specified then only list the path for that control file if it is present. <p><b>Warning</b>: This command is deprecated as it gives direct access to the internal dpkg database, please switch to use <b>--control-list</b> and <b>--control-show</b> instead for all cases where those commands might give the same end result. Although, as long as there is still at least one case where this command is needed (i.e. when having to remove a damaging postrm maintainer script), and while there is no good solution for that, this command will not get removed.</p> </dd> 
<dt><b>-S</b>, <b>--search</b> <i>filename-search-pattern</i>...</dt> 
<dd>Search for packages that own files corresponding to the given patterns. Standard shell wildcard characters can be used in the pattern, where asterisk (<b>*</b>) and question mark (<b>?</b>) will match a slash, and backslash (<b>\</b>) will be used as an escape character. <p>If the first character in the <i>filename-search-pattern</i> is none of ‘<b>*[?/</b>’ then it will be considered a substring match and will be implicitly surrounded by ‘<b>*</b>’ (as in <b>*</b><i>filename-search-pattern</i><b>*</b>). If the subsequent string contains any of ‘<b>*[?\</b>’, then it will handled like a glob pattern, otherwise any trailing ‘<b>/</b>’ or ‘<b>/.</b>’ will be removed and a literal path lookup will be performed.</p> <p>This command will not list extra files created by maintainer scripts, nor will it list alternatives.</p> <p>The output format consists of one line per matching pattern, with a list of packages owning the pathname separated by a comma (U+002C ‘<b>,</b>’) and a space (U+0020 ‘<b> </b>’), followed by a colon (U+003A ‘<b>:</b>’) and a space, followed by the pathname. As in:</p>  <pre>  pkgname1, pkgname2: pathname1
  pkgname3: pathname2
    </pre> <p>File diversions are printed with the following localized strings:</p>  <p> <br/> diversion by <i>pkgname</i> from: <i>diverted-from</i> <br/> diversion by <i>pkgname</i> to: <i>diverted-to</i></p> <p>or for local diversions:</p>  <p> <br/> local diversion from: <i>diverted-from</i> <br/> local diversion to: <i>diverted-to</i></p> <p><b>Hint</b>: When machine parsing the output, it is customary to set the locale to <b>C.UTF-8</b> to get reproducible results.</p> </dd> 
<dt><b>-p</b>, <b>--print-avail</b> [<i>package-name</i>...]</dt> 
<dd>Display details about packages, as found in <i>/var/lib/dpkg/available</i>. If no <i>package-name</i> is specified, it will display all package entries in the <i>available</i> database (since dpkg 1.19.1). When multiple <i>package-name</i> are listed, the requested <i>available</i> entries are separated by an empty line, with the same order as specified on the argument list. <p>Users of APT-based frontends should use <b>apt show</b> <i>package-name</i> instead as the <i>available</i> file is only kept up-to-date when using <b>dselect</b>.</p> </dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--admindir=</b><i>dir</i></dt> 
<dd>Change the location of the <b>dpkg</b> database. The default location is <i>/var/lib/dpkg</i>.</dd> 
<dt><b>--root=</b><i>directory</i></dt> 
<dd>Set the root directory to <i>directory</i>, which sets the administrative directory to «<i>directory</i>/var/lib/dpkg» (since dpkg 1.21.0).</dd> 
<dt><b>--load-avail</b></dt> 
<dd>Also load the available file when using the <b>--show</b> and <b>--list</b> commands, which now default to only querying the status file (since dpkg 1.16.2).</dd> 
<dt><b>--no-pager</b></dt> 
<dd>Disables the use of any pager when showing information (since dpkg 1.19.2).</dd> 
<dt><b>-f</b>, <b>--showformat=</b><i>format</i></dt> 
<dd>This option is used to specify the format of the output <b>--show</b> will produce (short option since dpkg 1.13.1). The format is a string that will be output for each package listed. <p>In the format string, “<b>\</b>” introduces escapes:</p> </dd>
</dl> <dl> 
<dt><b>\n</b> newline</dt> 
 
<dt><b>\r</b> carriage return</dt> 
 
<dt><b>\t</b> tab</dt> 

</dl> <p>“<b>\</b>” before any other character suppresses any special meaning of the following character, which is useful for “<b>\</b>” and “<b>$</b>”.</p>
<p>Package information can be included by inserting variable references to package fields using the syntax “<b>${</b><i>field</i>[<b>;</b><i>width</i>]<b>}</b>”. Fields are printed right-aligned unless the width is negative in which case left alignment will be used. The following <i>field</i>s are recognized but they are not necessarily available in the status file (only internal fields or fields stored in the binary package end up in it):</p>
<dl> 
<dt><b>Architecture</b></dt> 
 
<dt><b>Bugs</b></dt> 
 
<dt><b>Conffiles</b> (internal)</dt> 
 
<dt><b>Config-Version</b> (internal)</dt> 
 
<dt><b>Conflicts</b></dt> 
 
<dt><b>Breaks</b></dt> 
 
<dt><b>Depends</b></dt> 
 
<dt><b>Description</b></dt> 
 
<dt><b>Description-md5</b> (internal, front-end related)</dt> 
 
<dt><b>Enhances</b></dt> 
 
<dt><b>Protected</b></dt> 
 
<dt><b>Essential</b></dt> 
 
<dt><b>Filename</b> (internal, front-end related)</dt> 
 
<dt><b>Homepage</b></dt> 
 
<dt><b>Installed-Size</b></dt> 
 
<dt><b>MD5sum</b> (internal, front-end related)</dt> 
 
<dt><b>Maintainer</b></dt> 
 
<dt><b>Multi-Arch</b></dt> 
 
<dt><b>Origin</b></dt> 
 
<dt><b>Package</b></dt> 
 
<dt><b>Pre-Depends</b></dt> 
 
<dt><b>Priority</b></dt> 
 
<dt><b>Provides</b></dt> 
 
<dt><b>Recommends</b></dt> 
 
<dt><b>Replaces</b></dt> 
 
<dt><b>Revision</b> (obsolete)</dt> 
 
<dt><b>Section</b></dt> 
 
<dt><b>SHA1</b> (internal, front-end related)</dt> 
 
<dt><b>SHA256</b> (internal, front-end related)</dt> 
 
<dt><b>SHA512</b> (internal, front-end related)</dt> 
 
<dt><b>Size</b> (internal, front-end related)</dt> 
 
<dt><b>Source</b></dt> 
 
<dt><b>Status</b> (internal)</dt> 
 
<dt><b>Suggests</b></dt> 
 
<dt><b>Tag</b> (usually not in .deb but in repository Packages files)</dt> 
 
<dt><b>Triggers-Awaited</b> (internal)</dt> 
 
<dt><b>Triggers-Pending</b> (internal)</dt> 
 
<dt><b>Version</b></dt> 

</dl> <p>The following are virtual fields, generated by <b>dpkg-query</b> from values from other fields (note that these do not use valid names for fields in control files):</p>
<dl> 
<dt><b>binary:Package</b></dt> 
<dd>It contains the binary package name with a possible architecture qualifier like “libc6:amd64” (since dpkg 1.16.2). An architecture qualifier will be present to make the package name unambiguous, for packages with a <b>Multi-Arch</b> field with the value <b>same</b> or with a foreign architecture, which is an architecture that is neither the native one nor <b>all</b>.</dd> 
<dt><b>binary:Synopsis</b></dt> 
<dd>It contains the package short description (since dpkg 1.19.1).</dd> 
<dt><b>binary:Summary</b></dt> 
<dd>This is an alias for <b>binary:Synopsis</b> (since dpkg 1.16.2).</dd> 
<dt><b>db:Status-Abbrev</b></dt> 
<dd>It contains the abbreviated package status (as three characters), such as “ii ” or “iHR” (since dpkg 1.16.2). See the <b>--list</b> command description for more details.</dd> 
<dt><b>db:Status-Want</b></dt> 
<dd>It contains the package wanted status, part of the Status field (since dpkg 1.17.11).</dd> 
<dt><b>db:Status-Status</b></dt> 
<dd>It contains the package status word, part of the Status field (since dpkg 1.17.11).</dd> 
<dt><b>db:Status-Eflag</b></dt> 
<dd>It contains the package status error flag, part of the Status field (since dpkg 1.17.11).</dd> 
<dt><b>db-fsys:Files</b></dt> 
<dd>It contains the list of the package filesystem entries separated by newlines (since dpkg 1.19.3).</dd> 
<dt><b>db-fsys:Last-Modified</b></dt> 
<dd>It contains the timestamp in seconds of the last time the package filesystem entries were modified (since dpkg 1.19.3).</dd> 
<dt><b>source:Package</b></dt> 
<dd>It contains the source package name for this binary package (since dpkg 1.16.2).</dd> 
<dt><b>source:Version</b></dt> 
<dd>It contains the source package version for this binary package (since dpkg 1.16.2)</dd> 
<dt><b>source:Upstream-Version</b></dt> 
<dd>It contains the source package upstream version for this binary package (since dpkg 1.18.16)</dd>
</dl> <p>The default format string is “<b>${binary:Package}\t${Version}\n</b>”. Actually, all other fields found in the status file (i.e. user defined fields) can be requested, too. They will be printed as-is, though, no conversion nor error checking is done on them. To get the name of the <b>dpkg</b> maintainer and the installed version, you could run:</p>

<pre> dpkg-query -f='${binary:Package} ${Version}\t${Maintainer}\n' \
  -W dpkg
</pre>  <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The requested query was successfully performed.</dd> 
<dt><b>1</b></dt> 
<dd>The requested query failed either fully or partially, due to no file or package being found (except for <b>--control-path</b>, <b>--control-list</b> and <b>--control-show</b> were such errors are fatal).</dd> 
<dt><b>2</b></dt> 
<dd>Fatal or unrecoverable error due to invalid command-line usage, or interactions with the system, such as accesses to the database, memory allocations, etc.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>External environment</h3>
<dl> 
<dt><b>SHELL</b></dt> 
<dd>Sets the program to execute when spawning a command via a shell (since dpkg 1.19.2).</dd> 
<dt><b>PAGER</b></dt> 
 
<dt><b>DPKG_PAGER</b></dt> 
<dd>Sets the pager command to use (since dpkg 1.19.1), which will be executed with «<b>$SHELL</b><b> -c</b>». If <b>SHELL</b> is not set, «<b>sh</b>» will be used instead. <p>The <b>DPKG_PAGER</b> overrides the <b>PAGER</b> environment variable (since dpkg 1.19.2). If none of the programs pointed by <b>DPKG_PAGER</b> or <b>PAGER</b> are present, the following programs will be tried in order (since dpkg 1.22.12): the default pager <b>pager</b>, then <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), and finally <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1).</p> </dd> 
<dt><b>DPKG_ROOT</b></dt> 
<dd>If set and the <b>--root</b> option has not been specified, it will be used as the filesystem root directory (since dpkg 1.21.0).</dd> 
<dt><b>DPKG_ADMINDIR</b></dt> 
<dd>If set and the <b>--admindir</b> option has not been specified, it will be used as the <b>dpkg</b> data directory.</dd> 
<dt><b>DPKG_DEBUG</b></dt> 
<dd>Sets the debug mask (since dpkg 1.21.10) from an octal value. The currently accepted flags are described in the <b>dpkg --debug</b> option, but not all these flags might have an effect on this program.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.22.7). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h3>Internal environment</h3>
<dl> 
<dt><b>LESS</b></dt> 
<dd>Defined by <b>dpkg-query</b> to “<b>-FRSXMQ</b>”, if not already set, when spawning a pager (since dpkg 1.19.2). To change the default behavior, this variable can be preset to some other value including an empty string, or the <b>PAGER</b> or <b>DPKG_PAGER</b> variables can be set to disable specific options with «<b>-+</b>», for example <b>DPKG_PAGER=&quot;less -+F&quot;</b>.</dd>
</dl> <h2>SECURITY</h2>
<p>Query operations should never require root, and delegating their execution to unprivileged users via some gain-root command can have security implications (such as privilege escalation), for example when a pager is automatically invoked by the tool.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
