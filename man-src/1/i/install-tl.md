---

title: "install-tl(1)"
name: "install-tl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-install-tl/"
description: "install-tl – TeX Live cross-platform installer"
---

<p>install-tl – TeX Live cross-platform installer</p> <h2>SYNOPSIS</h2>
<p>install-tl [option]...</p><p>install-tl-windows.bat [option]...</p><h2>DESCRIPTION</h2>
<p>This installer creates a runnable TeX Live installation from various media, including over the network, from local hard disk, a DVD, etc. The installer works on all platforms supported by TeX Live. For information on initially downloading TeX Live, see &lt;https://tug.org/texlive/acquire.html&gt;.</p>
<p>The basic idea of TeX Live installation is for you to choose one of the top-level <i>schemes</i>, each of which is defined as a different set of <i>collections</i> and <i>packages</i>, where a collection is a set of packages, and a package is what contains actual files. Each package is in exactly one collection, while schemes can contain any combination of packages and collections.</p>
<p>Within the installer, you can choose a scheme, and further customize the set of collections to install, but not the set of the packages. To work at the package level, use &quot;tlmgr&quot; (reference just below) after the initial installation is complete.</p>
<p>The default is &quot;scheme-full&quot;, which installs everything, and this is highly recommended.</p> <h2>REFERENCES</h2>
<p>Post-installation configuration, package updates, and more, are handled through <b><a href="/docs/linux/man/1-tlmgr/">tlmgr</a></b>(1), the TeX Live Manager (&lt;https://tug.org/texlive/tlmgr.html&gt;).</p>
<p>The most up-to-date version of this installer documentation is on the Internet at &lt;https://tug.org/texlive/doc/install-tl.html&gt;.</p>
<p>For step-by-step instructions, see &lt;https://tug.org/texlive/quickinstall.html&gt;.</p>
<p>For the full documentation of TeX Live, see &lt;https://tug.org/texlive/doc&gt;.</p> <h2>EXAMPLES</h2>
<p>With no options, &quot;install-tl&quot; drops you into an interactive menu where essentially all default settings can be changed. With options, you can initialize the settings in various ways, or perform the installation without interaction. Some examples:</p>
<dl> 
<dt>&quot;install-tl --paper=letter&quot;</dt> 
<dd>Initialize paper size setting. The only values allowed are &quot;letter&quot; and (the default) &quot;a4&quot;.</dd> 
<dt>&quot;install-tl --scheme&quot; <i>scheme</i></dt> 
<dd>Initialize the installation scheme; the default is &quot;full&quot;. For a list of schemes, see the interactive &quot;S&quot; menu.</dd> 
<dt>&quot;install-tl --no-interaction&quot;</dt> 
<dd>Perform the installation immediately after parsing options, without entering the interactive menu.</dd> 
<dt>&quot;install-tl --profile&quot; <i>texlive.profile</i></dt> 
<dd>Install, without interaction, according to the given TL profile file; see &quot;PROFILES&quot; below. To initialize from the profile and then enter the interactive menu, add &quot;--init-from-profile&quot;.</dd>
</dl>
<p>Full documentation follows.</p> <h2>OPTIONS</h2>
<p>As usual, all options can be specified in any order, and with either a leading &quot;-&quot; or &quot;--&quot;. An argument value can be separated from its option by either a space or &quot;=&quot;.</p>
<p>The options relating to customization of the installation can also be selected in the interactive installation menus (GUI or text).</p>
<dl> 
<dt><b>-gui</b> [[=]<i>module</i>]</dt> 
 
<dt><b>-no-gui</b></dt> 
<dd>If no <i>module</i> is given, starts the Tcl/Tk (see below) GUI installer. <p>If <i>module</i> is given loads the given installer module. Currently the following modules are supported:</p> </dd>
</dl> <dl> 
<dt>&quot;text&quot;</dt> 
<dd>The text mode user interface (default on Unix systems, including Macs). Same as the &quot;-no-gui&quot; option.</dd> 
<dt>&quot;tcl&quot; (or &quot;perltk&quot; or &quot;wizard&quot; or &quot;expert&quot; or nothing)</dt> 
<dd>The Tcl/Tk user interface (default on Windows). It starts with a small number of configuration options, roughly equivalent to what the former wizard option offers, but a button &quot;Advanced&quot; takes you to a screen with roughly the same options as the former &quot;perltk&quot; interface.</dd>
</dl> <p>The default GUI requires Tcl/Tk. This was standard on Macs, but has been removed in the latest macOS releases. It's often already installed on GNU/Linux, or can be easily installed through a distro package manager. For Windows, TeX Live provides a Tcl/Tk runtime.</p> <dl> 
<dt><b>-lang</b> <i>llcode</i></dt> 
<dd>By default, the Tcl GUI uses the language detection built into Tcl/Tk. If that fails you can select a different language by giving this option with a language code (based on ISO 639-1). Currently supported (but not necessarily completely translated) are: English (en, default), Czech (cs), German (de), French (fr), Italian (it), Japanese (ja), Dutch (nl), Polish (pl), Brazilian Portuguese (pt_BR), Russian (ru), Slovak (sk), Slovenian (sl), Serbian (sr), Ukrainian (uk), Vietnamese (vi), simplified Chinese (zh_CN), and traditional Chinese (zh_TW).</dd> 
<dt><b>-repository</b> <i>url|path</i></dt> 
<dd>Specify the package repository to be used as the source of the installation. In short, this can be a directory name or a url using http(s), ftp, or scp. The documentation for &quot;tlmgr&quot; has the details (&lt;https://tug.org/texlive/doc/tlmgr.html#OPTIONS&gt;). <p>For installation, the default is to pick a mirror automatically, using &lt;https://mirror.ctan.org/systems/texlive/tlnet&gt;; the chosen mirror is then used for the entire download. You can use the special argument &quot;ctan&quot; as an abbreviation for this. (See &lt;https://ctan.org&gt; for more about CTAN and its mirrors.)</p> <p>After installation is complete, you can use that installation as the repository for another installation. If you chose to install less than the full scheme containing all packages, the list of available schemes will be adjusted accordingly.</p> </dd> 
<dt><b>-select-repository</b></dt> 
<dd>This option allows you to choose a particular mirror from the current list of active CTAN mirrors. This option is supported in the &quot;text&quot; and &quot;gui&quot; installer modes, and will also offer to install from local media if available, or from a repository specified on the command line. It's useful when the (default) automatic redirection does not choose a good host for you.</dd> 
<dt><b>-all-options</b></dt> 
<dd>Normally options not relevant to the current platform are not shown (e.g., when running on Unix, Windows-specific options are omitted). Giving this command line option allows configuring such &quot;foreign&quot; settings.</dd> 
<dt><b>-custom-bin</b> <i>path</i></dt> 
<dd>If you have built your own set of TeX Live binaries (e.g., because precompiled binaries were not provided by TL for your platform), this option allows you to specify the <i>path</i> to a directory where the binaries for the current system are present. The installation will continue as usual, but at the end all files from <i>path</i> are copied over to &quot;bin/custom/&quot; under your installation directory and this &quot;bin/custom/&quot; directory is what will be added to the path for the post-install actions. To install multiple custom binary sets, manually rename &quot;custom&quot; before doing each. <p>For more information on custom binaries, see &lt;https://tug.org/texlive/custom-bin.html&gt;. For general information on building TeX Live, see &lt;https://tug.org/texlive/build.html&gt;.</p> </dd> 
<dt><b>-debug-fakenet</b></dt> 
<dd>Pretend we're doing a network install. This is for the sole purpose of testing the code to handle broken downloads, via moving package files aside in a tlnet mirror hierarchy.</dd> 
<dt><b>-debug-setup-vars</b></dt> 
<dd>Print final values of directory variables; for more debugging information on how they were set, also specify &quot;-v&quot;.</dd> 
<dt><b>-debug-translation</b></dt> 
<dd>In the former Perl/Tk GUI modes, this option reported any missing, or more likely untranslated, messages to standard error. Not yet implemented for the Tcl interface. Helpful for translators to see what remains to be done.</dd> 
<dt><b>-force-platform</b> <i>platform</i></dt> 
<dd>Instead of auto-detecting the current platform, use <i>platform</i>. Binaries for this platform must be present in &quot;bin/&quot;<i>platform</i>&quot;/&quot; and they must be runnable, or installation will fail. &quot;-force-arch&quot; is a synonym.</dd> 
<dt><b>-help</b>, <b>--help</b>, <b>-?</b></dt> 
<dd>Display this help and exit. (This help is also on the web at &lt;https://tug.org/texlive/doc/install-tl.html&gt;). Sometimes the &quot;perldoc&quot; and/or &quot;PAGER&quot; programs on the system have problems, possibly resulting in control characters being literally output. This can't always be detected, but you can set the &quot;NOPERLDOC&quot; environment variable and &quot;perldoc&quot; will not be used.</dd> 
<dt><b>-in-place</b></dt> 
<dd>This is a quick-and-dirty installation option in case you already have an rsync or svn checkout of TeX Live. It will use the checkout as-is and will just do the necessary post-install. Be warned that the file &quot;tlpkg/texlive.tlpdb&quot; may be rewritten, that removal has to be done manually, and that the only realistic way to maintain this installation is to redo it from time to time. This option is not available via the installer interfaces. USE AT YOUR OWN RISK.</dd> 
<dt><b>-init-from-profile</b> <i>profile_file</i></dt> 
<dd>Similar to <b>-profile</b> (see &quot;PROFILES&quot; below), but only initializes the installation configuration from <i>profile_file</i> and then starts a normal interactive session. Environment variables are not ignored.</dd> 
<dt><b>-logfile</b> <i>file</i></dt> 
<dd>Write both all messages (informational, debugging, warnings) to <i>file</i>, in addition to standard output or standard error. <p>If this option is not given, the installer will create a log file in the root of the writable installation tree, for example, &quot;/usr/local/texlive/YYYY/install-tl.log&quot; for the <i>YYYY</i> release.</p> </dd> 
<dt><b>-no-cls</b></dt> 
<dd>For the text mode installer only: do not clear the screen when entering a new menu. For debugging.</dd> 
<dt><b>-no-continue</b></dt> 
<dd>Quit early on installation failure of a non-core package. <p>By default, a few core packages are installed first; then, a failed installation of any other (non-core) package is noted, but does not stop the installation. Any such failed packages are retried, once.</p> <p>If the retry also fails, by default the installer proceeds to completion anyway, with the idea that it was a transient network problem and reinstallation will succeed later. If this option is specified, and the retry fails, the installer aborts.</p> </dd> 
<dt><b>-no-doc-install</b></dt> 
 
<dt><b>-no-src-install</b></dt> 
<dd>Do not install the documentation resp. source package files, both for the immediate installation and for future updates. After installation, inclusion of the doc/src files can be re-enabled via &quot;tlmgr&quot;:  <pre>  tlmgr option docfiles 1
  tlmgr option srcfiles 1
    </pre> <p>If you later find that you want the doc/src files for a package that has been installed without them, you can get them like this (using the &quot;fontspec&quot; package as the example):</p>  <pre>  tlmgr install --reinstall --with-doc --with-src fontspec
    </pre> <p>The source files mentioned here are those relating to TeX packages, such as &quot;.dtx&quot; files. The sources that are compiled to make the binaries are available separately: see &lt;https://tug.org/texlive/svn/&gt;.</p> </dd> 
<dt><b>-no-installation</b></dt> 
<dd>Do not perform any installation. This is for debugging the initialization and setup routines without touching the disk.</dd> 
<dt><b>-no-interaction</b></dt> 
<dd>Do not enter the interactive menu; immediately perform the installation after initialization and option parsing. Also omit the check for a previous installation and asking about importing previous settings.</dd> 
<dt><b>-no-persistent-downloads</b></dt> 
 
<dt><b>-persistent-downloads</b></dt> 
<dd>For network installs, activating this option makes the installer try to set up a persistent connection using the &quot;LWP&quot; Perl module. This opens only one connection between your computer and the server per session and reuses it, instead of initiating a new download for each package, which typically yields a significant speed-up. <p>This option is turned on by default, and the installation program will fall back to using &quot;wget&quot; if this is not possible. To disable usage of LWP and persistent connections, use &quot;-no-persistent-downloads&quot;.</p> </dd> 
<dt><b>-no-verify-downloads</b></dt> 
<dd>By default, if a GnuPG &quot;gpg&quot; binary is found in PATH, downloads are verified against a cryptographic signature. This option disables such verification. The full description is in the Crytographic Verification section of the &quot;tlmgr&quot; documentation, e.g., &lt;https://tug.org/texlive/doc/tlmgr.html#CRYPTOGRAPHIC-VERIFICATION&gt;</dd> 
<dt><b>-non-admin</b></dt> 
<dd>For Windows only: configure for the current user, not for all users.</dd> 
<dt><b>-paper</b> &quot;a4&quot;<b>|</b>&quot;letter&quot;</dt> 
<dd>Set the default paper size for all TeX Live programs, as specified. The default is &quot;a4&quot;. The paper size can be set after installation with the &quot;tlmgr paper&quot; command.</dd> 
<dt><b>-portable</b></dt> 
<dd>Install for portable use, e.g., on a USB stick. See the &quot;instopt_portable&quot; description below for details.</dd> 
<dt><b>-print-platform</b></dt> 
<dd>Print the TeX Live identifier for the detected platform (hardware/operating system) combination to standard output, and exit. &quot;-print-arch&quot; is a synonym.</dd> 
<dt><b>-profile</b> <i>profile_file</i></dt> 
<dd>Load <i>profile_file</i> and do the installation with no user interaction, that is, a batch (unattended) install. Environment variables are ignored. See &quot;PROFILES&quot; below.</dd> 
<dt><b>-q</b></dt> 
<dd>Omit normal informational messages.</dd> 
<dt><b>-scheme</b> <i>scheme</i></dt> 
<dd>Schemes are the highest level of package grouping in TeX Live; the default is to use the &quot;full&quot; scheme, which includes everything. This option overrides that default. The <i>scheme</i> argument value may optionally have a prefix &quot;scheme-&quot;. The list of supported scheme names depends on what your package repository provides; see the interactive menu list.</dd> 
<dt><b>-strict</b></dt> 
 
<dt><b>-no-strict</b></dt> 
<dd>By default, &quot;install-tl&quot; runs to completion even if one of the post-installation commands fail, such as &quot;fmtutil-sys&quot; or &quot;updmap-sys&quot;. This is to avoid necessarily downloading the entire distribution again, since usually the problems can be fixed afterwards without too much trouble (warnings are summarized at the end of the &quot;install-tl&quot; output, and see the log file for the exact error messages and other information), and TeX may well be functional. A future &quot;tlmgr update&quot; run will almost certainly fail, however. <p>If the <b>-strict</b> option is given, &quot;install-tl&quot; quits right away if any post-installation command fails. This can be useful for testing, if re-downloading is not a problem, etc.</p> </dd> 
<dt><b>-texdir</b> <i>dir</i></dt> 
<dd>Specify the system installation directory; the default is &quot;/usr/local/texlive/YYYY&quot; for release YYYY. Specifying this option also causes the &quot;TEXMFLOCAL&quot;, &quot;TEXMFSYSCONFIG&quot;, and &quot;TEXMFSYSVAR&quot; directories to be set as subdirectories of <i>dir</i>, so they don't have to be set individually. <p>There is a brief summary of these directories trees at &quot;DIRECTORY TREES&quot; below; for details on the trees set up by default, and their intended usage, see the main TeX Live documentation at &lt;https://tug.org/texlive/doc&gt;.</p> </dd> 
<dt><b>-texuserdir</b> <i>dir</i></dt> 
<dd>Specify the user installation directory; the default is &quot;~/.texliveYYYY&quot; (except on Macs, where there is no leading dot). Specifying this also causes the &quot;TEXMFHOME&quot;, &quot;TEXMFCONFIG&quot;, and &quot;TEXMFVAR&quot; directories to be set as subdirectories of <i>dir</i>.</dd> 
<dt><b>-texmflocal</b> <i>dir</i></dt> 
<dd>Specify the &quot;TEXMFLOCAL&quot; directory; the default is &quot;/usr/local/texlive/texmf-local&quot;, that is, one level up from the main installation. This is so locally-installed packages can be easily used across releases, which is usually desirable. Specifying the &quot;-texdir&quot; option changes this, putting &quot;TEXMFLOCAL&quot; under the main tree. The &quot;-texmflocal&quot; option can be used to specify an explicit directory. <p>Anything installed here must follow the TeX directory structure (TDS), e.g., &quot;TEXMFHOME/tex/latex/mypkg/mypkg.sty&quot;. TDS reference: &lt;https://tug.org/tds&gt;.</p> </dd> 
<dt><b>-texmfhome</b> <i>dir</i></dt> 
<dd>Specify the &quot;TEXMFHOME&quot; directory; the default is &quot;~/texmf&quot;, except on Macs, where it is &quot;~/Library/texmf&quot;. Analogously to &quot;TEXMFLOCAL&quot;, the &quot;-texuserdir&quot; option changes this default. <p>Also as with &quot;TEXMFLOCAL&quot;, anything installed here must follow the TDS.</p> </dd> 
<dt><b>-texmfsysconfig</b> <i>dir</i></dt> 
 
<dt><b>-texmfsysvar</b> <i>dir</i></dt> 
<dd>Specify the &quot;TEXMFSYSCONFIG&quot; and &quot;TEXMFSYSVAR&quot; system directories.</dd> 
<dt><b>-texmfconfig</b> <i>dir</i></dt> 
 
<dt><b>-texmfvar</b> <i>dir</i></dt> 
<dd>Specify the &quot;TEXMFCONFIG&quot; and &quot;TEXMFVAR&quot; user directories. The defaults are &quot;~/.texliveYYYY/texmf-{config,var}&quot;, except on Macs, where the leading dot is omitted (&quot;~/texliveYYYY/...&quot;).</dd> 
<dt><b>-v</b></dt> 
<dd>Include verbose debugging messages; repeat for maximum debugging: &quot;-v -v&quot;. (Further repeats are accepted but ignored.)</dd> 
<dt><b>-version</b>, <b>--version</b></dt> 
<dd>Output version information and exit. If &quot;-v&quot; is also given, the versions of the TeX Live modules used are also reported.</dd>
</dl> <h2>PROFILES</h2>
<p>A <i>profile</i> file normally contains all the values needed to perform an installation. After a normal installation has finished, a profile for that exact installation is written to the file &quot;tlpkg/texlive.profile&quot;. In addition, from the text menu one can select &quot;P&quot; to save the current setup as a profile at any time. These are small text files; feel free to peruse and edit them according to your needs.</p>
<p>Such a profile file can be given as the argument to &quot;-profile&quot;, for example to redo the exact same installation on a different system. Alternatively, you can use a custom profile, most easily created by starting from a generated one and changing values. An empty profile file will cause the installer to use the defaults.</p>
<p>As mentioned above, the installer only supports selection by scheme and collections, not individual packages, so packages cannot be specified in profile files either. Use &quot;tlmgr&quot; to work at the package level.</p>
<p>Within a profile file, each line consists of</p>
<p><i>variable</i> [<i>value</i>]</p>
<p>except for comment lines starting with &quot;#&quot;. The possible variable names are listed below. Values, when present, are either 0 or 1 for booleans, or strings (which must be specified without any quote characters). Leading whitespace is ignored.</p>
<p>If the variable &quot;selected_scheme&quot; is defined and <i>no</i> collection variables at all are defined, then the collections required by the specified scheme (which might change over time) are installed, without explicitly listing them. This eases maintenance of profile files. If any collections are specified in a profile, though, then the scheme is ignored and all desired collections must be given explicitly.</p>
<p>For example, a line</p>

<pre>  selected_scheme scheme-small
</pre>
<p>along with definitions for the installation directories (given below under &quot;path options&quot;) suffices to install the &quot;small&quot; scheme with all default options. The schemes are described in the &quot;S&quot; menu in the text installer, or equivalent.</p>
<p>In addition to &quot;selected_scheme&quot;, here are the other variable names supported in a profile:</p>
<p><b>collection options</b> (prefix &quot;collection-&quot;)</p>
<p>Collections are specified with a variable name with the prefix &quot;collection-&quot; followed by a collection name; there is no value. For instance, &quot;collection-basic&quot;. The collections are described in the &quot;C&quot; menu.</p>
<p>Schemes and collections (and packages) are ultimately defined by the files in the &quot;tlpkg/tlpsrc/&quot; source directory.</p>
<p><b>path options</b></p>
<p>It is best to define all of these, even though they may not be used in a given installation, so as to avoid unintentionally getting a default value that could cause problems later.</p>

<pre>  TEXDIR
  TEXMFLOCAL
  TEXMFSYSCONFIG
  TEXMFSYSVAR
  TEXMFCONFIG
  TEXMFVAR
  TEXMFHOME
</pre>
<p><b>installer options</b> (prefix &quot;instopt_&quot;)</p>
<dl> 
<dt>&quot;instopt_adjustpath&quot; (default 0 on Unix, 1 on Windows)</dt> 
<dd>Adjust &quot;PATH&quot; environment variable.</dd> 
<dt>&quot;instopt_adjustrepo&quot; (default 1)</dt> 
<dd>Set remote repository to a multiplexed CTAN mirror after installation; see &quot;-repository&quot; above.</dd> 
<dt>&quot;instopt_letter&quot; (default 0)</dt> 
<dd>Set letter size paper as the default, instead of a4.</dd> 
<dt>&quot;instopt_portable&quot; (default 0)</dt> 
<dd>Install for portable use, e.g., on a USB stick, without touching the host system. Specifically, this forces the user directories &quot;TEXMFHOME&quot;, &quot;TEXMFCONFIG&quot;, &quot;TEXMFVAR&quot; to be identical to the system directories &quot;TEXMFLOCAL&quot;, &quot;TEXMFSYSCONFIG&quot;, &quot;TEXMFSYSVAR&quot;, respectively (regardless of other options and environment variables). <p>In addition, on Windows, it disables the desktop integration, path adjustment, and file associations actions usually performed.</p> </dd> 
<dt>&quot;instopt_write18_restricted&quot; (default 1)</dt> 
<dd>Enable &quot;\write18&quot; for a restricted set of programs.</dd>
</dl>
<p><b>tlpdb options</b> (prefix &quot;tlpdbopt_&quot;)</p>
<p>The definitive list is given in &quot;tlpkg/TeXLive/TLConfig.pm&quot;, in the hash %TeXLive::TLConfig::TLPDBOptions, together with explanations. All items given there <i>except</i> for &quot;tlpdbopt_location&quot; can be specified. Here is the current list:</p>

<pre>  tlpdbopt_autobackup
  tlpdbopt_backupdir
  tlpdbopt_create_formats
  tlpdbopt_desktop_integration
  tlpdbopt_file_assocs
  tlpdbopt_generate_updmap
  tlpdbopt_install_docfiles
  tlpdbopt_install_srcfiles
  tlpdbopt_post_code
  tlpdbopt_sys_bin
  tlpdbopt_sys_info
  tlpdbopt_sys_man
  tlpdbopt_w32_multi_user
</pre>
<p><b>platform options</b> (prefix &quot;binary_&quot;)</p>
<p>For each supported platform in TeX Live (directories under &quot;bin/&quot;), the variable &quot;binary_&quot;<i>PLATFORM</i> can be set with value 1. For example:</p>

<pre>  binary_x86_64-linux 1
</pre>
<p>If no &quot;binary_&quot; settings are made, the default is whatever the current machine is running.</p>
<p>In releases before 2017, many profile variables had different names (not documented here; see the &quot;install-tl&quot; source). They are accepted and transformed to the names given above. When a profile is written, the names above are always used.</p>
<p>For more details on all of the above options, consult the TeX Live installation manual, linked from &lt;https://tug.org/texlive/doc&gt;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>For ease in scripting and debugging, &quot;install-tl&quot; looks for the following environment variables. They are not of interest for normal user installations.</p>
<dl> 
<dt>&quot;NOPERLDOC&quot;</dt> 
<dd>Don't try to run the &quot;--help&quot; message through &quot;perldoc&quot;.</dd> 
<dt>&quot;TEXLIVE_DOWNLOADER&quot;</dt> 
 
<dt>&quot;TL_DOWNLOAD_PROGRAM&quot;</dt> 
 
<dt>&quot;TL_DOWNLOAD_ARGS&quot;</dt> 
 
<dt>&quot;TEXLIVE_PREFER_OWN&quot;</dt> 
<dd>These override the normal choice of the download and other utility programs; see the &quot;tlmgr&quot; documentation, e.g., &lt;https://tug.org/texlive/doc/tlmgr.html#ENVIRONMENT-VARIABLES&gt;.</dd> 
<dt>&quot;TEXLIVE_INSTALL_ENV_NOCHECK&quot;</dt> 
<dd>Omit the check for environment variables containing the string &quot;tex&quot;. People developing TeX-related software are likely to have many such variables.</dd> 
<dt>&quot;TEXLIVE_INSTALL_NO_CONTEXT_CACHE&quot;</dt> 
<dd>Omit creating the ConTeXt cache. This is useful for redistributors.</dd> 
<dt>&quot;TEXLIVE_INSTALL_NO_DISKCHECK&quot;</dt> 
<dd>If set to 1, omit free disk space check. By default, if a POSIX-compliant &quot;df&quot; program (supporting &quot;-Pk&quot;) is available, the installer checks for available disk space in the selected installation location, and will abort installation if there is insufficient disk space, plus a margin of 100MB. An equivalent check is made on Windows (not involving &quot;df&quot;).</dd> 
<dt>&quot;TEXLIVE_INSTALL_NO_RESUME&quot;</dt> 
<dd>Omit check for installing on top of a previous installation and then asking about importing previous settings.</dd> 
<dt>&quot;TEXLIVE_INSTALL_NO_WELCOME&quot;</dt> 
<dd>Omit printing the welcome message after successful installation, e.g., when testing.</dd> 
<dt>&quot;TEXLIVE_INSTALL_PAPER&quot;</dt> 
<dd>Set the default paper size for all relevant programs; must be either &quot;letter&quot; or &quot;a4&quot;. The default is &quot;a4&quot;.</dd> 
<dt>&quot;TEXLIVE_INSTALL_PREFIX&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFCONFIG&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFVAR&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFHOME&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFLOCAL&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFSYSCONFIG&quot;</dt> 
 
<dt>&quot;TEXLIVE_INSTALL_TEXMFSYSVAR&quot;</dt> 
<dd>Specify the respective directories. &quot;TEXLIVE_INSTALL_PREFIX&quot; defaults to &quot;/usr/local/texlive&quot;. All the defaults can be seen by running the installer interactively and then typing &quot;D&quot; for the directory menu. <p>The various command line options for specifying directories override these environment variables; since specifying both is usually accidental, a warning is given if the values are different.</p> </dd>
</dl> <h2>DIRECTORY TREES</h2>
<p>There are a plethora of ways to specify the plethora of directory trees used by TeX Live. By far the simplest, and recommended, approach is not to change anything. The defaults suffice for the vast majority of installations.</p>
<p>But, for the sake of explanation, here is a table of the trees and the command line options that change them. The first group of three are system directories, and the second group of three are user directories; the two groups are quite analogous.</p>

<pre>  +----------------+--------------------------------------+--------------+------------------+
  |    tree        | default                              | group change | single change    |
  +----------------+--------------------------------------+--------------+------------------+
  | TEXMFLOCAL     | /usr/local/texlive/texmf-local       | --texdir     | --texmflocal     |
  | TEXMFSYSVAR    | /usr/local/texlive/YYYY/texmf-var    | --texdir     | --texmfsysvar    |
  | TEXMFSYSCONFIG | /usr/local/texlive/YYYY/texmf-config | --texdir     | --texmfsysconfig |
  +----------------+--------------------------------------+--------------+------------------+
  | TEXMFHOME      | ~/texmf                              | --texuserdir | --texmfhome      |
  | TEXMFVAR       | ~/.texliveYYYY/texmf-var             | --texuserdir | --texmfvar       |
  | TEXMFCONFIG    | ~/.texliveYYYY/texmf-config          | --texuserdir | --texmfconfig    |
  +----------------+--------------------------------------+--------------+------------------+
</pre>
<p>In addition, as mentioned in the previous section, each tree has an environment variable &quot;TEXLIVE_INSTALL_&quot;<i>tree</i> which overrides the default; command line and profile settings both override environment variable settings.</p>
<p>The defaults vary slightly on Macs, as explained above in &quot;OPTIONS&quot;.</p>
<p>For the user trees, the default value uses &quot;~&quot;, and this is left as a literal &quot;~&quot; in &quot;texmf.cnf&quot;. That way, each user can have their own &quot;TEXMFHOME&quot;, etc., as intended. On the other hand, for the system trees, if &quot;~&quot; is used during the installation, this is assumed to simply be a typing shorthand, and the expanded home directory is written in &quot;texmf.cnf&quot;, since it doesn't make sense to have user-specific system directories.</p>
<p>For more on the directory trees and their intended usage, see the main TeX Live documentation at &lt;https://tug.org/texlive/doc&gt;.</p> <h2>BUGS</h2>
<p>The &quot;install-tl&quot; script copies itself into the installed tree. Usually, it can be run from there, using the installed tree as the source for another installation. Occasionally, however, there may be incompatibilities in the code of the new &quot;install-tl&quot; and the infrastructure, resulting in (probably) inscrutable Perl errors. The way forward is to run &quot;install-tl&quot; out of the installer package (&quot;install-tl-unx.tar.gz&quot; or &quot;install-tl.zip&quot;) instead of the installation. Feel free to also report the issue; usually the code can be easily synced up again.</p>
<p>By the way, do not try to use &quot;install-tl&quot; to adjust options or installed packages in an existing installed tree. Use &quot;tlmgr&quot; instead.</p> <h2>AUTHORS AND COPYRIGHT</h2>
<p>This script and its documentation were written for the TeX Live distribution (&lt;https://tug.org/texlive&gt;) and both are licensed under the GNU General Public License Version 2 or later.</p>
<p>$Id: install-tl 79222 2026-05-31 15:01:36Z karl $</p>
