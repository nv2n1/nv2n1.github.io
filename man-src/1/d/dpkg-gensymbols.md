---

title: "dpkg-gensymbols(1)"
name: "dpkg-gensymbols"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-gensymbols/"
description: "dpkg-gensymbols – generate symbols files (shared library dependency information)"
---

<p>dpkg-gensymbols – generate symbols files (shared library dependency information)</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-gensymbols [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-gensymbols</b> scans a temporary build tree (debian/tmp by default) looking for libraries and generates a <i>symbols</i> file describing them. This file, if non-empty, is then installed in the DEBIAN subdirectory of the build tree so that it ends up included in the package metadata.</p>
<p>When generating those files, it uses as input some symbols files provided by the maintainer. It looks for the following files (and uses the first that is found):</p>
<ul> <li>debian/<i>package</i>.symbols.<i>arch</i></li> <li>debian/symbols.<i>arch</i></li> <li>debian/<i>package</i>.symbols</li> <li>debian/symbols</li>
</ul>
<p>The main interest of those files is to provide the minimal version associated to each symbol provided by the libraries. Usually it corresponds to the first version of that package that provided the symbol, but it can be manually incremented by the maintainer if the ABI of the symbol is extended without breaking backwards compatibility. It's the responsibility of the maintainer to keep those files up-to-date and accurate, but <b>dpkg-gensymbols</b> helps with that.</p>
<p>When the generated symbols files differ from the maintainer supplied one, <b>dpkg-gensymbols</b> will print a diff between the two versions. Furthermore if the difference is too significant, it will even fail (you can customize how much difference you can tolerate, see the <b>-c</b> option).</p>
<p>This program was introduced in dpkg 1.14.8.</p> <h2>MAINTAINING SYMBOLS FILES</h2>
<p>The base interchange format of the symbols file is described in <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5), which is used by the symbols files included in binary packages. These are generated from template symbols files with a format based on the former, described in <b><a href="/docs/linux/man/5-deb-src-symbols/">deb-src-symbols</a></b>(5) and included in source packages.</p>
<p>The symbols files are really useful only if they reflect the evolution of the package through several releases. Thus the maintainer has to update them every time that a new symbol is added so that its associated minimal version matches reality.</p>
<p>The diffs contained in the build logs can be used as a starting point, but the maintainer, additionally, has to make sure that the behaviour of those symbols has not changed in a way that would make anything using those symbols and linking against the new version, stop working with the old version.</p>
<p>In most cases, the diff applies directly to the debian/<i>package</i>.symbols file. That said, further tweaks are usually needed: it's recommended for example to drop the Debian revision from the minimal version so that backports with a lower version number but the same upstream version still satisfy the generated dependencies. If the Debian revision can't be dropped because the symbol really got added by the Debian specific change, then one should suffix the version with ‘<b>~</b>’.</p>
<p>Before applying any patch to the symbols file, the maintainer should double-check that it's sane. Public symbols are not supposed to disappear, so the patch should ideally only add new lines.</p>
<p>Note that you can put comments in symbols files.</p>
<p>Do not forget to check if old symbol versions need to be increased. There is no way <b>dpkg-gensymbols</b> can warn about this. Blindly applying the diff or assuming there is nothing to change if there is no diff, without checking for such changes, can lead to packages with loose dependencies that claim they can work with older packages they cannot work with. This will introduce hard to find bugs with (partial) upgrades.</p> <h3>Good library management</h3>
<p>A well-maintained library has the following features:</p>
<ul> <li>its API is stable (public symbols are never dropped, only new public symbols are added) and changes in incompatible ways only when the SONAME changes;</li> <li>ideally, it uses symbol versioning to achieve ABI stability despite internal changes and API extension;</li> <li>it doesn't export private symbols (such symbols can be tagged optional as workaround).</li>
</ul>
<p>While maintaining the symbols file, it's easy to notice appearance and disappearance of symbols. But it's more difficult to catch incompatible API and ABI change. Thus the maintainer should read thoroughly the upstream changelog looking for cases where the rules of good library management have been broken. If potential problems are discovered, the upstream author should be notified as an upstream fix is always better than a Debian specific work-around.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b><i>package-build-dir</i></dt> 
<dd>Scan <i>package-build-dir</i> instead of debian/tmp.</dd> 
<dt><b>-p</b><i>package</i></dt> 
<dd>Define the package name. Required if more than one binary package is listed in debian/control (or if there's no debian/control file).</dd> 
<dt><b>-v</b><i>version</i></dt> 
<dd>Define the package version. Defaults to the version extracted from debian/changelog. Required if called outside of a source package tree.</dd> 
<dt><b>-e</b><i>library-file</i></dt> 
<dd>Only analyze libraries explicitly listed instead of finding all public libraries. You can use shell patterns used for pathname expansions (see the File::Glob manual page for details) in <i>library-file</i> to match multiple libraries with a single argument (otherwise you need multiple <b>-e</b>).</dd> 
<dt><b>-l</b><i>directory</i></dt> 
<dd>Prepend <i>directory</i> to the list of directories to search for private shared libraries (since dpkg 1.19.1). This option can be used multiple times. <p><b>Note</b>: Use this option instead of setting <b>LD_LIBRARY_PATH</b>, as that environment variable is used to control the run-time linker and abusing it to set the shared library paths at build-time can be problematic when cross-compiling for example.</p> </dd> 
<dt><b>-I</b><i>filename</i></dt> 
<dd>Use <i>filename</i> as reference file to generate the symbols file that is integrated in the package itself.</dd> 
<dt><b>-O</b>[<i>filename</i>]</dt> 
<dd>Print the generated symbols file to standard output or to <i>filename</i> if specified, rather than to <b>debian/tmp/DEBIAN/symbols</b> (or <i>package-build-dir</i><b>/DEBIAN/symbols</b> if <b>-P</b> was used). If <i>filename</i> is pre-existing, its contents are used as basis for the generated symbols file. You can use this feature to update a symbols file so that it matches a newer upstream version of your library.</dd> 
<dt><b>-t</b></dt> 
<dd>Write the symbol file in template mode rather than the format compatible with <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5). The main difference is that in the template mode symbol names and tags are written in their original form contrary to the post-processed symbol names with tags stripped in the compatibility mode. Moreover, some symbols might be omitted when writing a standard <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5) file (according to the tag processing rules) while all symbols are always written to the symbol file template.</dd> 
<dt><b>-c</b><i>[0-4]</i></dt> 
<dd>Define the checks to do when comparing the generated symbols file with the template file used as starting point. By default the level is 1. Increasing levels do more checks and include all checks of lower levels.</dd>
</dl> <dl> 
<dt>Level 0</dt> 
<dd>Never fails.</dd> 
<dt>Level 1</dt> 
<dd>Fails if some symbols have disappeared.</dd> 
<dt>Level 2</dt> 
<dd>Fails if some new symbols have been introduced.</dd> 
<dt>Level 3</dt> 
<dd>Fails if some libraries have disappeared.</dd> 
<dt>Level 4</dt> 
<dd>Fails if some libraries have been introduced.</dd>
</dl> <p>This value can be overridden by the environment variable <b>DPKG_GENSYMBOLS_CHECK_LEVEL</b>.</p> <dl> 
<dt><b>-q</b></dt> 
<dd>Keep quiet and never generate a diff between generated symbols file and the template file used as starting point or show any warnings about new/lost libraries or new/lost symbols. This option only disables informational output but not the checks themselves (see <b>-c</b> option).</dd> 
<dt><b>-a</b><i>arch</i></dt> 
<dd>Assume <i>arch</i> as host architecture when processing symbol files. Use this option to generate a symbol file or diff for any architecture provided its binaries are already available.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug mode. Numerous messages are displayed to explain what <b>dpkg-gensymbols</b> does.</dd> 
<dt><b>-V</b></dt> 
<dd>Enable verbose mode. The generated symbols file contains deprecated symbols as comments. Furthermore in template mode, pattern symbols are followed by comments listing real symbols that have matched the pattern.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEB_HOST_ARCH</b></dt> 
<dd>Sets the host architecture if the <b>--arch</b> option has not be specified.</dd> 
<dt><b>DPKG_GENSYMBOLS_CHECK_LEVEL</b></dt> 
<dd>Overrides the command check level, even if the <b>-c</b> command-line argument was given (note that this goes against the common convention of command-line arguments having precedence over environment variables).</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;https://people.redhat.com/drepper/symbol-versioning&gt;, &lt;https://people.redhat.com/drepper/goodpractice.pdf&gt;, &lt;https://people.redhat.com/drepper/dsohowto.pdf&gt;, <b>deb-src-symbol</b>(5), <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1).</p>
