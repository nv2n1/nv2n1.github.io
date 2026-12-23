---

title: "tlmgr(1)"
name: "tlmgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tlmgr/"
description: "tlmgr – the native TeX Live Manager"
---

<p>tlmgr – the native TeX Live Manager</p> <h2>SYNOPSIS</h2>
<pre><code>tlmgr [option...] action [option...]
    [operand...]</code></pre><h2>DESCRIPTION</h2>
<p><b>tlmgr</b> manages an existing TeX Live installation, both packages and configuration options. For information on initially downloading and installing TeX Live, see &lt;https://tug.org/texlive/acquire.html&gt;.</p>
<p>The most up-to-date version of this documentation (updated nightly from the development sources) is available at &lt;https://tug.org/texlive/tlmgr.html&gt;, along with procedures for updating &quot;tlmgr&quot; itself and information about test versions.</p>
<p>WARNING: tlmgr in Debian runs always in user mode</p>
<p>TeX Live is organized into a few top-level <i>schemes</i>, each of which is specified as a different set of <i>collections</i> and <i>packages</i>, where a collection is a set of packages, and a package is what contains actual files. Schemes typically contain a mix of collections and packages, but each package is included in exactly one collection, no more and no less. A TeX Live installation can be customized and managed at any level.</p>
<p>See &lt;https://tug.org/texlive/doc&gt; for all the TeX Live documentation available.</p> <h2>EXAMPLES</h2>
<p>After successfully installing TeX Live, here are a few common operations with &quot;tlmgr&quot;:</p>
<dl> 
<dt>&quot;tlmgr option repository ctan&quot;</dt> 
 
<dt>&quot;tlmgr option repository https://mirror.ctan.org/systems/texlive/tlnet&quot;</dt> 
<dd>Tell &quot;tlmgr&quot; to use a nearby CTAN mirror for future updates; useful if you installed TeX Live from the DVD image and want to have continuing updates. The two commands are equivalent; &quot;ctan&quot; is just an alias for the given url. <p>Caveat: &quot;mirror.ctan.org&quot; resolves to many different hosts, and they are not perfectly synchronized; we recommend updating only daily (at most), and not more often. You can choose a particular mirror if problems; the list of all CTAN mirrors with the status of each is at &lt;https://ctan.org/mirrors/mirmon&gt;.</p> </dd> 
<dt>&quot;tlmgr update --list&quot;</dt> 
<dd>Report what would be updated without actually updating anything.</dd> 
<dt>&quot;tlmgr update --all&quot;</dt> 
<dd>Make your local TeX installation correspond to what is in the package repository (typically useful when updating from CTAN).</dd> 
<dt>&quot;tlmgr info&quot; <i>what</i></dt> 
<dd>Display detailed information about a package <i>what</i>, such as the installation status and description, of searches for <i>what</i> in all packages.</dd> 
<dt>&quot;tlmgr bug&quot; <i>what</i></dt> 
<dd>Display available bug-reporting information for <i>what</i>, a package or file name.</dd>
</dl>
<p>For all the capabilities and details of &quot;tlmgr&quot;, please read the following voluminous information.</p> <h2>OPTIONS</h2>
<p>The following options to &quot;tlmgr&quot; are global options, not specific to any action. All options, whether global or action-specific, can be given anywhere on the command line, and in any order. The first non-option argument will be the main action. In all cases, &quot;--&quot;<i>option</i> and &quot;-&quot;<i>option</i> are equivalent, and an &quot;=&quot; is optional between an option name and its value.</p>
<dl> 
<dt><b>--repository</b> <i>url|path</i></dt> 
<dd>Specify the package repository from which packages should be installed or updated, either a local directory or network location, as below. This overridesthe default package repository found in the installation's TeX Live Package Database (a.k.a. the TLPDB, which is given entirely in the file &quot;tlpkg/texlive.tlpdb&quot;). <p>This &quot;--repository&quot; option changes the location only for the current run; to make a permanent change, use &quot;option repository&quot; (see the &quot;option&quot; action).</p> <p>As an example, you can choose a particular CTAN mirror with something like this:</p>  <pre>  -repository http://ctan.example.org/its/ctan/dir/systems/texlive/tlnet
    </pre> <p>Of course a real hostname and its particular top-level CTAN directory have to be specified. The list of CTAN mirrors is available at &lt;https://ctan.org/mirrors/mirmon&gt;.</p> <p>Here's an example of using a local directory:</p>  <pre>  -repository /local/TL/repository
    </pre> <p>For backward compatibility and convenience, &quot;--location&quot; and &quot;--repo&quot; are accepted as aliases for this option.</p> <p>Locations can be specified as any of the following:</p> </dd>
</dl> <dl> 
<dt>&quot;/some/local/dir&quot;</dt> 
 
<dt>&quot;file:/some/local/dir&quot;</dt> 
<dd>Equivalent ways of specifying a local directory.</dd> 
<dt>&quot;ctan&quot;</dt> 
 
<dt>&quot;https://mirror.ctan.org/systems/texlive/tlnet&quot;</dt> 
<dd>Pick a CTAN mirror automatically, trying for one that is both nearby and up-to-date. The chosen mirror is used for the entire download. The bare &quot;ctan&quot; is merely an alias for the full url. (See &lt;https://ctan.org&gt; for more about CTAN and its mirrors.)</dd> 
<dt>&quot;http://server/path/to/tlnet&quot;</dt> 
<dd>Standard HTTP. If the (default) LWP method is used, persistent connections are supported. TL can also use &quot;curl&quot; or &quot;wget&quot; to do the downloads, or an arbitrary user-specified program, as described in the &quot;tlmgr&quot; documentation (&lt;https://tug.org/texlive/doc/tlmgr.html#ENVIRONMENT-VARIABLES&gt;).</dd> 
<dt>&quot;https://server/path/to/tlnet&quot;</dt> 
<dd>Again, if the (default) LWP method is used, this supports persistent connections. Unfortunately, some versions of &quot;wget&quot; and &quot;curl&quot; do not support https, and even when &quot;wget&quot; supports https, certificates may be rejected even when the certificate is fine, due to a lack of local certificate roots. The simplest workaround for this problem is to use http or ftp.</dd> 
<dt>&quot;ftp://server/path/to/tlnet&quot;</dt> 
<dd>If the (default) LWP method is used, persistent connections are supported.</dd> 
<dt>&quot;user@machine:/path/to/tlnet&quot;</dt> 
 
<dt>&quot;scp://user@machine/path/to/tlnet&quot;</dt> 
 
<dt>&quot;ssh://user@machine/path/to/tlnet&quot;</dt> 
<dd>These forms are equivalent; they all use &quot;scp&quot; to transfer files. Using &quot;ssh-agent&quot; is recommended. (Info: &lt;https://en.wikipedia.org/wiki/OpenSSH&gt;, &lt;https://en.wikipedia.org/wiki/Ssh-agent&gt;.)</dd>
</dl> <p>If the repository is on the network, trailing &quot;/&quot; characters and/or trailing &quot;/tlpkg&quot; and/or &quot;/archive&quot; components are ignored.</p> <dl> 
<dt><b>--gui</b> [<i>action</i>]</dt> 
<dd>Two notable GUI front-ends for &quot;tlmgr&quot;, &quot;tlshell&quot; and &quot;tlcockpit&quot;, are started up as separate programs; see their own documentation. <p>&quot;tlmgr&quot; itself has a graphical interface as well as the command line interface. You can give the option to invoke it, &quot;--gui&quot;, together with an action to be brought directly into the respective screen of the GUI. For example, running</p>  <pre>  tlmgr --gui update
    </pre> <p>starts you directly at the update screen. If no action is given, the GUI will be started at the main screen. See &quot;GUI FOR TLMGR&quot;.</p> <p>However, the native GUI requires Perl/TK, which is no longer included in TeX Live's Perl distribution for Windows. You may find &quot;tlshell&quot; or &quot;tlcockpit&quot; easier to work with.</p> </dd> 
<dt><b>--gui-lang</b> <i>llcode</i></dt> 
<dd>By default, the GUI tries to deduce your language from the environment (on Windows via the registry, on Unix via &quot;LC_MESSAGES&quot;). If that fails you can select a different language by giving this option with a language code (based on ISO 639-1). Currently supported (but not necessarily completely translated) are: English (en, default), Czech (cs), German (de), French (fr), Italian (it), Japanese (ja), Dutch (nl), Polish (pl), Brazilian Portuguese (pt_BR), Russian (ru), Slovak (sk), Slovenian (sl), Serbian (sr), Ukrainian (uk), Vietnamese (vi), simplified Chinese (zh_CN), and traditional Chinese (zh_TW). <p>tlshell shares its message catalog with tlmgr.</p> </dd> 
<dt><b>--command-logfile</b> <i>file</i></dt> 
<dd>&quot;tlmgr&quot; logs the output of all programs invoked (mktexlr, mtxrun, fmtutil, updmap) to a separate log file, by default &quot;TEXMFSYSVAR/web2c/tlmgr-commands.log&quot;. This option allows you to specify a different file for the log.</dd> 
<dt><b>--debug-translation</b></dt> 
<dd>In GUI mode, this switch tells &quot;tlmgr&quot; to report any untranslated (or missing) messages to standard error. This can help translators to see what remains to be done.</dd> 
<dt><b>--machine-readable</b></dt> 
<dd>Instead of the normal output intended for human consumption, write (to standard output) a fixed format more suitable for machine parsing. See the &quot;MACHINE-READABLE OUTPUT&quot; section below.</dd> 
<dt><b>--no-execute-actions</b></dt> 
<dd>Suppress the execution of the execute actions as defined in the tlpsrc files. Unless you are going to do the postprocessing yourself (as, for example, &quot;install-tl&quot; does), this shouldn't be specified. Otherwise, format files and the filename database will become stale, among other problems.</dd> 
<dt><b>--package-logfile</b> <i>file</i></dt> 
<dd>&quot;tlmgr&quot; logs all package actions (install, remove, update, failed updates, failed restores) to a separate log file, by default &quot;TEXMFSYSVAR/web2c/tlmgr.log&quot;. This option allows you to specify a different file for the log.</dd> 
<dt><b>--pause</b></dt> 
<dd>This option makes &quot;tlmgr&quot; wait for user input before exiting. Useful on Windows to avoid disappearing command windows.</dd> 
<dt><b>--persistent-downloads</b></dt> 
 
<dt><b>--no-persistent-downloads</b></dt> 
<dd>For network-based installations, this option (on by default) makes &quot;tlmgr&quot; try to set up a persistent connection (using the &quot;LWP&quot; Perl module). The idea is to open and reuse only one connection per session between your computer and the server, instead of initiating a new download for each package. <p>If this is not possible, &quot;tlmgr&quot; will fall back to using &quot;wget&quot;. To disable these persistent connections, use &quot;--no-persistent-downloads&quot;.</p> </dd> 
<dt><b>--pin-file</b></dt> 
<dd>Change the pinning file location from &quot;TEXMFLOCAL/tlpkg/pinning.txt&quot; (see &quot;Pinning&quot; below). Documented only for completeness, as this is only useful in debugging.</dd> 
<dt><b>--usermode</b></dt> 
<dd>Activates user mode for this run of &quot;tlmgr&quot;; see &quot;USER MODE&quot; below.</dd> 
<dt><b>--usertree</b> <i>dir</i></dt> 
<dd>Uses <i>dir</i> for the tree in user mode; see &quot;USER MODE&quot; below.</dd> 
<dt><b>--verify-repo=[none|main|all]</b></dt> 
<dd>Defines the level of verification done: If &quot;none&quot; is specified, no verification whatsoever is done. If &quot;main&quot; is given and a working GnuPG (&quot;gpg&quot;) binary is available, all repositories are checked, but only the main repository is required to be signed. If &quot;all&quot; is given, then all repositories need to be signed. See &quot;CRYPTOGRAPHIC VERIFICATION&quot; below for details.</dd>
</dl>
<p>The standard options for TeX Live programs are also accepted: &quot;--help/-h/-?&quot;, &quot;--version&quot;, &quot;-q&quot; (no informational messages), &quot;-v&quot; (debugging messages, can be repeated). For the details about these, see the &quot;TeXLive::TLUtils&quot; documentation.</p>
<p>The &quot;--version&quot; option shows version information about the TeX Live release and about the &quot;tlmgr&quot; script itself. If &quot;-v&quot; is also given, revision number for the loaded TeX Live Perl modules are shown, too.</p> <h2>ACTIONS</h2> <h3>help</h3>
<p>Display this help information and exit (same as &quot;--help&quot;, and on the web at &lt;https://tug.org/texlive/doc/tlmgr.html&gt;). Sometimes the &quot;perldoc&quot; and/or &quot;PAGER&quot; programs on the system have problems, resulting in control characters being literally output. This can't always be detected, but you can set the &quot;NOPERLDOC&quot; environment variable and &quot;perldoc&quot; will not be used.</p> <h3>version</h3>
<p>Gives version information (same as &quot;--version&quot;).</p>
<p>If &quot;-v&quot; has been given the revisions of the used modules are reported, too.</p> <h3>backup</h3>
<dl> 
<dt><b>backup [</b><b><i>option</i></b><b>...] --all</b></dt> 
 
<dt><b>backup [</b><b><i>option</i></b><b>...] </b><b><i>pkg</i></b><b>...</b></dt> 
<dd>If the &quot;--clean&quot; option is not specified, this action makes a backup of the given packages, or all packages given &quot;--all&quot;. These backups are saved to the value of the &quot;--backupdir&quot; option, if that is an existing and writable directory. If &quot;--backupdir&quot; is not given, the &quot;backupdir&quot; option setting in the TLPDB is used, if present. If both are missing, no backups are made. (The installer sets &quot;backupdir&quot; to &quot;.../tlpkg/backups&quot;, under the TL root installation directory, so it is usually defined; see the &quot;option&quot; description for more information.) <p>If the &quot;--clean&quot; option is specified, backups are pruned (removed) instead of saved. The optional integer value <i>N</i> may be specified to set the number of backups that will be retained when cleaning. If &quot;N&quot; is not given, the value of the &quot;autobackup&quot; option is used. If both are missing, an error is issued. For more details of backup pruning, see the &quot;option&quot; action.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--backupdir</b> <i>directory</i></dt> 
<dd>Overrides the &quot;backupdir&quot; option setting in the TLPDB. The <i>directory</i> argument is required and must specify an existing, writable directory where backups are to be placed.</dd> 
<dt><b>--all</b></dt> 
<dd>If &quot;--clean&quot; is not specified, make a backup of all packages in the TeX Live installation; this will take quite a lot of space and time. If &quot;--clean&quot; is specified, all packages are pruned.</dd> 
<dt><b>--clean</b>[=<i>N</i>]</dt> 
<dd>Instead of making backups, prune the backup directory of old backups, as explained above. The optional integer argument <i>N</i> overrides the &quot;autobackup&quot; option set in the TLPDB. You must use &quot;--all&quot; or a list of packages together with this option, as desired.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually backed up or removed; instead, the actions to be performed are written to the terminal.</dd>
</dl>  <h3>bug [<i>search-string</i>]</h3>
<p>Searches for <i>search-string</i> (prompted for, if not given) as a package name and in package descriptions, as complete words, and in filenames, as any substring, and outputs bug-reporting and other information for the package selected from the results.</p>
<p>The search is equivalent to &quot;tlmgr search --word --file&quot; <i>search-string</i>. Thus, <i>search-string</i> is interpreted as a (Perl) regular expression.</p> <h3>candidates <i>pkg</i></h3>
<p>Shows the available candidate repositories for package <i>pkg</i>. See &quot;MULTIPLE REPOSITORIES&quot; below.</p> <h3>check [<i>option</i>...] [depends|executes|files|runfiles|texmfdbs|all]</h3>
<p>Execute one (or all) check(s) of the consistency of the installation. If no problems are found, there will be no output. (To get a view of what is being done, run &quot;tlmgr -v check&quot;.)</p>
<dl> 
<dt><b>depends</b></dt> 
<dd>Lists those packages which occur as dependencies in an installed collection, but are themselves not installed, and those packages which are not contained in any collection. <p>If you call &quot;tlmgr check collections&quot; this test will be carried out instead since former versions for &quot;tlmgr&quot; called it that way.</p> </dd> 
<dt><b>executes</b></dt> 
<dd>Check that the files referred to by &quot;execute&quot; directives in the TeX Live Database are present.</dd> 
<dt><b>files</b></dt> 
<dd>Checks that all files listed in the local TLPDB (&quot;texlive.tlpdb&quot;) are actually present, and lists those missing.</dd> 
<dt><b>runfiles</b></dt> 
<dd>List those filenames that are occurring more than one time in the runfiles sections, except for known duplicates.</dd> 
<dt><b>texmfdbs</b></dt> 
<dd>Checks related to the &quot;ls-R&quot; files. If you have defined new trees, or changed the &quot;TEXMF&quot; or &quot;TEXMFDBS&quot; variables, it can't hurt to run this. It checks that:</dd>
</dl> <dl> 
<dt>- all items in &quot;TEXMFDBS&quot; have the &quot;!!&quot; prefix.</dt> 
 
<dt>- all items in &quot;TEXMFBDS&quot; have an &quot;ls-R&quot; file (if they exist at all).</dt> 
 
<dt>- all items in &quot;TEXMF&quot; with &quot;!!&quot; are listed in &quot;TEXMFDBS&quot;.</dt> 
 
<dt>- all items in &quot;TEXMF&quot; with an &quot;ls-R&quot; file are listed in &quot;TEXMFDBS&quot;.</dt> 

</dl> 
<p>Options:</p>
<dl> 
<dt><b>--use-svn</b></dt> 
<dd>Use the output of &quot;svn status&quot; instead of listing the files; for checking the TL development repository. (This is run nightly.)</dd>
</dl> <h3>conf</h3>
<dl> 
<dt><b>conf [texmf|tlmgr|updmap [--conffile </b><b><i>file</i></b><b>] [--delete] [</b><b><i>key</i></b><b> [</b><b><i>value</i></b><b>]]]</b></dt> 
 
<dt><b>conf auxtrees [--conffile </b><b><i>file</i></b><b>] [show|add|remove] [</b><b><i>value</i></b><b>]</b></dt> 
<dd>With only &quot;conf&quot;, show general configuration information for TeX Live, including active configuration files, path settings, and more. This is like running &quot;texconfig conf&quot;, but works on all supported platforms. <p>With one of &quot;conf texmf&quot;, &quot;conf tlmgr&quot;, or &quot;conf updmap&quot;, shows all key/value pairs (i.e., all settings) as saved in &quot;ROOT/texmf.cnf&quot;, the user-specific &quot;tlmgr&quot; configuration file (see below), or the first found (via &quot;kpsewhich&quot;) &quot;updmap.cfg&quot; file, respectively.</p> <p>If <i>key</i> is given in addition, shows the value of only that <i>key</i> in the respective file. If option <i>--delete</i> is also given, the value in the given configuration file is entirely removed (not just commented out).</p> <p>If <i>value</i> is given in addition, <i>key</i> is set to <i>value</i> in the respective file. <i>No error checking is done!</i></p> <p>The &quot;PATH&quot; value shown by &quot;conf&quot; is as used by &quot;tlmgr&quot;. The directory in which the &quot;tlmgr&quot; executable is found is automatically prepended to the PATH value inherited from the environment.</p> <p>Here is a practical example of changing configuration values. If the execution of (some or all) system commands via &quot;\write18&quot; was left enabled during installation, you can disable it afterwards:</p>  <pre>  tlmgr conf texmf shell_escape 0
    </pre> <p>The subcommand &quot;auxtrees&quot; allows adding and removing arbitrary additional texmf trees, completely under user control. &quot;auxtrees show&quot; shows the list of additional trees, &quot;auxtrees add&quot; <i>tree</i> adds a tree to the list, and &quot;auxtrees remove&quot; <i>tree</i> removes a tree from the list (if present). The trees should not contain an &quot;ls-R&quot; file (or files will not be found if the &quot;ls-R&quot; becomes stale). This works by manipulating the Kpathsea variable &quot;TEXMFAUXTREES&quot;, in (by default) &quot;ROOT/texmf.cnf&quot;. Example:</p>  <pre>  tlmgr conf auxtrees add /quick/test/tree
  tlmgr conf auxtrees remove /quick/test/tree
    </pre> <p>In all cases the configuration file can be explicitly specified via the option &quot;--conffile&quot; <i>file</i>, e.g., if you don't want to change the system-wide configuration.</p> <p>Warning: The general facility for changing configuration values is here, but tinkering with settings in this way is strongly discouraged. Again, no error checking on either keys or values is done, so any sort of breakage is possible.</p> </dd>
</dl> <h3>dump-tlpdb [<i>option</i>...] [--json]</h3>
<p>Dump complete local or remote TLPDB to standard output, as-is. The output is analogous to the &quot;--machine-readable&quot; output; see &quot;MACHINE-READABLE OUTPUT&quot; section.</p>
<p>Options:</p>
<dl> 
<dt><b>--local</b></dt> 
<dd>Dump the local TLPDB.</dd> 
<dt><b>--remote</b></dt> 
<dd>Dump the remote TLPDB.</dd> 
<dt><b>--json</b></dt> 
<dd>Instead of dumping the actual content, the database is dumped as JSON. For the format of JSON output see &quot;tlpkg/doc/json-formats.txt&quot;, format definition &quot;TLPDB&quot;.</dd>
</dl>
<p>Exactly one of &quot;--local&quot; and &quot;--remote&quot; must be given.</p>
<p>In either case, the first line of the output specifies the repository location, in this format:</p>

<pre>  &quot;location-url&quot; &quot;\t&quot; location
</pre>
<p>where &quot;location-url&quot; is the literal field name, followed by a tab, and <i>location</i> is the file or url to the repository.</p>
<p>Line endings may be either LF or CRLF depending on the current platform.</p> <h3>generate</h3>
<dl> 
<dt><b>generate [</b><b><i>option</i></b><b>...] language</b></dt> 
 
<dt><b>generate [</b><b><i>option</i></b><b>...] language.dat</b></dt> 
 
<dt><b>generate [</b><b><i>option</i></b><b>...] language.def</b></dt> 
 
<dt><b>generate [</b><b><i>option</i></b><b>...] language.dat.lua</b></dt> 

</dl>
<p>The &quot;generate&quot; action overwrites any manual changes made in the respective files: it recreates them from scratch based on the information of the installed packages, plus local adaptations. The TeX Live installer and &quot;tlmgr&quot; routinely call &quot;generate&quot; for all of these files.</p>
<p>For managing your own fonts, please read the &quot;updmap --help&quot; information and/or &lt;https://tug.org/fonts/fontinstall.html&gt;.</p>
<p>For managing your own formats, please read the &quot;fmtutil --help&quot; information.</p>
<p>In more detail: &quot;generate&quot; remakes any of the configuration files &quot;language.dat&quot;, &quot;language.def&quot;, and &quot;language.dat.lua&quot; from the information present in the local TLPDB, plus locally-maintained files.</p>
<p>The locally-maintained files are &quot;language-local.dat&quot;, &quot;language-local.def&quot;, or &quot;language-local.dat.lua&quot;, searched for in &quot;TEXMFLOCAL&quot; in the respective directories. If local additions are present, the final file is made by starting with the main file, omitting any entries that the local file specifies to be disabled, and finally appending the local file.</p>
<p>(Historical note: The formerly supported &quot;updmap-local.cfg&quot; and &quot;fmtutil-local.cnf&quot; are no longer read, since &quot;updmap&quot; and &quot;fmtutil&quot; now reads and supports multiple configuration files. Thus, local additions can and should be put into an &quot;updmap.cfg&quot; of &quot;fmtutil.cnf&quot; file in &quot;TEXMFLOCAL&quot;. The &quot;generate updmap&quot; and &quot;generate fmtutil&quot; actions no longer exist.)</p>
<p>Local files specify entries to be disabled with a comment line, namely one of these:</p>

<pre>  %!NAME
  --!NAME
</pre>
<p>where &quot;language.dat&quot; and &quot;language.def&quot; use &quot;%&quot;, and &quot;language.dat.lua&quot; use &quot;--&quot;. In all cases, the <i>name</i> is the respective format name or hyphenation pattern identifier. Examples:</p>

<pre>  %!german
  --!usenglishmax
</pre>
<p>(Of course, you're not likely to actually want to disable those particular items. They're just examples.)</p>
<p>After such a disabling line, the local file can include another entry for the same item, if a different definition is desired. In general, except for the special disabling lines, the local files follow the same syntax as the master files.</p>
<p>The form &quot;generate language&quot; recreates all three files &quot;language.dat&quot;, &quot;language.def&quot;, and &quot;language.dat.lua&quot;, while the forms with an extension recreates only that given language file.</p>
<p>Options:</p>
<dl> 
<dt><b>--dest</b> <i>output_file</i></dt> 
<dd>specifies the output file (defaults to the respective location in &quot;TEXMFSYSVAR&quot;). If &quot;--dest&quot; is given to &quot;generate language&quot;, it serves as a basename onto which &quot;.dat&quot; will be appended for the name of the &quot;language.dat&quot; output file, &quot;.def&quot; will be appended to the value for the name of the &quot;language.def&quot; output file, and &quot;.dat.lua&quot; to the name of the &quot;language.dat.lua&quot; file. (This is just to avoid overwriting; if you want a specific name for each output file, we recommend invoking &quot;tlmgr&quot; twice.)</dd> 
<dt><b>--localcfg</b> <i>local_conf_file</i></dt> 
<dd>specifies the (optional) local additions (defaults to the respective location in &quot;TEXMFLOCAL&quot;).</dd> 
<dt><b>--rebuild-sys</b></dt> 
<dd>tells &quot;tlmgr&quot; to run necessary programs after config files have been regenerated. These are: &quot;fmtutil-sys --all&quot; after &quot;generate fmtutil&quot;, &quot;fmtutil-sys --byhyphen .../language.dat&quot; after &quot;generate language.dat&quot;, and &quot;fmtutil-sys --byhyphen .../language.def&quot; after &quot;generate language.def&quot;. <p>These subsequent calls cause the newly-generated files to actually take effect. This is not done by default since those calls are lengthy processes and one might want to made several related changes in succession before invoking these programs.</p> </dd>
</dl>
<p>The respective locations are as follows:</p>

<pre>  tex/generic/config/language.dat (and language-local.dat)
  tex/generic/config/language.def (and language-local.def)
  tex/generic/config/language.dat.lua (and language-local.dat.lua)
</pre> <h3>gui</h3>
<p>Start the graphical user interface. See <b>GUI</b> below.</p> <h3>info</h3>
<dl> 
<dt><b>info [</b><b><i>option</i></b><b>...] </b><b><i>pkg</i></b><b>...</b></dt> 
 
<dt><b>info [</b><b><i>option</i></b><b>...] collections</b></dt> 
 
<dt><b>info [</b><b><i>option</i></b><b>...] schemes</b></dt> 
<dd>With no argument, lists all packages available at the package repository, prefixing those already installed with &quot;i&quot;. <p>With the single word &quot;collections&quot; or &quot;schemes&quot; as the argument, lists the request type instead of all packages.</p> <p>With any other arguments, display information about <i>pkg</i>: the name, category, short and long description, sizes, installation status, and TeX Live revision number. If <i>pkg</i> is not locally installed, searches in the remote installation source.</p> <p>For normal packages (not collections or schemes), the sizes of the four groups of files (run/src/doc/bin files) are shown separately. For collections, the cumulative size is shown, including all directly-dependent packages (but not dependent collections). For schemes, the cumulative size is also shown, including all directly-dependent collections and packages.</p> <p>If <i>pkg</i> is not found locally or remotely, the search action is used and lists matching packages and files.</p> <p>It also displays information taken from the TeX Catalogue, namely the package version, date, and license. Consider these, especially the package version, as approximations only, due to timing skew of the updates of the different pieces. By contrast, the &quot;revision&quot; value comes directly from TL and is reliable.</p> <p>The former actions &quot;show&quot; and &quot;list&quot; are merged into this action, but are still supported for backward compatibility.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--list</b></dt> 
<dd>If the option &quot;--list&quot; is given with a package, the list of contained files is also shown, including those for platform-specific dependencies. When given with schemes and collections, &quot;--list&quot; outputs their dependencies in a similar way.</dd> 
<dt><b>--only-files</b></dt> 
<dd>If this option is given, only the files for a given package are listed, no further information. If more than one package name is given, each file list is preceded by the package name.</dd> 
<dt><b>--only-installed</b></dt> 
<dd>If this option is given, the installation source will not be used; only locally installed packages, collections, or schemes are listed.</dd> 
<dt><b>--only-remote</b></dt> 
<dd>Only list packages from the remote repository. Useful when checking what is available in a remote repository using &quot;tlmgr --repo ... --only-remote info&quot;. Note that &quot;--only-installed&quot; and &quot;--only-remote&quot; cannot both be specified.</dd> 
<dt><b>--data </b><b>&quot;item1,item2,...&quot;</b></dt> 
<dd>If the option &quot;--data&quot; is given, its argument must be a comma or colon separated list of field names from: &quot;name&quot;, &quot;category&quot;, &quot;localrev&quot;, &quot;remoterev&quot;, &quot;shortdesc&quot;, &quot;longdesc&quot;, &quot;installed&quot;, &quot;size&quot;, &quot;relocatable&quot;, &quot;depends&quot;, &quot;cat-version&quot;, &quot;cat-date&quot;, &quot;cat-license&quot;, plus various &quot;cat-contact-*&quot; fields (see below). <p>The &quot;cat-*&quot; fields all come from the TeX Catalogue (&lt;https://ctan.org/pkg/catalogue&gt;). For each, there are two more variants with prefix &quot;l&quot; and &quot;r&quot;, e.g., &quot;lcat-version&quot; and &quot;rcat-version&quot;, which indicate the local and remote information, respectively. The variants without &quot;l&quot; and &quot;r&quot; show the most current one, which is normally the remote value.</p> <p>The requested packages' information is listed in CSV format, one package per line, and the column information is given by the &quot;itemN&quot;. The &quot;depends&quot; column contains the names of all the dependencies separated by &quot;:&quot; characters.</p> <p>At this writing, the &quot;cat-contact-*&quot; fields include: &quot;home&quot;, &quot;repository&quot;, &quot;support&quot;, &quot;bugs&quot;, &quot;announce&quot;, &quot;development&quot;. Each may be empty or a url value. A brief description is on the CTAN upload page for new packages: &lt;https://ctan.org/upload&gt;.</p> </dd> 
<dt><b>--json</b></dt> 
<dd>If &quot;--json&quot; is specified, the output is a JSON encoded array where each array element is the JSON representation of a single &quot;TLPOBJ&quot; but with additional information. For details see &quot;tlpkg/doc/json-formats.txt&quot;, format definition: &quot;TLPOBJINFO&quot;. If both &quot;--json&quot; and &quot;--data&quot; are given, &quot;--json&quot; takes precedence.</dd>
</dl>  <h3>init-usertree</h3>
<p>Sets up a texmf tree for so-called user mode management, either the default user tree (&quot;TEXMFHOME&quot;), or one specified on the command line with &quot;--usertree&quot;. See &quot;USER MODE&quot; below.</p> <h3>install [<i>option</i>...] <i>pkg</i>...</h3>
<p>Install each <i>pkg</i> given on the command line, if it is not already installed. It does not touch existing packages; see the &quot;update&quot; action for how to get the latest version of a package.</p>
<p>By default this also installs all packages on which the given <i>pkg</i>s are dependent. Options:</p>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually installed; instead, the actions to be performed are written to the terminal.</dd> 
<dt><b>--file</b></dt> 
<dd>Instead of fetching a package from the installation repository, use the package files given on the command line. These files must be standard TeX Live package files (with contained tlpobj file).</dd> 
<dt><b>--force</b></dt> 
<dd>If updates to &quot;tlmgr&quot; itself (or other parts of the basic infrastructure) are present, &quot;tlmgr&quot; will bail out and not perform the installation unless this option is given. Not recommended.</dd> 
<dt><b>--no-depends</b></dt> 
<dd>Do not install dependencies. (By default, installing a package ensures that all dependencies of this package are fulfilled.)</dd> 
<dt><b>--no-depends-at-all</b></dt> 
<dd>Normally, when you install a package which ships binary files the respective binary package will also be installed. That is, for a package &quot;foo&quot;, the package &quot;foo.i386-linux&quot; will also be installed on an &quot;i386-linux&quot; system. This option suppresses this behavior, and also implies &quot;--no-depends&quot;. Don't use it unless you are sure of what you are doing.</dd> 
<dt><b>--reinstall</b></dt> 
<dd>Reinstall a package (including dependencies for collections) even if it already seems to be installed (i.e, is present in the TLPDB). This is useful to recover from accidental removal of files in the hierarchy. <p>When re-installing, only dependencies on normal packages are followed (i.e., not those of category Scheme or Collection).</p> </dd> 
<dt><b>--with-doc</b></dt> 
 
<dt><b>--with-src</b></dt> 
<dd>While not recommended, the &quot;install-tl&quot; program provides an option to omit installation of all documentation and/or source files. (By default, everything is installed.) After such an installation, you may find that you want the documentation or source files for a given package after all. You can get them by using these options in conjunction with &quot;--reinstall&quot;, as in (using the &quot;fontspec&quot; package as the example):  <pre>  tlmgr install --reinstall --with-doc --with-src fontspec
    </pre> </dd>
</dl>
<p>This action does not automatically add new symlinks in system directories; you need to run &quot;tlmgr path add&quot; (&quot;path&quot;) yourself if you are using this feature and want new symlinks added.</p> <h3>key</h3>
<dl> 
<dt><b>key list</b></dt> 
 
<dt><b>key add </b><b><i>file</i></b></dt> 
 
<dt><b>key remove </b><b><i>keyid</i></b></dt> 
<dd>The action &quot;key&quot; allows listing, adding and removing additional GPG keys to the set of trusted keys, that is, those that are used to verify the TeX Live databases. <p>With the &quot;list&quot; argument, &quot;key&quot; lists all keys.</p> <p>The &quot;add&quot; argument requires another argument, either a filename or &quot;-&quot; for stdin, from which the key is added. The key is added to the local keyring &quot;GNUPGHOME/repository-keys.gpg&quot;, which is normally &quot;tlpkg/gpg/repository-keys.gpg&quot;.</p> <p>The &quot;remove&quot; argument requires a key id and removes the requested id from the local keyring.</p> </dd>
</dl> <h3>list</h3>
<p>Synonym for &quot;info&quot;.</p> <h3>option</h3>
<dl> 
<dt><b>option [--json] [show]</b></dt> 
 
<dt><b>option [--json] showall|help</b></dt> 
 
<dt><b>option </b><b><i>key</i></b><b> [</b><b><i>value</i></b><b>]</b></dt> 

</dl>
<p>The first form, &quot;show&quot;, shows the global TeX Live settings currently saved in the TLPDB with a short description and the &quot;key&quot; used for changing it in parentheses.</p>
<p>The second form, &quot;showall&quot;, is similar, but also shows options which can be defined but are not currently set to any value (&quot;help&quot; is a synonym).</p>
<p>Both &quot;show...&quot; forms take an option &quot;--json&quot;, which dumps the option information in JSON format. In this case, both forms dump the same data. For the format of the JSON output see &quot;tlpkg/doc/json-formats.txt&quot;, format definition &quot;TLOPTION&quot;.</p>
<p>In the third form, with <i>key</i>, if <i>value</i> is not given, the setting for <i>key</i> is displayed. If <i>value</i> is present, <i>key</i> is set to <i>value</i>.</p>
<p>Possible values for <i>key</i> are (run &quot;tlmgr option showall&quot; for the definitive list):</p>

<pre> repository (default package repository),
 formats    (generate formats at installation or update time),
 postcode   (run postinst code blobs)
 docfiles   (install documentation files),
 srcfiles   (install source files),
 backupdir  (default directory for backups),
 autobackup (number of backups to keep).
 sys_bin    (directory to which executables are linked by the path action)
 sys_man    (directory to which man pages are linked by the path action)
 sys_info   (directory to which Info files are linked by the path action)
 desktop_integration (Windows-only: create Start menu shortcuts)
 fileassocs (Windows-only: change file associations)
 multiuser  (Windows-only: install for all users)
</pre>
<p>One common use of &quot;option&quot; is to permanently change the installation to get further updates from the Internet, after originally installing from DVD. To do this, you can run</p>

<pre> tlmgr option repository https://mirror.ctan.org/systems/texlive/tlnet
</pre>
<p>The &quot;install-tl&quot; documentation has more information about the possible values for &quot;repository&quot;. (For backward compatibility, &quot;location&quot; can be used as a synonym for &quot;repository&quot;.)</p>
<p>If &quot;formats&quot; is set (this is the default), then formats are regenerated when either the engine or the format files have changed. Disable this only when you know how and want to regenerate formats yourself whenever needed (which is often, in practice).</p>
<p>The &quot;postcode&quot; option controls execution of per-package postinstallation action code. It is set by default, and again disabling is not likely to be of interest except to developers doing debugging.</p>
<p>The &quot;docfiles&quot; and &quot;srcfiles&quot; options control the installation of their respective file groups (documentation, sources; grouping is approximate) per package. By default both are enabled (1). Either or both can be disabled (set to 0) if disk space is limited or for minimal testing installations, etc. When disabled, the respective files are not downloaded at all.</p>
<p>The options &quot;autobackup&quot; and &quot;backupdir&quot; determine the defaults for the actions &quot;update&quot;, &quot;backup&quot; and &quot;restore&quot;. These three actions need a directory in which to read or write the backups. If &quot;--backupdir&quot; is not specified on the command line, the &quot;backupdir&quot; option value is used (if set). The TL installer sets &quot;backupdir&quot; to &quot;.../tlpkg/backups&quot;, under the TL root installation directory.</p>
<p>The &quot;autobackup&quot; option (de)activates automatic generation of backups. Its value is an integer. If the &quot;autobackup&quot; value is -1, no backups are removed. If &quot;autobackup&quot; is 0 or more, it specifies the number of backups to keep. Thus, backups are disabled if the value is 0. In the &quot;--clean&quot; mode of the &quot;backup&quot; action this option also specifies the number to be kept. The default value is 1, so that backups are made, but only one backup is kept.</p>
<p>To setup &quot;autobackup&quot; to -1 on the command line, use:</p>

<pre>  tlmgr option -- autobackup -1
</pre>
<p>The &quot;--&quot; avoids having the -1 treated as an option. (The &quot;--&quot; stops parsing for options at the point where it appears; this is a general feature across most Unix programs.)</p>
<p>The &quot;sys_bin&quot;, &quot;sys_man&quot;, and &quot;sys_info&quot; options are used on Unix systems to control the generation of links for executables, Info files and man pages. See the &quot;path&quot; action for details.</p>
<p>The last three options affect behavior on Windows installations. If &quot;desktop_integration&quot; is set, then some packages will install items in a sub-folder of the Start menu for &quot;tlmgr gui&quot;, documentation, etc. If &quot;fileassocs&quot; is set, Windows file associations are made (see also the &quot;postaction&quot; action). Finally, if &quot;multiuser&quot; is set, then changes to the registry and the menus are done for all users on the system instead of only the current user. All three options are on by default.</p> <h3>paper</h3>
<dl> 
<dt><b>paper [a4|letter]</b></dt> 
 
<dt><b>&lt;[xdvi|pdftex|dvips|dvipdfmx|context|psutils] paper [</b><b><i>papersize</i></b><b>|--list]</b>&gt;</dt> 
 
<dt><b>paper --json</b></dt> 

</dl>
<p>With no arguments (&quot;tlmgr paper&quot;), shows the default paper size setting for all known programs.</p>
<p>With one argument (e.g., &quot;tlmgr paper a4&quot;), sets the default for all known programs to that paper size.</p>
<p>With a program given as the first argument and no paper size specified (e.g., &quot;tlmgr dvips paper&quot;), shows the default paper size for that program.</p>
<p>With a program given as the first argument and a paper size as the last argument (e.g., &quot;tlmgr dvips paper a4&quot;), set the default for that program to that paper size.</p>
<p>If either &quot;pdftex&quot; or &quot;context&quot; is one of the arguments, whether implicitly or explicitly, existing formats are rebuilt (i.e., &quot;fmtutil --refresh&quot; is called), unless &quot;--no-execute-actions&quot; is specified.</p>
<p>With a program given as the first argument and &quot;--list&quot; given as the last argument (e.g., &quot;tlmgr dvips paper --list&quot;), shows all valid paper sizes for that program. The first size shown is the default.</p>
<p>If &quot;--json&quot; is specified without other options, the paper setup is dumped in JSON format. For the format of JSON output see &quot;tlpkg/doc/json-formats.txt&quot;, format definition &quot;TLPAPER&quot;.</p>
<p>Incidentally, this syntax of having a specific program name before the &quot;paper&quot; keyword is unusual. It is inherited from the longstanding &quot;texconfig&quot; script, which supports other configuration settings for some programs, notably &quot;dvips&quot;. &quot;tlmgr&quot; does not support those extra settings.</p> <h3>path</h3>
<dl> 
<dt><b>path [--windowsmode=user|admin] add</b></dt> 
 
<dt><b>path [--windowsmode=user|admin] remove</b></dt> 
<dd>On Unix, adds or removes symlinks for executables, man pages, and info pages in the system directories specified by the respective options (see the &quot;option&quot; description above). Does not change any initialization files, either system or personal. Furthermore, any executables added or removed by future updates are not taken care of automatically; this command must be rerun as needed. <p>On Windows, the registry part where the binary directory is added or removed is determined in the following way:</p> <p>If the user has admin rights, and the option &quot;--windowsmode&quot; is not given, the setting <i>w32_multi_user</i> determines the location (i.e., if it is on then the system path, otherwise the user path is changed).</p> <p>If the user has admin rights, and the option &quot;--windowsmode&quot; is given, this option determines the path to be adjusted.</p> <p>If the user does not have admin rights, and the option &quot;--windowsmode&quot; is not given, and the setting <i>w32_multi_user</i> is off, the user path is changed, while if the setting <i>w32_multi_user</i> is on, a warning is issued that the caller does not have enough privileges.</p> <p>If the user does not have admin rights, and the option &quot;--windowsmode&quot; is given, it must be &quot;user&quot; and the user path will be adjusted. If a user without admin rights uses the option &quot;--windowsmode admin&quot; a warning is issued that the caller does not have enough privileges.</p> </dd>
</dl> <h3>pinning</h3>
<p>The &quot;pinning&quot; action manages the pinning file, see &quot;Pinning&quot; below.</p>
<dl> 
<dt>&quot;pinning show&quot;</dt> 
<dd>Shows the current pinning data.</dd> 
<dt>&quot;pinning add&quot; <i>repo</i> <i>pkgglob</i>...</dt> 
<dd>Pins the packages matching the <i>pkgglob</i>(s) to the repository <i>repo</i>.</dd> 
<dt>&quot;pinning remove&quot; <i>repo</i> <i>pkgglob</i>...</dt> 
<dd>Any packages recorded in the pinning file matching the &lt;pkgglob&gt;s for the given repository <i>repo</i> are removed.</dd> 
<dt>&quot;pinning remove <i>repo</i> --all&quot;</dt> 
<dd>Remove all pinning data for repository <i>repo</i>.</dd>
</dl> <h3>platform</h3>
<dl> 
<dt><b>platform list|add|remove </b><b><i>platform</i></b><b>...</b></dt> 
 
<dt><b>platform set </b><b><i>platform</i></b></dt> 
 
<dt><b>platform set auto</b></dt> 
<dd>&quot;platform list&quot; lists the TeX Live names of all the platforms (a.k.a. architectures), (&quot;i386-linux&quot;, ...) available at the package repository. <p>&quot;platform add&quot; <i>platform</i>... adds the executables for each given platform <i>platform</i> to the installation from the repository.</p> <p>&quot;platform remove&quot; <i>platform</i>... removes the executables for each given platform <i>platform</i> from the installation, but keeps the currently running platform in any case.</p> <p>&quot;platform set&quot; <i>platform</i> switches TeX Live to always use the given platform instead of auto detection.</p> <p>&quot;platform set auto&quot; switches TeX Live to auto detection mode for platform.</p> <p>Platform detection is needed to select the proper &quot;xz&quot; and &quot;wget&quot; binaries that are shipped with TeX Live.</p> <p>&quot;arch&quot; is a synonym for &quot;platform&quot;.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually installed; instead, the actions to be performed are written to the terminal.</dd>
</dl>  <h3>postaction</h3>
<dl> 
<dt><b>postaction [</b><b><i>option</i></b><b>...] install [shortcut|fileassoc|script] [</b><b><i>pkg</i></b><b>...]</b></dt> 
 
<dt><b>postaction [</b><b><i>option</i></b><b>...] remove [shortcut|fileassoc|script] [</b><b><i>pkg</i></b><b>...]</b></dt> 
<dd>Carry out the postaction &quot;shortcut&quot;, &quot;fileassoc&quot;, or &quot;script&quot; given as the second required argument in install or remove mode (which is the first required argument), for either the packages given on the command line, or for all if &quot;--all&quot; is given. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--windowsmode=[user|admin]</b></dt> 
<dd>If the option &quot;--windowsmode&quot; is given the value &quot;user&quot;, all actions will only be carried out in the user-accessible parts of the registry/filesystem, while the value &quot;admin&quot; selects the system-wide parts of the registry for the file associations. If you do not have enough permissions, using &quot;--windowsmode=admin&quot; will not succeed.</dd> 
<dt><b>--fileassocmode=[1|2]</b></dt> 
<dd>&quot;--fileassocmode&quot; specifies the action for file associations. If it is set to 1 (the default), only new associations are added; if it is set to 2, all associations are set to the TeX Live programs. (See also &quot;option fileassocs&quot;.)</dd> 
<dt><b>--all</b></dt> 
<dd>Carry out the postactions for all packages</dd>
</dl>  <h3>print-platform</h3>
<p>Print the TeX Live identifier for the detected platform (hardware/operating system) combination to standard output, and exit. &quot;--print-arch&quot; is a synonym.</p> <h3>print-platform-info</h3>
<p>Print the TeX Live platform identifier, TL platform long name, and original output from guess.</p> <h3>remove [<i>option</i>...] <i>pkg</i>...</h3>
<p>Remove each <i>pkg</i> specified. Removing a collection removes all package dependencies (unless &quot;--no-depends&quot; is specified), but not any collection dependencies of that collection. However, when removing a package, dependencies are never removed. Options:</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>Uninstalls all of TeX Live, asking for confirmation unless &quot;--force&quot; is also specified.</dd> 
<dt><b>--backup</b></dt> 
 
<dt><b>--backupdir</b> <i>directory</i></dt> 
<dd>These options behave just as with the update action (q.v.), except they apply to making backups of packages before they are removed. The default is to make such a backup, that is, to save a copy of packages before removal. <p>The &quot;restore&quot; action explains how to restore from a backup.</p> </dd> 
<dt><b>--no-depends</b></dt> 
<dd>Do not remove dependent packages.</dd> 
<dt><b>--no-depends-at-all</b></dt> 
<dd>See above under install (and beware).</dd> 
<dt><b>--force</b></dt> 
<dd>By default, removal of a package or collection that is a dependency of another collection or scheme is not allowed. With this option, the package will be removed unconditionally. Use with care. <p>A package that has been removed using the &quot;--force&quot; option because it is still listed in an installed collection or scheme will not be updated, and will be mentioned as &quot;forcibly removed&quot; in the output of &quot;tlmgr update --list&quot;.</p> </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually removed; instead, the actions to be performed are written to the terminal.</dd>
</dl>
<p>Except with &quot;--all&quot;, this &quot;remove&quot; action does not automatically remove symlinks to executables from system directories; you need to run &quot;tlmgr path remove&quot; (&quot;path&quot;) yourself if you remove an individual package with a symlink in a system directory.</p> <h3>repository</h3>
<dl> 
<dt><b>repository list</b></dt> 
 
<dt><b>repository list </b><b><i>path|url|tag</i></b></dt> 
 
<dt><b>repository add </b><b><i>path</i></b><b> [</b><b><i>tag</i></b><b>]</b></dt> 
 
<dt><b>repository remove </b><b><i>path|tag</i></b></dt> 
 
<dt><b>repository set </b><b><i>path</i></b><b>[#</b><b><i>tag</i></b><b>] [</b><b><i>path</i></b><b>[#</b><b><i>tag</i></b><b>] ...]</b></dt> 
 
<dt><b>repository status</b></dt> 
<dd>This action manages the list of repositories. See MULTIPLE REPOSITORIES below for detailed explanations. <p>The first form, &quot;repository list&quot;, lists all configured repositories and the respective tags if set. If a path, url, or tag is given after the &quot;list&quot; keyword, it is interpreted as the source from which to initialize a TL database and lists the contained packages. This can also be an otherwise-unused repository, either local or remote. If the option &quot;--with-platforms&quot; is specified in addition, for each package the available platforms (if any) are also listed.</p> <p>The form &quot;repository add&quot; adds a repository (optionally attaching a tag) to the list of repositories, while &quot;repository remove&quot; removes a repository, either by full path/url, or by tag.</p> <p>The form &quot;repository set&quot; sets the list of available repositories to the items given on the command line, overwriting previous settings.</p> <p>The form &quot;repository status&quot; reports the verification status of the loaded repositories with the format of one repository per line with fields separated by a single space:</p> </dd>
</dl> <dl> 
<dt>The tag (which can be the same as the url);</dt> 
<dd>= the url; <p>= iff machine-readable output is specified, the verification code (a number);</p> <p>= a textual description of the verification status, as the last field extending to the end of line.</p> </dd>
</dl> <p>That is, in normal (not machine-readable) output, the third field (numeric verification status) is not present.</p>
<p>In all cases, one of the repositories must be tagged as &quot;main&quot;; otherwise, all operations will fail!</p> <h3>restore</h3>
<dl> 
<dt><b>restore [</b><b><i>option</i></b><b>...] </b><b><i>pkg</i></b><b> [</b><b><i>rev</i></b><b>]</b></dt> 
 
<dt><b>restore [</b><b><i>option</i></b><b>...] --all</b></dt> 
<dd>Restore a package from a previously-made backup. <p>If &quot;--all&quot; is given, try to restore the latest revision of all package backups found in the backup directory.</p> <p>Otherwise, if neither <i>pkg</i> nor <i>rev</i> are given, list the available backup revisions for all packages. With <i>pkg</i> given but no <i>rev</i>, list all available backup revisions of <i>pkg</i>.</p> <p>When listing available packages, &quot;tlmgr&quot; shows the revision, and in parenthesis the creation time if available (in format yyyy-mm-dd hh:mm).</p> <p>If (and only if) both <i>pkg</i> and a valid revision number <i>rev</i> are specified, try to restore the package from the specified backup.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--all</b></dt> 
<dd>Try to restore the latest revision of all package backups found in the backup directory. Additional non-option arguments (like <i>pkg</i>) are not allowed.</dd> 
<dt><b>--backupdir</b> <i>directory</i></dt> 
<dd>Specify the directory where the backups are to be found. If not given it will be taken from the configuration setting in the TLPDB.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually restored; instead, the actions to be performed are written to the terminal.</dd> 
<dt><b>--force</b></dt> 
<dd>Don't ask questions.</dd> 
<dt><b>--json</b></dt> 
<dd>When listing backups, the option &quot;--json&quot; writes JSON output. The format is an array of JSON objects (&quot;name&quot;, &quot;rev&quot;, &quot;date&quot;). For details see &quot;tlpkg/doc/json-formats.txt&quot;, format definition: &quot;TLBACKUPS&quot;. If both &quot;--json&quot; and &quot;--data&quot; are given, &quot;--json&quot; takes precedence.</dd>
</dl>  <h3>search</h3>
<dl> 
<dt><b>search [</b><b><i>option</i></b><b>...] </b><b><i>what</i></b></dt> 
 
<dt><b>search [</b><b><i>option</i></b><b>...] --file </b><b><i>what</i></b></dt> 
 
<dt><b>search [</b><b><i>option</i></b><b>...] --all </b><b><i>what</i></b></dt> 
<dd>By default, search the names, short descriptions, and long descriptions of all locally installed packages for the argument <i>what</i>, interpreted as a (Perl) regular expression. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--file</b></dt> 
<dd>List all filenames containing <i>what</i>.</dd> 
<dt><b>--all</b></dt> 
<dd>Search everything: package names, descriptions and filenames.</dd> 
<dt><b>--global</b></dt> 
<dd>Search the TeX Live Database of the installation medium, instead of the local installation.</dd> 
<dt><b>--word</b></dt> 
<dd>Restrict the search of package names and descriptions (but not filenames) to match only full words. For example, searching for &quot;table&quot; with this option will not output packages containing the word &quot;tables&quot; (unless they also contain the word &quot;table&quot; on its own).</dd> 
<dt><b>--json</b></dt> 
<dd>Output search results as a JSON hash with two keys: <b>files</b> and <b>packages</b>. For the format of the JSON output see &quot;tlpkg/doc/json-formats.txt&quot;, format definition &quot;TLSEARCH&quot;.</dd>
</dl>  <h3>shell</h3>
<p>Starts an interactive mode, where tlmgr prompts for commands. This can be used directly, or for scripting. The first line of output is &quot;protocol&quot; <i>n</i>, where <i>n</i> is an unsigned number identifying the protocol version (currently 1).</p>
<p>In general, tlmgr actions that can be given on the command line translate to commands in this shell mode. For example, you can say &quot;update --list&quot; to see what would be updated. The TLPDB is loaded the first time it is needed (not at the beginning), and used for the rest of the session.</p>
<p>Besides these actions, a few commands are specific to shell mode:</p>
<dl> 
<dt>protocol</dt> 
<dd>Print &quot;protocol <i>n</i>&quot;, the current protocol version.</dd> 
<dt>help</dt> 
<dd>Print pointers to this documentation.</dd> 
<dt>version</dt> 
<dd>Print tlmgr version information.</dd> 
<dt>quit, end, bye, byebye, EOF</dt> 
<dd>Exit.</dd> 
<dt>restart</dt> 
<dd>Restart &quot;tlmgr shell&quot; with the original command line; most useful when developing &quot;tlmgr&quot;.</dd> 
<dt>load [local|remote]</dt> 
<dd>Explicitly load the local or remote, respectively, TLPDB.</dd> 
<dt>save</dt> 
<dd>Save the local TLPDB, presumably after other operations have changed it.</dd> 
<dt>get [<i>var</i>] =item set [<i>var</i> [<i>val</i>]]</dt> 
<dd>Get the value of <i>var</i>, or set it to <i>val</i>. Possible <i>var</i> names: &quot;debug-translation&quot;, &quot;machine-readable&quot;, &quot;no-execute-actions&quot;, &quot;require-verification&quot;, &quot;verify-downloads&quot;, &quot;repository&quot;, and &quot;prompt&quot;. All except &quot;repository&quot; and &quot;prompt&quot; are booleans, taking values 0 and 1, and behave like the corresponding command line option. The &quot;repository&quot; variable takes a string, and sets the remote repository location. The &quot;prompt&quot; variable takes a string, and sets the current default prompt. <p>If <i>var</i> or then <i>val</i> is not specified, it is prompted for.</p> </dd>
</dl> <h3>show</h3>
<p>Synonym for &quot;info&quot;.</p> <h3>uninstall</h3>
<p>Synonym for remove.</p> <h3>update [<i>option</i>...] [<i>pkg</i>...]</h3>
<p>Updates the packages given as arguments to the latest version available at the installation source. Either &quot;--all&quot; or at least one <i>pkg</i> name must be specified. Options:</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>Update all installed packages except for &quot;tlmgr&quot; itself. If updates to &quot;tlmgr&quot; itself are present, this gives an error, unless also the option &quot;--force&quot; or &quot;--self&quot; is given. (See below.) <p>In addition to updating the installed packages, during the update of a collection the local installation is (by default) synchronized to the status of the collection on the server, for both additions and removals.</p> <p>This means that if a package has been removed on the server (and thus has also been removed from the respective collection), &quot;tlmgr&quot; will remove the package in the local installation. This is called ``auto-remove'' and is announced as such when using the option &quot;--list&quot;. This auto-removal can be suppressed using the option &quot;--no-auto-remove&quot; (not recommended, see option description).</p> <p>Analogously, if a package has been added to a collection on the server that is also installed locally, it will be added to the local installation. This is called ``auto-install'' and is announced as such when using the option &quot;--list&quot;. This auto-installation can be suppressed using the option &quot;--no-auto-install&quot; (also not recommended).</p> <p>An exception to the collection dependency checks (including the auto-installation of packages just mentioned) are those that have been ``forcibly removed'' by you, that is, you called &quot;tlmgr remove --force&quot; on them. (See the &quot;remove&quot; action documentation.) To reinstall any such forcibly removed packages use &quot;--reinstall-forcibly-removed&quot;.</p> <p>To reiterate: automatic removals and additions are entirely determined by comparison of collections. Thus, if you manually install an individual package &quot;foo&quot; which is later removed from the server, &quot;tlmgr&quot; will not notice and will not remove it locally. (It has to be this way, without major rearchitecture work, because the tlpdb does not record the repository from which packages come from.)</p> <p>If you want to exclude some packages from the current update run (e.g., due to a slow link), see the &quot;--exclude&quot; option below.</p> </dd> 
<dt><b>--self</b></dt> 
<dd>Update &quot;tlmgr&quot; itself (that is, the infrastructure packages) if updates to it are present. On Windows this includes updates to the private Perl interpreter shipped inside TeX Live. <p>If this option is given together with either &quot;--all&quot; or a list of packages, then &quot;tlmgr&quot; will be updated first and, if this update succeeds, the new version will be restarted to complete the rest of the updates.</p> <p>In short:</p>  <pre>  tlmgr update --self        # update infrastructure only
  tlmgr update --self --all  # update infrastructure and all packages
  tlmgr update --force --all # update all packages but *not* infrastructure
                             # ... this last at your own risk, not recommended!
    </pre> </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Nothing is actually installed; instead, the actions to be performed are written to the terminal. This is a more detailed report than &quot;--list&quot;.</dd> 
<dt><b>--list</b> [<i>pkg</i>]</dt> 
<dd>Concisely list the packages which would be updated, newly installed, or removed, without actually changing anything. If &quot;--all&quot; is also given, all available updates are listed. If &quot;--self&quot; is given, but not &quot;--all&quot;, only updates to the critical packages (tlmgr, texlive infrastructure, perl on Windows, etc.) are listed. If neither &quot;--all&quot; nor &quot;--self&quot; is given, and in addition no <i>pkg</i> is given, then &quot;--all&quot; is assumed (thus, &quot;tlmgr update --list&quot; is the same as &quot;tlmgr update --list --all&quot;). If neither &quot;--all&quot; nor &quot;--self&quot; is given, but specific package names are given, those packages are checked for updates.</dd> 
<dt><b>--exclude</b> <i>pkg</i></dt> 
<dd>Exclude <i>pkg</i> from the update process. If this option is given more than once, its arguments accumulate. <p>An argument <i>pkg</i> excludes both the package <i>pkg</i> itself and all its related platform-specific packages <i>pkg.ARCH</i>. For example,</p>  <pre>  tlmgr update --all --exclude a2ping
    </pre> <p>will not update &quot;a2ping&quot;, &quot;a2ping.i386-linux&quot;, or any other &quot;a2ping.&quot;<i>ARCH</i> package.</p> <p>If this option specifies a package that would otherwise be a candidate for auto-installation, auto-removal, or reinstallation of a forcibly removed package, &quot;tlmgr&quot; quits with an error message. Excludes are not supported in these circumstances.</p> <p>This option can also be set permanently in the tlmgr config file with the key &quot;update-exclude&quot;.</p> </dd> 
<dt><b>--no-auto-remove</b> [<i>pkg</i>...]</dt> 
<dd>By default, &quot;tlmgr&quot; tries to remove packages in an existing collection which have disappeared on the server, as described above under &quot;--all&quot;. This option prevents such removals, either for all packages (with &quot;--all&quot;), or for just the given <i>pkg</i> names. This can lead to an inconsistent TeX installation, since packages are not infrequently renamed or replaced by their authors. Therefore this is not recommended.</dd> 
<dt><b>--no-auto-install</b> [<i>pkg</i>...]</dt> 
<dd>Under normal circumstances &quot;tlmgr&quot; will install packages which are new on the server, as described above under &quot;--all&quot;. This option prevents any such automatic installation, either for all packages (with &quot;--all&quot;), or the given <i>pkg</i> names. <p>Furthermore, after the &quot;tlmgr&quot; run using this has finished, the packages that would have been auto-installed <i>will be considered as</i> <i>forcibly removed</i>. So, if &quot;foobar&quot; is the only new package on the server, then</p>  <pre>  tlmgr update --all --no-auto-install
    </pre> <p>is equivalent to</p>  <pre>  tlmgr update --all
  tlmgr remove --force foobar
    </pre> <p>Again, since packages are sometimes renamed or replaced, using this option is not recommended.</p> </dd> 
<dt><b>--reinstall-forcibly-removed</b></dt> 
<dd>Under normal circumstances &quot;tlmgr&quot; will not install packages that have been forcibly removed by the user; that is, removed with &quot;remove --force&quot;, or whose installation was prohibited by &quot;--no-auto-install&quot; during an earlier update. <p>This option makes &quot;tlmgr&quot; ignore the forcible removals and re-install all such packages. This can be used to completely synchronize an installation with the server's idea of what is available:</p>  <pre>  tlmgr update --reinstall-forcibly-removed --all
    </pre> </dd> 
<dt><b>--backup</b></dt> 
 
<dt><b>--backupdir</b> <i>directory</i></dt> 
<dd>These two options control the creation of backups of packages <i>before</i> updating; that is, backing up packages as currently installed. If neither option is given, no backup will made. If &quot;--backupdir&quot; is given and specifies a writable directory then a backup will be made in that location. If only &quot;--backup&quot; is given, then a backup will be made to the directory previously set via the &quot;option&quot; action (see below). If both are given then a backup will be made to the specified <i>directory</i>. <p>You can also set options via the &quot;option&quot; action to automatically make backups for all packages, and/or keep only a certain number of backups.</p> <p>&quot;tlmgr&quot; always makes a temporary backup when updating packages, in case of download or other failure during an update. In contrast, the purpose of this &quot;--backup&quot; option is to save a persistent backup in case the actual <i>content</i> of the update causes problems, e.g., introduces an TeX incompatibility.</p> <p>The &quot;restore&quot; action explains how to restore from a backup.</p> </dd> 
<dt><b>--no-depends</b></dt> 
<dd>If you call for updating a package normally all depending packages will also be checked for updates and updated if necessary. This switch suppresses this behavior.</dd> 
<dt><b>--no-depends-at-all</b></dt> 
<dd>See above under install (and beware).</dd> 
<dt><b>--force</b></dt> 
<dd>Force update of normal packages, without updating &quot;tlmgr&quot; itself (unless the &quot;--self&quot; option is also given). Not recommended. <p>Also, &quot;update --list&quot; is still performed regardless of this option.</p> </dd>
</dl>
<p>If the package on the server is older than the package already installed (e.g., if the selected mirror is out of date), &quot;tlmgr&quot; does not downgrade. Also, packages for uninstalled platforms are not installed.</p>
<p>&quot;tlmgr&quot; saves one copy of the main &quot;texlive.tlpdb&quot; file used for an update with a suffix representing the repository url, as in &quot;tlpkg/texlive.tlpdb.main.&quot;<i>long-hash-string</i>. Thus, even when many mirrors are used, only one main &quot;tlpdb&quot; backup is kept. For non-main repositories, which do not generally have (m)any mirrors, no pruning of backups is done.</p>
<p>This action does not automatically add or remove new symlinks in system directories; you need to run &quot;tlmgr&quot; &quot;path&quot; yourself if you are using this feature and want new symlinks added.</p> <h2>CONFIGURATION FILE FOR TLMGR</h2>
<p>&quot;tlmgr&quot; reads two configuration files: one is system-wide, in &quot;TEXMFSYSCONFIG/tlmgr/config&quot;, and the other is user-specific, in &quot;TEXMFCONFIG/tlmgr/config&quot;. The user-specific one is the default for the &quot;conf tlmgr&quot; action. (Run &quot;kpsewhich -var-value=TEXMFSYSCONFIG&quot; or &quot;... TEXMFCONFIG ...&quot; to see the actual directory names.)</p>
<p>A few defaults corresponding to command-line options can be set in these configuration files. In addition, the system-wide file can contain a directive to restrict the allowed actions.</p>
<p>In these config files, empty lines and lines starting with # are ignored. All other lines must look like:</p>

<pre>  key = value
</pre>
<p>where the spaces are optional but the &quot;=&quot; is required.</p>
<p>The allowed keys are:</p>
<dl> 
<dt>&quot;auto-remove =&quot; 0 or 1 (default 1), same as command-line option.</dt> 
 
<dt>&quot;gui-expertmode =&quot; 0 or 1 (default 1). This switches between the full GUI and a simplified GUI with only the most common settings.</dt> 
 
<dt>&quot;gui-lang =&quot; <i>llcode</i>, with a language code value as with the command-line option.</dt> 
 
<dt>&quot;no-checksums =&quot; 0 or 1 (default 0, see below).</dt> 
 
<dt>&quot;persistent-downloads =&quot; 0 or 1 (default 1), same as command-line option.</dt> 
 
<dt>&quot;require-verification =&quot; 0 or 1 (default 0), same as command-line option.</dt> 
 
<dt>&quot;tkfontscale =&quot; <i>floating-point number</i> (default 1.0); scaling factor for fonts in the Tk-based frontends.</dt> 
 
<dt>&quot;update-exclude =&quot; <i>comma-separated list of packages</i> (no spaces allowed). Same as the command line option &quot;--exclude&quot; for the &quot;update&quot; action.</dt> 
 
<dt>&quot;verify-downloads =&quot; 0 or 1 (default 1), same as command-line option.</dt> 

</dl>
<p>The system-wide config file can contain one additional key:</p>
<dl> 
<dt>&quot;allowed-actions =&quot; <i>action1</i>[,<i>action2</i>,...] The value is a comma-separated list (no spaces) of &quot;tlmgr&quot; actions which are allowed to be executed when &quot;tlmgr&quot; is invoked in system mode (that is, without &quot;--usermode&quot;). This allows distributors to include &quot;tlmgr&quot; in their packaging, but allow only a restricted set of actions that do not interfere with their distro package manager. For native TeX Live installations, it doesn't make sense to set this.</dt> 

</dl>
<p>Finally, the &quot;no-checksums&quot; key needs more explanation. By default, package checksums computed and stored on the server (in the TLPDB) are compared to checksums computed locally after downloading. &quot;no-checksums&quot; disables this process. The checksum algorithm is SHA-512. Your system must have one of (looked for in this order) the Perl &quot;Digest::SHA&quot; module, the &quot;openssl&quot; program (&lt;https://openssl.org&gt;), the &quot;sha512sum&quot; program (from GNU Coreutils, &lt;https://www.gnu.org/software/coreutils&gt;), or finally the &quot;shasum&quot; program (just to support old Macs). If none of these are available, a warning is issued and &quot;tlmgr&quot; proceeds without checking checksums. &quot;no-checksums&quot; avoids the warning. (Incidentally, other SHA implementations, such as the pure Perl and pure Lua modules, are much too slow to be usable in our context.)</p> <h2>CRYPTOGRAPHIC VERIFICATION</h2>
<p>&quot;tlmgr&quot; and &quot;install-tl&quot; perform cryptographic verification if possible. If verification is performed and successful, the programs report &quot;(verified)&quot; after loading the TLPDB; otherwise, they report &quot;(not verified)&quot;. But either way, by default the installation and/or updates proceed normally.</p>
<p>If a program named &quot;gpg&quot; is available (that is, found in &quot;PATH&quot;), by default cryptographic signatures will be checked: we require the main repository be signed, but not any additional repositories. If &quot;gpg&quot; is not available, by default signatures are not checked and no verification is carried out, but &quot;tlmgr&quot; still proceeds normally.</p>
<p>The behavior of the verification can be controlled by the command line and config file option &quot;verify-repo&quot; which takes one of the following values: &quot;none&quot;, &quot;main&quot;, or &quot;all&quot;. With &quot;none&quot;, no verification whatsoever is attempted. With &quot;main&quot; (the default) verification is required only for the main repository, and only if &quot;gpg&quot; is available; though attempted for all, missing signatures of subsidiary repositories will not result in an error. Finally, in the case of &quot;all&quot;, &quot;gpg&quot; must be available and all repositories need to be signed.</p>
<p>In all cases, if a signature is checked and fails to verify, an error is raised.</p>
<p>Cryptographic verification requires checksum checking (described just above) to succeed, and a working GnuPG (&quot;gpg&quot;) program (see below for search method). Then, unless cryptographic verification has been disabled, a signature file (&quot;texlive.tlpdb.*.asc&quot;) of the checksum file is downloaded and the signature verified. The signature is created by the TeX Live Distribution GPG key 0x0D5E5D9106BAB6BC, which in turn is signed by Karl Berry's key 0x0716748A30D155AD and Norbert Preining's key 0x6CACA448860CDC13. All of these keys are obtainable from the standard key servers.</p>
<p>Additional trusted keys can be added using the &quot;key&quot; action.</p> <h3>Configuration of GnuPG invocation</h3>
<p>The executable used for GnuPG is searched as follows: If the environment variable &quot;TL_GNUPG&quot; is set, it is tested and used; otherwise &quot;gpg&quot; is checked; finally &quot;gpg2&quot; is checked.</p>
<p>Further adaptation of the &quot;gpg&quot; invocation can be made using the two environment variables &quot;TL_GNUPGHOME&quot;, which is passed to &quot;gpg&quot; as the value for &quot;--homedir&quot;, and &quot;TL_GNUPGARGS&quot;, which replaces the default options &quot;--no-secmem-warning --no-permission-warning&quot;.</p> <h2>USER MODE</h2>
<p>&quot;tlmgr&quot; provides a restricted way, called ``user mode'', to manage arbitrary texmf trees in the same way as the main installation. For example, this allows people without write permissions on the installation location to update/install packages into a tree of their own.</p>
<p>&quot;tlmgr&quot; is switched into user mode with the command line option &quot;--usermode&quot;. It does not switch automatically, nor is there any configuration file setting for it. Thus, this option has to be explicitly given every time user mode is to be activated.</p>
<p>This mode of &quot;tlmgr&quot; works on a user tree, by default the value of the &quot;TEXMFHOME&quot; variable. This can be overridden with the command line option &quot;--usertree&quot;. In the following when we speak of the user tree we mean either &quot;TEXMFHOME&quot; or the one given on the command line.</p>
<p>Not all actions are allowed in user mode; &quot;tlmgr&quot; will warn you and not carry out any problematic actions. Currently not supported (and probably will never be) is the &quot;platform&quot; action. The &quot;gui&quot; action is currently not supported, but may be in a future release.</p>
<p>Some &quot;tlmgr&quot; actions don't need any write permissions and thus work the same in user mode and normal mode. Currently these are: &quot;check&quot;, &quot;help&quot;, &quot;list&quot;, &quot;print-platform&quot;, &quot;print-platform-info&quot;, &quot;search&quot;, &quot;show&quot;, &quot;version&quot;.</p>
<p>On the other hand, most of the actions dealing with package management do need write permissions, and thus behave differently in user mode, as described below: &quot;install&quot;, &quot;update&quot;, &quot;remove&quot;, &quot;option&quot;, &quot;paper&quot;, &quot;generate&quot;, &quot;backup&quot;, &quot;restore&quot;, &quot;uninstall&quot;, &quot;symlinks&quot;.</p>
<p>Before using &quot;tlmgr&quot; in user mode, you have to set up the user tree with the &quot;init-usertree&quot; action. This creates <i>usertree</i>&quot;/web2c&quot; and <i>usertree</i>&quot;/tlpkg/tlpobj&quot;, and a minimal <i>usertree</i>&quot;/tlpkg/texlive.tlpdb&quot;. At that point, you can tell &quot;tlmgr&quot; to do the (supported) actions by adding the &quot;--usermode&quot; command line option.</p>
<p>In user mode the file <i>usertree</i>&quot;/tlpkg/texlive.tlpdb&quot; contains only the packages that have been installed into the user tree using &quot;tlmgr&quot;, plus additional options from the ``virtual'' package &quot;00texlive.installation&quot; (similar to the main installation's &quot;texlive.tlpdb&quot;).</p>
<p>All actions on packages in user mode can only be carried out on packages that are known as &quot;relocatable&quot;. This excludes all packages containing executables and a few other core packages. Of the 2500 or so packages currently in TeX Live the vast majority are relocatable and can be installed into a user tree.</p>
<p>Description of changes of actions in user mode:</p> <h3>User mode install</h3>
<p>In user mode, the &quot;install&quot; action checks that the package and all dependencies are all either relocated or already installed in the system installation. If this is the case, it unpacks all containers to be installed into the user tree (to repeat, that's either &quot;TEXMFHOME&quot; or the value of &quot;--usertree&quot;) and add the respective packages to the user tree's &quot;texlive.tlpdb&quot; (creating it if need be).</p>
<p>Currently installing a collection in user mode installs all dependent packages, but in contrast to normal mode, does <i>not</i> install dependent collections. For example, in normal mode &quot;tlmgr install collection-context&quot; would install &quot;collection-basic&quot; and other collections, while in user mode, <i>only</i> the packages mentioned in &quot;collection-context&quot; are installed.</p>
<p>If a package shipping map files is installed in user mode, a backup of the user's &quot;updmap.cfg&quot; in &quot;USERTREE/web2c/&quot; is made, and then this file regenerated from the list of installed packages.</p> <h3>User mode backup, restore, remove, update</h3>
<p>In user mode, these actions check that all packages to be acted on are installed in the user tree before proceeding; otherwise, they behave just as in normal mode.</p> <h3>User mode generate, option, paper</h3>
<p>In user mode, these actions operate only on the user tree's configuration files and/or &quot;texlive.tlpdb&quot;.</p> <h3>User mode logs</h3>
<p>In user mode, &quot;tlmgr.log&quot; and &lt;tlmgr-commands.log&gt; are written in the &quot;TEXMFVAR/web2c/&quot; directlry instead of &quot;TEXMFSYSVAR/web2c/&quot;.</p> <h2>MULTIPLE REPOSITORIES</h2>
<p>The main TeX Live repository contains a vast array of packages. Nevertheless, additional local repositories can be useful to provide locally-installed resources, such as proprietary fonts and house styles. Also, alternative package repositories distribute packages that cannot or should not be included in TeX Live, for whatever reason.</p>
<p>The simplest and most reliable method is to temporarily set the installation source to any repository (with the &quot;-repository&quot; or &quot;option repository&quot; command line options), and perform your operations.</p>
<p>When you are using multiple repositories over a sustained length of time, however, explicitly switching between them becomes inconvenient. Thus, it's possible to tell &quot;tlmgr&quot; about additional repositories you want to use. The basic command is &quot;tlmgr repository add&quot;. The rest of this section explains further.</p>
<p>When using multiple repositories, one of them has to be set as the main repository, which distributes most of the installed packages. When you switch from a single repository installation to a multiple repository installation, the previous sole repository will be set as the main repository.</p>
<p>By default, even if multiple repositories are configured, packages are <i>still</i> <i>only</i> installed from the main repository. Thus, simply adding a second repository does not actually enable installation of anything from there. You also have to specify which packages should be taken from the new repository, by specifying so-called ``pinning'' rules, described next.</p> <h3>Pinning</h3>
<p>When a package &quot;foo&quot; is pinned to a repository, a package &quot;foo&quot; in any other repository, even if it has a higher revision number, will not be considered an installable candidate.</p>
<p>As mentioned above, by default everything is pinned to the main repository. Let's now go through an example of setting up a second repository and enabling updates of a package from it.</p>
<p>First, check that we have support for multiple repositories, and have only one enabled (as is the case by default):</p>

<pre> $ tlmgr repository list
 List of repositories (with tags if set):
   /var/www/norbert/tlnet
</pre>
<p>Ok. Let's add the &quot;tlcontrib&quot; repository (this is a real repository hosted at &lt;http://contrib.texlive.info&gt;) with the tag &quot;tlcontrib&quot;:</p>

<pre> $ tlmgr repository add http://contrib.texlive.info/current tlcontrib
</pre>
<p>Check the repository list again:</p>

<pre> $ tlmgr repository list
 List of repositories (with tags if set):
    http://contrib.texlive.info/current (tlcontrib)
    /var/www/norbert/tlnet (main)
</pre>
<p>Now we specify a pinning entry to get the package &quot;classico&quot; from &quot;tlcontrib&quot;:</p>

<pre> $ tlmgr pinning add tlcontrib classico
</pre>
<p>Check that we can find &quot;classico&quot;:</p>

<pre> $ tlmgr show classico
 package:     classico
 ...
 shortdesc:   URW Classico fonts
 ...
</pre>
<p>- install &quot;classico&quot;:</p>

<pre> $ tlmgr install classico
 tlmgr: package repositories:
 ...
 [1/1,  ??:??/??:??] install: classico @tlcontrib [737k]
</pre>
<p>In the output here you can see that the &quot;classico&quot; package has been installed from the &quot;tlcontrib&quot; repository (@tlcontrib).</p>
<p>Finally, &quot;tlmgr pinning&quot; also supports removing certain or all packages from a given repository:</p>

<pre>  $ tlmgr pinning remove tlcontrib classico # remove just classico
  $ tlmgr pinning remove tlcontrib --all    # take nothing from tlcontrib
</pre>
<p>A summary of &quot;tlmgr pinning&quot; actions is given above.</p> <h2>GUI FOR TLMGR</h2>
<p>The graphical user interface for &quot;tlmgr&quot; requires Perl/Tk &lt;https://search.cpan.org/search?query=perl%2Ftk&gt;. For Unix-based systems Perl/Tk (as well as Perl of course) has to be installed outside of TL. &lt;https://tug.org/texlive/distro.html#perltk&gt; has a list of invocations for some distros. For Windows the necessary modules are no longer shipped within TeX Live, so you'll have to have an external Perl available that includes them.</p>
<p>We are talking here about the GUI built into tlmgr itself, not about the other tlmgr GUIs, which are: tlshell (Tcl/Tk-based), tlcockpit (Java-based) and, only on Macs, TeX Live Utility. These are invoked as separate programs.</p>
<p>The GUI mode of tlmgr is started with the invocation &quot;tlmgr gui&quot;; assuming Tk is loadable, the graphical user interface will be shown. The main window contains a menu bar, the main display, and a status area where messages normally shown on the console are displayed.</p>
<p>Within the main display there are three main parts: the &quot;Display configuration&quot; area, the list of packages, and the action buttons.</p>
<p>Also, at the top right the currently loaded repository is shown; this also acts as a button and when clicked will try to load the default repository. To load a different repository, see the &quot;tlmgr&quot; menu item.</p>
<p>Finally, the status area at the bottom of the window gives additional information about what is going on.</p> <h3>Main display</h3>
<p><i>Display configuration area</i></p>
<p>The first part of the main display allows you to specify (filter) which packages are shown. By default, all are shown. Changes here are reflected right away.</p>
<dl> 
<dt>Status</dt> 
<dd>Select whether to show all packages (the default), only those installed, only those <i>not</i> installed, or only those with update available.</dd> 
<dt>Category</dt> 
<dd>Select which categories are shown: packages, collections, and/or schemes. These are briefly explained in the &quot;DESCRIPTION&quot; section above.</dd> 
<dt>Match</dt> 
<dd>Select packages matching for a specific pattern. By default, this searches both descriptions and filenames. You can also select a subset for searching.</dd> 
<dt>Selection</dt> 
<dd>Select packages to those selected, those not selected, or all. Here, ``selected'' means that the checkbox in the beginning of the line of a package is ticked.</dd> 
<dt>Display configuration buttons</dt> 
<dd>To the right there are three buttons: select all packages, select none (a.k.a. deselect all), and reset all these filters to the defaults, i.e., show all available.</dd>
</dl>
<p><i>Package list area</i></p>
<p>The second are of the main display lists all installed packages. If a repository is loaded, those that are available but not installed are also listed.</p>
<p>Double clicking on a package line pops up an informational window with further details: the long description, included files, etc.</p>
<p>Each line of the package list consists of the following items:</p>
<dl> 
<dt>a checkbox</dt> 
<dd>Used to select particular packages; some of the action buttons (see below) work only on the selected packages.</dd> 
<dt>package name</dt> 
<dd>The name (identifier) of the package as given in the database.</dd> 
<dt>local revision (and version)</dt> 
<dd>If the package is installed the TeX Live revision number for the installed package will be shown. If there is a catalogue version given in the database for this package, it will be shown in parentheses. However, the catalogue version, unlike the TL revision, is not guaranteed to reflect what is actually installed.</dd> 
<dt>remote revision (and version)</dt> 
<dd>If a repository has been loaded the revision of the package in the repository (if present) is shown. As with the local column, if a catalogue version is provided it will be displayed. And also as with the local column, the catalogue version may be stale.</dd> 
<dt>short description</dt> 
<dd>The short description of the package.</dd>
</dl>
<p><i>Main display action buttons</i></p>
<p>Below the list of packages are several buttons:</p>
<dl> 
<dt>Update all installed</dt> 
<dd>This calls &quot;tlmgr update --all&quot;, i.e., tries to update all available packages. Below this button is a toggle to allow reinstallation of previously removed packages as part of this action. <p>The other four buttons only work on the selected packages, i.e., those where the checkbox at the beginning of the package line is ticked.</p> </dd> 
<dt>Update</dt> 
<dd>Update only the selected packages.</dd> 
<dt>Install</dt> 
<dd>Install the selected packages; acts like &quot;tlmgr install&quot;, i.e., also installs dependencies. Thus, installing a collection installs all its constituent packages.</dd> 
<dt>Remove</dt> 
<dd>Removes the selected packages; acts like &quot;tlmgr remove&quot;, i.e., it will also remove dependencies of collections (but not dependencies of normal packages).</dd> 
<dt>Backup</dt> 
<dd>Makes a backup of the selected packages; acts like &quot;tlmgr backup&quot;. This action needs the option &quot;backupdir&quot; set (see &quot;Options -&quot; General&gt;).</dd>
</dl> <h3>Menu bar</h3>
<p>The following entries can be found in the menu bar:</p>
<dl> 
<dt>&quot;tlmgr&quot; menu</dt> 
<dd>The items here load various repositories: the default as specified in the TeX Live database, the default network repository, the repository specified on the command line (if any), and an arbitrarily manually-entered one. Also has the so-necessary &quot;quit&quot; operation.</dd> 
<dt>&quot;Options menu&quot;</dt> 
<dd>Provides access to several groups of options: &quot;Paper&quot; (configuration of default paper sizes), &quot;Platforms&quot; (only on Unix, configuration of the supported/installed platforms), &quot;GUI Language&quot; (select language used in the GUI interface), and &quot;General&quot; (everything else). <p>Several toggles are also here. The first is &quot;Expert options&quot;, which is set by default. If you turn this off, the next time you start the GUI a simplified screen will be shown that display only the most important functionality. This setting is saved in the configuration file of &quot;tlmgr&quot;; see &quot;CONFIGURATION FILE FOR TLMGR&quot; for details.</p> <p>The other toggles are all off by default: for debugging output, to disable the automatic installation of new packages, and to disable the automatic removal of packages deleted from the server. Playing with the choices of what is or isn't installed may lead to an inconsistent TeX Live installation; e.g., when a package is renamed.</p> </dd> 
<dt>&quot;Actions menu&quot;</dt> 
<dd>Provides access to several actions: update the filename database (aka &quot;ls-R&quot;, &quot;mktexlsr&quot;, &quot;texhash&quot;), rebuild all formats (&quot;fmtutil-sys --all&quot;), update the font map database (&quot;updmap-sys&quot;), restore from a backup of a package, and use of symbolic links in system directories (not on Windows). <p>The final action is to remove the entire TeX Live installation (also not on Windows).</p> </dd> 
<dt>&quot;Help menu&quot;</dt> 
<dd>Provides access to the TeX Live manual (also on the web at &lt;https://tug.org/texlive/doc.html&gt;) and the usual ``About'' box.</dd>
</dl> <h3>GUI options</h3>
<p>Some generic Perl/Tk options can be specified with &quot;tlmgr gui&quot; to control the display:</p>
<dl> 
<dt>&quot;-background&quot; <i>color</i></dt> 
<dd>Set background color.</dd> 
<dt>&quot;-font &quot;&quot; <i>fontname</i> <i>fontsize</i> &quot;&quot;&quot;</dt> 
<dd>Set font, e.g., &quot;tlmgr gui -font &quot;helvetica 18&quot;&quot;. The argument to &quot;-font&quot; must be quoted, i.e., passed as a single string.</dd> 
<dt>&quot;-foreground&quot; <i>color</i></dt> 
<dd>Set foreground color.</dd> 
<dt>&quot;-geometry&quot; <i>geomspec</i></dt> 
<dd>Set the X geometry, e.g., &quot;tlmgr gui -geometry 1024x512-0+0&quot; creates the window of (approximately) the given size in the upper-right corner of the display.</dd> 
<dt>&quot;-xrm&quot; <i>xresource</i></dt> 
<dd>Pass the arbitrary X resource string <i>xresource</i>.</dd>
</dl>
<p>A few other obscure options are recognized but not mentioned here. See the Perl/Tk documentation (&lt;https://search.cpan.org/perldoc?Tk&gt;) for the complete list, and any X documentation for general information.</p> <h2>MACHINE-READABLE OUTPUT</h2>
<p>With the &quot;--machine-readable&quot; option, &quot;tlmgr&quot; writes to stdout in the fixed line-oriented format described here, and the usual informational messages for human consumption are written to stderr (normally they are written to stdout). The idea is that a program can get all the information it needs by reading stdout.</p>
<p>Currently this option only applies to the update, install, and &quot;option&quot; actions.</p> <h3>Machine-readable &quot;update&quot; and &quot;install&quot; output</h3>
<p>The output format is as follows:</p>

<pre>  fieldname &quot;\t&quot; value
  ...
  &quot;end-of-header&quot;
  pkgname status localrev serverrev size runtime esttot
  ...
  &quot;end-of-updates&quot;
  other output from post actions, not in machine readable form
</pre>
<p>The header section currently has two fields: &quot;location-url&quot; (the repository source from which updates are being drawn), and &quot;total-bytes&quot; (the total number of bytes to be downloaded).</p>
<p>The <i>localrev</i> and <i>serverrev</i> fields for each package are the revision numbers in the local installation and server repository, respectively. The <i>size</i> field is the number of bytes to be downloaded, i.e., the size of the compressed tar file for a network installation, not the unpacked size. The runtime and esttot fields are only present for updated and auto-install packages, and contain the currently passed time since start of installation/updates and the estimated total time.</p>
<p>Line endings may be either LF or CRLF depending on the current platform.</p>
<dl> 
<dt>&quot;location-url&quot; <i>location</i></dt> 
<dd>The <i>location</i> may be a url (including &quot;file:///foo/bar/...&quot;), or a directory name (&quot;/foo/bar&quot;). It is the package repository from which the new package information was drawn.</dd> 
<dt>&quot;total-bytes&quot; <i>count</i></dt> 
<dd>The <i>count</i> is simply a decimal number, the sum of the sizes of all the packages that need updating or installing (which are listed subsequently).</dd>
</dl>
<p>Then comes a line with only the literal string &quot;end-of-header&quot;.</p>
<p>Each following line until a line with literal string &quot;end-of-updates&quot; reports on one package. The fields on each line are separated by a tab. Here are the fields.</p>
<dl> 
<dt><i>pkgname</i></dt> 
<dd>The TeX Live package identifier, with a possible platform suffix for executables. For instance, &quot;pdftex&quot; and &quot;pdftex.i386-linux&quot; are given as two separate packages, one on each line.</dd> 
<dt><i>status</i></dt> 
<dd>The status of the package update. One character, as follows:</dd>
</dl> <dl> 
<dt>&quot;d&quot;</dt> 
<dd>The package was removed on the server.</dd> 
<dt>&quot;f&quot;</dt> 
<dd>The package was removed in the local installation, even though a collection depended on it. (E.g., the user ran &quot;tlmgr remove --force&quot;.)</dd> 
<dt>&quot;u&quot;</dt> 
<dd>Normal update is needed.</dd> 
<dt>&quot;r&quot;</dt> 
<dd>Reversed non-update: the locally-installed version is newer than the version on the server.</dd> 
<dt>&quot;a&quot;</dt> 
<dd>Automatically-determined need for installation, the package is new on the server and is (most probably) part of an installed collection.</dd> 
<dt>&quot;i&quot;</dt> 
<dd>Package will be installed and isn't present in the local installation (action install).</dd> 
<dt>&quot;I&quot;</dt> 
<dd>Package is already present but will be reinstalled (action install).</dd>
</dl> 
<dl> 
<dt><i>localrev</i></dt> 
<dd>The revision number of the installed package, or &quot;-&quot; if it is not present locally.</dd> 
<dt><i>serverrev</i></dt> 
<dd>The revision number of the package on the server, or &quot;-&quot; if it is not present on the server.</dd> 
<dt><i>size</i></dt> 
<dd>The size in bytes of the package on the server. The sum of all the package sizes is given in the &quot;total-bytes&quot; header field mentioned above.</dd> 
<dt><i>runtime</i></dt> 
<dd>The run time since start of installations or updates.</dd> 
<dt><i>esttot</i></dt> 
<dd>The estimated total time.</dd> 
<dt><i>tag</i></dt> 
<dd>In the case of a virtual database (multiple repositories), the tag of the repository providing the package; &quot;-&quot; otherwise.</dd> 
<dt><i>lcatv</i></dt> 
<dd>The catalogue (CTAN) version of the installed package, or &quot;-&quot; if not available.</dd> 
<dt><i>rcatv</i></dt> 
<dd>The catalogue (CTAN) version of the package on the server, or &quot;-&quot; if not available.</dd>
</dl>
<p>The catalogue version fields (<i>lcatv</i> and <i>rcatv</i>) are only populated in machine-readable mode, since the catalogue data is loaded on demand; a plain &quot;tlmgr update&quot; does not report them. The number of fields on each line is stable regardless: consumers may rely on there always being ten tab-separated fields, with &quot;-&quot; used for any that are unavailable.</p> <h3>Machine-readable &quot;option&quot; output</h3>
<p>The output format is as follows:</p>

<pre>  key &quot;\t&quot; value
</pre>
<p>If a value is not saved in the database the string &quot;(not set)&quot; is shown.</p>
<p>If you are developing a program that uses this output, and find that changes would be helpful, do not hesitate to write the mailing list.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>&quot;tlmgr&quot; uses many of the standard TeX environment variables, as reported by, e.g., &quot;tlmgr conf&quot; (&quot;conf&quot;).</p>
<p>In addition, for ease in scripting and debugging, &quot;tlmgr&quot; looks for the following environment variables. These are not of interest for normal user installations.</p>
<dl> 
<dt>&quot;TEXLIVE_COMPRESSOR&quot;</dt> 
<dd>This variable allows selecting a different compressor program for backups and intermediate rollback containers. The order of selection is:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If the environment variable &quot;TEXLIVE_COMPRESSOR&quot; is defined, use it; abort if it doesn't work. Possible values: &quot;lz4&quot;, &quot;gzip&quot;, &quot;xz&quot;. The necessary options are added internally.</dd> 
<dt>2.</dt> 
<dd>If lz4 is available (either from the system or TL) and working, use that.</dd> 
<dt>3.</dt> 
<dd>If gzip is available (from the system) and working, use that.</dd> 
<dt>4.</dt> 
<dd>If xz is available (either from the system or TL) and working, use that.</dd>
</dl> <p>lz4 and gzip are faster in creating tlmgr's local backups, hence they are preferred. The unconditional use of xz for the tlnet containers is unaffected, to minimize download sizes.</p> <dl> 
<dt>&quot;TEXLIVE_DOWNLOADER&quot;</dt> 
 
<dt>&quot;TL_DOWNLOAD_PROGRAM&quot;</dt> 
 
<dt>&quot;TL_DOWNLOAD_ARGS&quot;</dt> 
<dd>These options allow selecting different download programs then the ones automatically selected by the installer. The order of selection is:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If the environment variable &quot;TEXLIVE_DOWNLOADER&quot; is defined, use it; abort if the specified program doesn't work. Possible values: &quot;lwp&quot;, &quot;curl&quot;, &quot;wget&quot;. The necessary options are added internally.</dd> 
<dt>2.</dt> 
<dd>If the environment variable &quot;TL_DOWNLOAD_PROGRAM&quot; is defined (can be any value), use it together with &quot;TL_DOWNLOAD_ARGS&quot;; abort if it doesn't work.</dd> 
<dt>3.</dt> 
<dd>If LWP is available and working, use that (by far the most efficient method, as it supports persistent downloads).</dd> 
<dt>4.</dt> 
<dd>If curl is available (from the system) and working, use that.</dd> 
<dt>5.</dt> 
<dd>If wget is available (either from the system or TL) and working, use that.</dd>
</dl> <p>TL provides &quot;wget&quot; binaries for platforms where necessary, so some download method should always be available.</p> <dl> 
<dt>&quot;TEXLIVE_PREFER_OWN&quot;</dt> 
<dd>By default, compression and download programs provided by the system, i.e., found along &quot;PATH&quot; are preferred over those shipped with TeX Live. <p>This can create problems with systems that are too old, and so can be overridden by setting the environment variable &quot;TEXLIVE_PREFER_OWN&quot; to 1. In this case, executables shipped with TL will be preferred.</p> <p>Extra compression/download programs not provided by TL, such as gzip, lwp, and curl, are still checked for on the system and used if available, per the above. &quot;TEXLIVE_PREFER_OWN&quot; only applies when the program being checked for is shipped with TL, namely the lz4 and xz compressors and wget downloader.</p> <p>Exception: on Windows, the &quot;tar.exe&quot; shipped with TL is always used, regardless of any setting.</p> </dd>
</dl> <h2>AUTHORS AND COPYRIGHT</h2>
<p>This script and its documentation were written for the TeX Live distribution (&lt;https://tug.org/texlive&gt;) and both are licensed under the GNU General Public License Version 2 or later.</p>
<p>$Id: tlmgr.pl 79591 2026-07-05 11:56:20Z preining $</p>
