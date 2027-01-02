---
title: "0install(1)"
name: "0install"
section: "1"
letter: "0"
url: "/docs/linux/man/1-0install/"
description: "0install – a decentralised software installation system"
---

<p>0install – a decentralised software installation system</p>
 <h2>SYNOPSIS</h2>
<h3>Downloading and running:</h3><p>0install select URI</p><p>0install download URI</p><p>0install run URI [ARG]...</p><p>0install update URI</p><h3>Applications:</h3><p>0install add NAME URI</p><p>0install show NAME</p><p>0install update NAME</p><p>0install whatchanged NAME</p><p>0install destroy NAME</p><h3>Other commands:</h3><p>0install config [NAME [VALUE]]</p><p>0install import FEED</p><p>0install list PATTERN</p><p>0install search QUERY</p><p>0install add-feed [INTERFACE] FEED</p><p>0install remove-feed [INTERFACE] FEED</p><p>0install list-feeds URI</p><p>0install man COMMAND</p><p>0install digest DIRECTORY | ARCHIVE [EXTRACT]</p><p>0install store ...</p><p>0install slave</p><h2>DESCRIPTION</h2>
<p>Zero Install is a decentralised cross-distribution software installation system. Programs and libraries are identified by URIs, and there is no need for a central repository. Zero Install ensures that packages cannot conflict with each other and that programs can be shared between mutually untrusting users. See the web-site for more information:</p>
<p>http://0install.net/</p>
<p>The simplest case is to ask 0install to run a program, given its URI. For example:</p>
<p><b>0install run http://rox.sourceforge.net/2005/interfaces/Edit</b></p>

<p>The first time you do this, details about available versions of the program are downloaded and cached, along with details about any libraries it depends on.</p>
<p>Zero Install will run a solver to select the best version of each component to use. For example, it will select binaries that are compatible with your CPU and operating system, in your preferred language, and marked &quot;stable&quot; (by default).</p>
<p>If $DISPLAY is set, 0install will display a window where you can confirm (or change) the selected versions.</p>
<p>It will then download the corresponding archives for those versions and store them in the cache too. Each package unpacks to its own directory.</p>
<p>Finally, 0install will launch the program, setting environment variables to let it locate its libraries.</p>
 <h2>GLOBAL OPTIONS</h2>
<p>The first non-option argument to 0install is the particular sub-command you want to perform; these are described in detail in the next section.</p>
<p>However, there are some options that apply to all operations. These are:</p>

<dl> 
<dt><b>-c</b>, <b>--console</b></dt> 
<dd>Never use the GUI. Normally, 0install switches to graphical mode if it needs to download anything from the network (unless DISPLAY is not set).  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not save any changes to disk, and do not actually run the program. Instead, just print out the changes that would have been made. Note that, as 0install is a very safe system, there is generally no need to use this option. However, it can be useful as a learning aid or for testing.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help text.  </dd> 
<dt><b>-o</b>, <b>--offline</b></dt> 
<dd>Run in off-line mode, overriding the default setting. This prevents 0install from checking for updates, and from downloading updates even if it knows about them.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>More verbose output. Use twice for even more verbose output.  </dd> 
<dt><b>--with-store=DIR</b></dt> 
<dd>Append a directory to the list of implementation caches. Each sub-directory of DIR contains the contents of one version of a program or library.  </dd>
</dl> <h2>SUB-COMMANDS</h2> <h3>0install select [OPTIONS] URI</h3>
<p>Select a version of the program identified by URI, and compatible versions of all of its dependencies. The information about available versions is downloaded if it's not yet in the cache.</p>

<p>The URI can be an HTTP URL, such as `http://site/program.xml' or a local path name like `file:///path/to/program.xml'.</p>

<p>For HTTP URLs, the remote file is a signed XML document. If the key is not known and trusted, you will be prompted to accept it first. Local feed files are not signed (any signature will be ignored).</p>

<p>You can also specify a local selections document, as created previously using the <b>--xml</b> option, rather than a feed. In that case, 0install simply uses those versions without running the solver.</p>

<p>After selecting (but not downloading) a set of versions, the selection is displayed in a human-readable format. Use <b>--xml</b> to get machine-readable output.</p>

<p>If a set of versions cannot be selected using the cached information, 0install will check for updates first.</p>

<p>If a set of versions can be selected based on the currently-cached information, but that information is getting stale, 0install will immediately return the current selection and will also start a background process to check for updates. The `freshness' configuration setting controls when cached information is considered to be stale.</p>

<p>Options for select:</p>

<dl> 
<dt><b>--before=VERSION</b></dt> 
<dd>Select a version earlier than VERSION (i.e. force the use of an old version of the program). You can only restrict the version of the program itself using this option, not the version of any dependencies.  </dd> 
<dt><b>--command=COMMAND</b></dt> 
<dd>Some programs provide multiple commands. This selects which one you want. Common values are `run' (the default), `test' (used by 0test) and `compile' (used by 0compile). You can also use <b>--command=&quot;&quot;</b> if you don't want to run any command (for example, if the package contains data rather than a program).  </dd> 
<dt><b>--may-compile</b></dt> 
<dd>Treat every source implementation as a potential binary. This can be used to find what needs to be compiled to run a program. Currently this is only available for &quot;0install select&quot;.  </dd> 
<dt><b>--message=MESSAGE</b></dt> 
<dd>If we show a dialog box for the download, display MESSAGE to the user to explain why the download is needed.  </dd> 
<dt><b>--not-before=VERSION</b></dt> 
<dd>The selected version must not be earlier than VERSION. e.g. if you want to run version 2.0 or later, use <b>--not-before=2.0</b>.  </dd> 
<dt><b>--refresh</b></dt> 
<dd>Download a fresh copy of all used feeds before selecting. Normally, cached copies will be used if available (checking for updates later, in the background).  </dd> 
<dt><b>--source</b></dt> 
<dd>Select source code rather than a binary. This is used internally by `0compile'.  </dd> 
<dt><b>--version=RANGE</b></dt> 
<dd>Require a version of the main program within the given range. This can be a simple number (e.g. <b>--version=2.3</b>) or a range (e.g. <b>--version=2.3..!2.7</b>). For ranges, either end may be omitted. The &quot;!&quot; indicates that the range excludes the final value. Alternatives can be separated by &quot;|&quot;, e.g. &quot;2.6..!3 | 3.2..&quot; (allows 2.6, 2.7, 3.2, etc, but not 2.5 or 3.0). <p>You can also force a particular implementation by its ID, using the syntax &quot;=FEED/ID&quot;. ID must be escaped: Letters, digits, '-', '.', and characters &gt; 127 stay as they are; &quot;/&quot; becomes &quot;__&quot;; and other characters become &quot;_code_&quot;, where code is the lowercase hex value of the byte.</p>  </dd> 
<dt><b>--version-for=URI RANGE</b></dt> 
<dd>Specifies the range (as for <b>--version</b>) for any library or sub-component. If <b>URI</b> is the URI of the main program then this is equivalent to using <b>--version</b>.  </dd> 
<dt><b>--xml</b></dt> 
<dd>Print the set of chosen implementations as an XML document to stdout. This can be used later with the `download' and `run' sub-commands.   </dd>
</dl>
<p>`select' returns an exit status of zero if it selected a set of versions, and a status of 1 if it could not find a consistent set.</p>

 <h3>0install download [OPTIONS] URI</h3>
<p>This behaves similarly to `0install select', except that it also downloads the selected versions if they are not already cached. Unlike `select', it does not print the selected versions by default.</p>
<p>All options for `select' can also be used for `download'. In addition, these options are available:</p>

<dl> 
<dt><b>--show</b></dt> 
<dd>Print the selected versions in a human-readable format to stdout.  </dd>
</dl>
<p>`download' returns an exit status of zero if it selected a suitable set of versions and they are now all downloaded and in the cache. It returns a status of 1 otherwise.</p>

 <h3>0install run [OPTIONS] URI [ARGS]</h3>
<p>This behaves similarly to `0install download', except that it also runs the program after ensuring it is in the cache.</p>

<p>To avoid having to keep typing the full URI, use the `0install add' command to create shortcuts to run your programs.</p>

<p>All options for `select' can also be used for `run' except for <b>--xml</b>. In addition, these options are available:</p>

<dl> 
<dt><b>-m</b>, <b>--main=MAIN</b></dt> 
<dd>Run the specified executable instead of the default. If MAIN starts with '/' then the path is relative to the implementation's top-level directory, whereas otherwise it is relative to the directory containing the default MAIN program. For example, if the default MAIN is <b>bin/svn</b> then using <b>--main=svnadmin</b> will run <b>.../bin/svnadmin</b> instead. This option has been largely superseded by the newer <b>--command</b> option.  </dd> 
<dt><b>-w</b>, <b>--wrapper=WRAPPER</b></dt> 
<dd>Instead of executing the chosen program directly, run <b>WRAPPER PROGRAM ARGS</b>. This is useful for running debuggers and tracing tools on the program (rather than on 0install!). Note that the wrapper is executed in the environment selected by the program; hence, this mechanism cannot be used for sandboxing. See the DEBUGGING section below.  </dd>
</dl>
<p>Note that any options after `URI' will be passed to the program being run rather than being interpreted by 0install.</p>

<p>`run' returns an exit status of 1 if the download step failed. Otherwise, the exit status will be the exit status of the program being run.</p>
 <h3>0install update [OPTIONS] URI</h3>
<p>Check for updates to the program and download them if found. This is similar to <b>0install download --refresh</b>, except that it prints information about whether any changes were found.</p>

<p>The options are the same as for `select'.</p>
 <h3>0install import FEED</h3>
<p>Import a feed from a local file, as if it had been downloaded from the network. This is useful when testing a feed file, to avoid uploading it to a remote server in order to download it again. The file must have a trusted digital signature, as when fetching from the network.</p>

<p>It is also useful when installing a feed from a CD or similar. Note: to create a full bundle, for archiving or distribution on CD, see 0export(1).</p>
 <h3>0install add-feed [INTERFACE] FEED</h3>
<p>Register an additional source of implementations (versions) of a program.</p>

<p>For example, when you check out a developer version of a project, it may contain an XML feed file. To add this version to the list of available versions, use `add-feed' on the XML file. The file is not copied, so you don't need to re-add the feed each time it is updated. You will probably also want to set the `help_with_testing' configuration option to ensure that testing versions are selected by default.</p>

<p>Note that if you just want to run the program, you can invoke 0install on the feed file directly (without using `add-feed'). This will force the it to use that version, but won't affect what happens when you run it using the URI as normal. Use `add-feed' when you want to use the developer version even when using the URI, or if the program is a library (and thus referenced by URI by other programs).</p>
 <h3>0install remove-feed [INTERFACE] FEED</h3>
<p>Un-register a feed, reversing the effect of `add-feed'. If INTERFACE is not given, you will be prompted to choose which INTERFACE to remove it from.</p>
 <h3>0install list-feeds URI</h3>
<p>List all extra feeds added to URI using `add-feed'.</p>
 <h3>0install list [PATTERN]</h3>
<p>List all locally-cached interface (program) URIs. If a search term is given, only URIs containing that string are shown (case insensitive).</p>
 <h3>0install search QUERY</h3>
<p>Send the query string to the mirror server and display any interfaces it returns. Note that the default mirror server indexes all known feeds, regardless of quality; you must decide whether to trust the programs before running them.</p>
 <h3>0install config [NAME [VALUE]]</h3>
<p>View or change configuration settings.</p>

<p>With no arguments, `0install config' displays all configuration settings. With one argument, it displays the current value of the named setting. With two arguments, it sets the setting to the given value.</p>
 <h3>0install man COMMAND</h3>
<p>Show the man-page of the given command. If the single argument <b>COMMAND</b> is a launcher script (created by &quot;0install add&quot;) then the man-page is searched for by 0install, otherwise the arguments are passed through directly to the system's man command. This allows you to do:</p>
<p><b>alias man=&quot;0install man --&quot;</b></p>
 <h3>0install digest DIRECTORY | ARCHIVE [EXTRACT]</h3>
<p>Calculate the secure hash of an implementation. This is a unique &quot;fingerprint&quot; of a directory and all the files and subdirectories it contains. When publishing a program using 0install, this value must be placed in the XML file.</p>

<dl> 
<dt><b>-m</b>, <b>--algorithm=HASH</b></dt> 
<dd>Select the secure hash function to be used. Supported values are &quot;sha1new&quot; (the default), &quot;sha256&quot; and &quot;sha256new&quot;.  </dd>
</dl>
<p>If an archive is given then the hash is for the directory that would be created if the archive were unpacked (or the EXTRACT subdirectory of it, if one is specified).</p>

<dl> 
<dt><b>-m</b>, <b>--manifest</b></dt> 

</dl>
<p><b>-d</b>, <b>--digest</b></p>
<p>These options control whether to display the manifest itself (one line for each file or directory) or the manifest's digest (or both). If neither option is given, the digest is displayed.</p>
 <h3>0install --version</h3>
<p>This can be used (without any command) the get version of 0install itself.</p>
 <h2>APPLICATIONS</h2>
<p>An application provides an easy way to run a program without typing the full URL each time.</p>
 <h3>0install add NAME URI</h3>
<p>Creates a new application called <b>NAME</b> (which can be whatever you want) to run the program <b>URI</b>. A directory (by default, ~/.config/0install.net/apps/NAME) is created to record the current selections, as would be produced by &quot;0install select --xml URI&quot;.</p>

<p>A launcher command (also called <b>NAME</b>) will be created in $PATH to provide an easy way to run the application. For example, to add and run ROX-Filer:</p>
<p><b>$ 0install add rox http://rox.sourceforge.net/2005/interfaces/ROX-Filer</b></p>
<p><b>$ rox</b></p>

<p>If additional requirements are given (as for &quot;0install select&quot;, e.g. --before), they are stored with the application and apply to all updates.</p>
 <h3>0install show NAME | SELECTIONS</h3>
<p>Show the current selections for this application (or the contents of the given selections file). By default, the output is in the same format as for &quot;0install select&quot;, and the --xml option has the same effect.</p>

<dl> 
<dt><b>-r</b>, <b>--root-uri</b></dt> 
<dd>Just display the root interface URI (e.g. the URI passed to &quot;0install add&quot; when this application was created).  </dd>
</dl> <h3>0install update NAME</h3>
<p>The feeds used to make the selections are updated and a new set of selections is generated and saved into the application's directory. Even if you don't run this command explicitly, 0install will check for updates if you run the program and it hasn't been updated for a while. This happens in the background and does not delay starting the program.</p>

<p>If additional requirements are given (as for &quot;0install select&quot;, e.g. --before), they update the requirements stored with the application and apply to this and future updates.</p>
 <h3>0install whatchanged <b>NAME</b></h3>
<p>Show the differences between the current and previous selections for this application. Various times may also be displayed: &quot;Last checked&quot; is the last time we successfully checked for updates (even if none was found), &quot;Last attempted update&quot; is the last time we tried to check for updates, and &quot;Last update&quot; is the last time changes were found. If &quot;Last attempted update&quot; is shown, then either the last updated failed or an update is currently in progress.</p>

<p>By default, only changes that resulted in a different version being selected are shown. To see all changes, use --full. Note that at most one set of selections is saved per day.</p>
 <h3>0install destroy NAME</h3>
<p>The application <b>NAME</b> is deleted, along with any launchers added for it.</p>
 <h3>0install store ...</h3>
<p>Provides low-level access to the store of cached implementations. See the 0store(1) man-page for details.</p>
 <h3>0install slave</h3>
<p>Run 0install in slave mode (currently EXPERIMENTAL and likely to change). You can send JSON requests to the process's standard input and receive responses from its standard output.</p>
 <h2>DEBUGGING TIPS</h2>
<p>To debug 0install itself, use the --verbose and --console options. For example:</p>
<p><b>$ 0install -vvc run http://myprog</b></p>

<p>To trace or debug programs run by 0install, use the --wrapper option. For example, to run <b>myprog --help</b>, displaying all calls to <a href="/docs/linux/man/2-open/">open</a>(2):</p>
<p><b>$ 0install run --wrapper=&quot;strace -e open&quot; http://myprog --help</b></p>
<p>To run the application under the gdb debugger:</p>
<p><b>$ 0install run --wrapper=&quot;gdb --args&quot; http://myprog --help</b></p>
 <h2>FILES</h2>
<p>Configuration files (see freedesktop.org basedir spec):</p>

<dl> 
<dt>~/.config/0install.net/injector/global</dt> 
<dd>Global configuration settings.  </dd> 
<dt>~/.config/0install.net/injector/trustdb.xml</dt> 
<dd>List of trusted keys.  </dd> 
<dt>~/.config/0install.net/injector/feeds</dt> 
<dd>Per-feed information (e.g. time of last check).  </dd> 
<dt>~/.config/0install.net/injector/interfaces</dt> 
<dd>Per-interface settings (preferred stability and any extra feeds that have been registered).  </dd>
</dl>
<p>Cached data (can be re-downloaded if lost):</p>

<dl> 
<dt>~/.cache/0install.net/interfaces</dt> 
<dd>Downloaded cached feed files.  </dd> 
<dt>~/.cache/0install.net/implementations</dt> 
<dd>Downloaded cached implementations, indexed by manifest digest.  </dd>
</dl>
<p>See the 0store(1) man page for more information.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XDG_*</dt> 
<dd>The configuration and cache directories can be changed using <b>XDG_CONFIG_HOME</b>, <b>XDG_CONFIG_DIRS</b>, <b>XDG_CACHE_HOME</b> and <b>XDG_CACHE_DIRS</b>, as usual.  </dd> 
<dt>ZEROINSTALL_PORTABLE_BASE</dt> 
<dd> <p>If this is set, then the XDG_ variables are ignored and the configuration and cache are stored in <b>$ZEROINSTALL_PORTABLE_BASE/config</b> and <b>$ZEROINSTALL_PORTABLE_BASE/cache</b> instead.</p>  </dd> 
<dt>ZEROINSTALL_EXTERNAL_STORE</dt> 
<dd> <p>When 0install wants to add an archive to the cache, it calls this program instead of doing it itself. This is used internally on Windows to connect to some .NET code. It may change in future.</p>  </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2013 Thomas Leonard.</p>

<p>You may redistribute copies of this program under the terms of the GNU Lesser General Public License.</p> <h2>BUGS</h2>
<p>Please report bugs to the developer mailing list:</p>
<p>http://0install.net/support.html</p>
 <h2>AUTHOR</h2>
<p>Zero Install was created by Thomas Leonard, with help from many others. See the Git log for details.</p>
 <h2>SEE ALSO</h2>
<p>0store(1), 0launch(1)</p>
<p>The Zero Install web-site:</p>
<p><b>http://0install.net</b></p>
