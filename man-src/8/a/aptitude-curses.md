---
title: "aptitude-curses(8)"
name: "aptitude-curses"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aptitude-curses/"
description: "aptitude – high-level interface to the package manager"
---

<p>aptitude – high-level interface to the package manager</p> <h2>SYNOPSIS</h2>
<p>aptitude [&lt;options&gt;...] {autoclean | clean | forget-new | keep-all | update}</p><p>aptitude [&lt;options&gt;...] {full-upgrade | safe-upgrade} [&lt;packages&gt;...]</p><p>aptitude [&lt;options&gt;...] {build-dep | build-depends | changelog | download | forbid-version | hold | install | markauto | purge | reinstall | remove | show | showsrc | source | unhold | unmarkauto | versions} &lt;packages&gt;...</p><p>aptitude extract-cache-subset &lt;output-directory&gt; &lt;packages&gt;...</p><p>aptitude [&lt;options&gt;...] search &lt;patterns&gt;...</p><p>aptitude [&lt;options&gt;...] {add-user-tag | remove-user-tag} &lt;tag&gt; &lt;packages&gt;...</p><p>aptitude [&lt;options&gt;...] {why | why-not} [&lt;patterns&gt;...] &lt;package&gt;</p><p>aptitude [-S &lt;fname&gt;] [--autoclean-on-startup | --clean-on-startup | -i | -u]</p><p>aptitude help</p><h2>DESCRIPTION</h2>
<p><b>aptitude</b> is a text-based interface to the Debian GNU/Linux package system.</p>
<p>It allows the user to view the list of packages and to perform package management tasks such as installing, upgrading, and removing packages. Actions may be performed from a visual interface or from the command-line.</p> <h2>COMMAND-LINE ACTIONS</h2>
<p>The first argument which does not begin with a hyphen (“<b>-</b>”) is considered to be an action that the program should perform. If an action is not specified on the command-line, <b>aptitude</b> will start up in visual mode.</p>
<p>The following actions are available:</p>
<p><b>install</b></p>
<p>Install one or more packages. The packages should be listed after the “install” command; if a package name contains a tilde character (“<b>~</b>”) or a question mark (“<b>?</b>”), it will be treated as a search pattern and every package matching the pattern will be installed (see the section “Search Patterns” in the <b>aptitude</b> reference manual).</p><p>To select a particular version of the package, append “<b>=</b><b>&lt;</b><i>version</i>&gt;” to the package name: for instance, “<b>aptitude install apt=0.3.1</b>”. Similarly, to select a package from a particular archive, append “<b>/</b><b>&lt;</b><i>archive</i>&gt;” to the package name: for instance, “<b>aptitude install apt/experimental</b>”. You cannot specify both an archive and a version for a package.</p>
<p>Not every package listed on the command line has to be installed; you can tell <b>aptitude</b> to do something different with a package by appending an “override specifier” to the name of the package. For example, <b>aptitude remove wesnoth+</b> will install <b>wesnoth</b>, not remove it. The following override specifiers are available:</p>
<p>&lt;<i>package</i>&gt;<b>+</b></p>
<p>Install &lt;<i>package</i>&gt;.</p><p>If the package was not installed, it is marked as manually installed, and the dependencies newly installed are marked with the automatic flag. If the package or the dependencies were already installed, the automatic flag is preserved. See the section about automatic installations in the documentation for more information.</p> <p>&lt;<i>package</i>&gt;<b>+M</b></p>
<p>Install &lt;<i>package</i>&gt; and immediately mark it as automatically installed (note that if nothing depends on &lt;<i>package</i>&gt;, this will cause it to be immediately removed).</p>
<p>&lt;<i>package</i>&gt;<b>-</b></p>
<p>Remove &lt;<i>package</i>&gt;.</p>
<p>&lt;<i>package</i>&gt;<b>_</b></p>
<p>Purge &lt;<i>package</i>&gt;: remove it and all its associated configuration and data files.</p>
<p>&lt;<i>package</i>&gt;<b>=</b></p>
<p>Place &lt;<i>package</i>&gt; on hold: cancel any active installation, upgrade, or removal, and prevent this package from being automatically upgraded in the future.</p>
<p>&lt;<i>package</i>&gt;<b>:</b></p>
<p>Keep &lt;<i>package</i>&gt; at its current version: cancel any installation, removal, or upgrade. Unlike “hold” (above) this does not prevent automatic upgrades in the future.</p>
<p>&lt;<i>package</i>&gt;<b>&amp;M</b></p>
<p>Mark &lt;<i>package</i>&gt; as having been automatically installed.</p>
<p>&lt;<i>package</i>&gt;<b>&amp;m</b></p>
<p>Mark &lt;<i>package</i>&gt; as having been manually installed.</p>
<p>&lt;<i>package</i>&gt;<b>&amp;BD</b></p>
<p>Install the build-dependencies of a &lt;<i>package</i>&gt;.</p>
<p>As a special case, “<b>install</b>” with no arguments will act on any stored/pending actions.</p>

<p><br/>
<b>Note</b>
<br/>
Once you enter <b>Y</b> at the final confirmation prompt, the “<b>install</b>” command will modify <b>aptitude</b>'s stored information about what actions to perform. Therefore, if you issue (e.g.) the command “<b>aptitude install foo bar</b>” on packages previously uninstalled, and then the installation fails once <b>aptitude</b> has started downloading and installing packages, you will need to run “<b>aptitude remove foo bar</b>” to go back to the previous state (and possibly undo installations or upgrades to other packages that were affected by the “<b>install</b>” action).</p> <p><b>remove</b>, <b>purge</b>, <b>reinstall</b></p>
<p>These commands are the same as “<b>install</b>”, but apply the named action to all packages given on the command line for which it is not overridden.</p><p>For instance, “<b>aptitude remove '~ndeity'</b>” will remove all packages whose name contains “<b>deity</b>”.</p> <p><b>build-depends</b>, <b>build-dep</b></p>
<p>Satisfy the build-dependencies of a package. Each package name may be a source package, in which case the build dependencies of that source package are installed; otherwise, binary packages are found in the same way as for the “<b>install</b>” command, and the build-dependencies of the source packages that build those binary packages are satisfied.</p><p>If the command-line parameter <b>--arch-only</b> is present, only architecture-dependent build dependencies (i.e., not <b>Build-Depends-Indep</b> or <b>Build-Conflicts-Indep</b>) will be obeyed.</p> <p><b>markauto</b>, <b>unmarkauto</b></p>
<p>Mark packages as automatically installed or manually installed, respectively. Packages are specified in exactly the same way as for the “<b>install</b>” command. For instance, “<b>aptitude markauto '~slibs'</b>” will mark all packages in the “<b>libs</b>” section as having been automatically installed.</p><p>For more information on automatically installed packages, see the section “Managing Automatically Installed Packages” in the <b>aptitude</b> reference manual.</p> <p><b>hold</b>, <b>unhold</b>, <b>keep</b></p>
<p>Mark packages to be on hold, remove this property, or set to keep in the current state. Packages are specified in exactly the same way as for the “<b>install</b>” command. For instance, “<b>aptitude hold '~e^dpkg$'</b>” will mark all packages coming from the source package “<b>dpkg</b>” to be on hold.</p><p>The difference between <b>hold</b> and <b>keep</b> is that <b>hold</b> will cause a package to be ignored by future <b>safe-upgrade</b> or <b>full-upgrade</b> commands, while <b>keep</b> merely cancels any scheduled actions on the package. <b>unhold</b> will allow a package to be upgraded by future <b>safe-upgrade</b> or <b>full-upgrade</b> commands, without otherwise altering its state.</p> <p><b>keep-all</b></p>
<p>Cancels all scheduled actions on all packages; any packages whose sticky state indicates an installation, removal, or upgrade will have this sticky state cleared.</p>
<p><b>forget-new</b></p>
<p>Forgets all internal information about what packages are “new” (equivalent to pressing “f” when in visual mode).</p><p>This command accepts package names or patterns as arguments. If the string contains a tilde character (“<b>~</b>”) or a question mark (“<b>?</b>”), it will be treated as a search pattern and every package matching the pattern will be considered (see the section “Search Patterns” in the <b>aptitude</b> reference manual).</p> <p><b>forbid-version</b></p>
<p>Forbid a package from being upgraded to a particular version, while allowing automatic upgrades to future versions. This is useful for example to avoid a known broken version of a package, without having to set and clear manual holds.</p><p>By default, <b>aptitude</b> will select the forbidden version to be the one which the package would normally be upgraded (the candidate version). This may be overridden by appending “<b>=</b><b>&lt;</b><i>version</i>&gt;” to the package name: for instance, “<b>aptitude forbid-version vim=1.2.3.broken-4</b>”.</p>
<p>To revert the action, “<b>aptitude install </b><b>&lt;</b><i>package</i>&gt;” will remove the ban. To remove the forbidden version without installing the candidate version, the current version should be appended: “install &lt;<i>package</i>&gt;<b>=</b><b>&lt;</b><i>version</i>&gt;”.</p> <p><b>update</b></p>
<p>Updates the list of available packages from the apt sources (this is equivalent to “<b>apt-get update</b>”)</p>
<p><b>safe-upgrade</b></p>
<p>Upgrades installed packages to their most recent version. Installed packages will not be removed unless they are unused (see the section “Managing Automatically Installed Packages” in the <b>aptitude</b> reference manual). Packages which are not currently installed may be installed to resolve dependencies unless the <b>--no-new-installs</b> command-line option is supplied.</p><p>If no &lt;<i>package</i>&gt;s are listed on the command line, <b>aptitude</b> will attempt to upgrade every package that can be upgraded. Otherwise, <b>aptitude</b> will attempt to upgrade only the packages which it is instructed to upgrade. The &lt;<i>package</i>&gt;s can be extended with suffixes in the same manner as arguments to <b>aptitude install</b>, so you can also give additional instructions to <b>aptitude</b> here; for instance, <b>aptitude safe-upgrade bash dash-</b> will attempt to upgrade the bash package and remove the dash package.</p>
<p>It is sometimes necessary to remove one package in order to upgrade another; this command is not able to upgrade packages in such situations. Use the <b>full-upgrade</b> command to upgrade as many packages as possible.</p> <p><b>full-upgrade</b></p>
<p>Upgrades installed packages to their most recent version, removing or installing packages as necessary. It also installs new Essential or Required packages. This command is less conservative than <b>safe-upgrade</b> and thus more likely to perform unwanted actions. However, it is capable of upgrading packages that <b>safe-upgrade</b> cannot upgrade.</p><p>If no &lt;<i>package</i>&gt;s are listed on the command line, <b>aptitude</b> will attempt to upgrade every package that can be upgraded. Otherwise, <b>aptitude</b> will attempt to upgrade only the packages which it is instructed to upgrade. The &lt;<i>package</i>&gt;s can be extended with suffixes in the same manner as arguments to <b>aptitude install</b>, so you can also give additional instructions to <b>aptitude</b> here; for instance, <b>aptitude full-upgrade bash dash-</b> will attempt to upgrade the bash package and remove the dash package.</p>

<p><br/>
<b>Note</b>
<br/>
This command was originally named <b>dist-upgrade</b> for historical reasons, and <b>aptitude</b> still recognizes <b>dist-upgrade</b> as a synonym for <b>full-upgrade</b>.</p> <p><b>search</b></p>
<p>Searches for packages matching one of the patterns supplied on the command line. All packages which match any of the given patterns will be displayed; for instance, “<b>aptitude search '~N' edit</b>” will list all “new” packages and all packages whose name contains “edit”. For more information on search patterns, see the section “Search Patterns” in the <b>aptitude</b> reference manual.</p>
<p><br/>
<b>Note</b>
<br/>
In the example above, “<b>aptitude search '~N' edit</b>” has two arguments after <b>search</b> and thus is searching for <i>two</i> patterns: “<b>~N</b>” and “<b>edit</b>”. As described in the search pattern reference, a <i>single</i> pattern composed of two sub-patterns separated by a space (such as “<b>~N edit</b>”) matches only if <i>both</i> patterns match. Thus, the command “<b>aptitude search '~N edit'</b>” will only show “new” packages whose name contains “edit”.</p>
<p>Unless you pass the <b>-F</b> option, the output of <b>aptitude search</b> will look something like this:</p> <pre>i   apt                             - Advanced front-end for dpkg
pi  apt-build                       - frontend to apt to build, optimize and in
cp  apt-file                        - APT package searching utility -- command-
ihA raptor-utils                    - Raptor RDF Parser utilities</pre> <p>Each search result is listed on a separate line. The first character of each line indicates the current state of the package: the most common states are <b>p</b>, meaning that no trace of the package exists on the system, <b>c</b>, meaning that the package was deleted but its configuration files remain on the system, <b>i</b>, meaning that the package is installed, and <b>v</b>, meaning that the package is virtual. The second character indicates the stored action (if any; otherwise a blank space is displayed) to be performed on the package, with the most common actions being <b>i</b>, meaning that the package will be installed, <b>d</b>, meaning that the package will be deleted, and <b>p</b>, meaning that the package and its configuration files will be removed. If the third character is <b>A</b>, the package was automatically installed.</p>
<p>For a complete list of the possible state and action flags, see the section “Accessing Package Information” in the <b>aptitude</b> reference guide. To customize the output of <b>search</b>, see the command-line options <b>-F</b> and <b>--sort</b>.</p> <p><b>show</b></p>
<p>Displays detailed information about one or more packages. If a package name contains a tilde character (“<b>~</b>”) or a question mark (“<b>?</b>”), it will be treated as a search pattern and all matching packages will be displayed (see the section “Search Patterns” in the <b>aptitude</b> reference manual).</p><p>If the verbosity level is 1 or greater (i.e., at least one <b>-v</b> is present on the command-line), information about all versions of the package is displayed. Otherwise, information about the “candidate version” (the version that “<b>aptitude install</b>” would download) is displayed.</p>
<p>You can display information about a different version of the package by appending <b>=</b><b>&lt;</b><i>version</i>&gt; to the package name; you can display the version from a particular archive or release by appending <b>/</b><b>&lt;</b><i>archive</i>&gt; or <b>/</b><b>&lt;</b><i>release</i>&gt; to the package name: for instance, <b>/unstable</b> or <b>/sid</b>. If either of these is present, then only the version you request will be displayed, regardless of the verbosity level.</p>
<p>If the verbosity level is 1 or greater, the package's architecture, compressed size, filename, and md5sum fields will be displayed. If the verbosity level is 2 or greater, the select version or versions will be displayed once for each archive in which they are found.</p> <p><b>showsrc</b></p>
<p>Displays detailed information about one or more source packages.</p><p>This is a thin wrapper over <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8).</p> <p><b>source</b></p>
<p>Downloads one or more source packages.</p><p>This is a thin wrapper over <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8).</p> <p><b>versions</b></p>
<p>Displays the versions of the packages listed on the command-line.</p> <pre>$ aptitude versions wesnoth
p   1:1.4.5-1                                                             100
p   1:1.6.5-1                                    unstable                 500
p   1:1.7.14-1                                   experimental             1</pre> <p>Each version is listed on a separate line. The leftmost three characters indicate the current state, planned state (if any), and whether the package was automatically installed; for more information on their meanings, see the documentation of <b>aptitude search</b>. To the right of the version number you can find the releases from which the version is available, and the pin priority of the version.</p>
<p>If a package name contains a tilde character (“<b>~</b>”) or a question mark (“<b>?</b>”), it will be treated as a search pattern and all matching <i>versions</i> will be displayed (see the section “Search Patterns” in the <b>aptitude</b> reference manual). This means that, for instance, <b>aptitude versions '~i'</b> will display all the versions that are currently installed on the system and nothing else, not even other versions of the same packages.</p>
 <pre>$ aptitude versions '~nexim4-daemon-light'
Package exim4-daemon-light:
i   4.71-3                                                                100
p   4.71-4                                       unstable                 500
Package exim4-daemon-light-dbg:
p   4.71-4                                       unstable                 500</pre> <p>If the input is a search pattern, or if more than one package's versions are to be displayed, <b>aptitude</b> will automatically group the output by package, as shown above. You can disable this via <b>--group-by</b><b>=none</b>, in which case <b>aptitude</b> will display a single list of all the versions that were found and automatically include the package name in each output line:</p>
 <pre>$ aptitude versions --group-by=none '~nexim4-daemon-light'
i   exim4-daemon-light 4.71-3                                             100
p   exim4-daemon-light 4.71-4                    unstable                 500
p   exim4-daemon-light-dbg 4.71-4                unstable                 500</pre> <p>To disable the package name, pass <b>--show-package-names</b><b>=never</b>:</p>
 <pre>$ aptitude versions --show-package-names=never --group-by=none '~nexim4-daemon-light'
i   4.71-3                                                                100
p   4.71-4                                       unstable                 500
p   4.71-4                                       unstable                 500</pre> <p>In addition to the above options, the information printed for each version can be controlled by the command-line option <b>-F</b>. The order in which versions are displayed can be controlled by the command-line option <b>--sort</b>. To prevent <b>aptitude</b> from formatting the output into columns, use <b>--disable-columns</b>.</p> <p><b>add-user-tag</b>, <b>remove-user-tag</b></p>
<p>Adds a user tag to or removes a user tag from the selected group of packages. If a package name contains a tilde (“<b>~</b>”) or question mark (“<b>?</b>”), it is treated as a search pattern and the tag is added to or removed from all the packages that match the pattern (see the section “Search Patterns” in the <b>aptitude</b> reference manual).</p><p>User tags are arbitrary strings associated with a package. They can be used with the <b>?user-tag(</b><b>&lt;</b><i>tag</i>&gt;<b>)</b> search term, which will select all the packages that have a user tag matching &lt;<i>tag</i>&gt;.</p> <p><b>why</b>, <b>why-not</b></p>
<p>Explains the reason that a particular package should or cannot be installed on the system.</p><p>This command searches for packages that require or conflict with the given package. It displays a sequence of dependencies leading to the target package, along with a note indicating the installed state of each package in the dependency chain:</p>
 <pre>$ aptitude why kdepim
i   nautilus-data Recommends nautilus
i A nautilus      Recommends desktop-base (&gt;= 0.2)
i A desktop-base  Suggests   gnome | kde | xfce4 | wmaker
p   kde           Depends    kdepim (&gt;= 4:3.4.3)</pre> <p>The command <b>why</b> finds a dependency chain that installs the package named on the command line, as above. Note that the dependency that <b>aptitude</b> produced in this case is only a suggestion. This is because no package currently installed on this computer depends on or recommends the kdepim package; if a stronger dependency were available, <b>aptitude</b> would have displayed it.</p>
<p>In contrast, <b>why-not</b> finds a dependency chain leading to a conflict with the target package:</p>
 <pre>$ aptitude why-not textopo
i   ocaml-core          Depends   ocamlweb
i A ocamlweb            Depends   tetex-extra | texlive-latex-extra
i A texlive-latex-extra Conflicts textopo</pre> <p>If one or more &lt;<i>pattern</i>&gt;s are present (in addition to the mandatory last argument, which should be a valid &lt;<i>package</i>&gt; name), then <b>aptitude</b> will begin its search at these patterns. That is, the first package in the chain it prints to explain why &lt;<i>package</i>&gt; is or is not installed, will be a package matching the pattern in question. The patterns are considered to be package names unless they contain a tilde character (“<b>~</b>”) or a question mark (“<b>?</b>”), in which case they are treated as search patterns (see the section “Search Patterns” in the <b>aptitude</b> reference manual).</p>
<p>If no patterns are present, then <b>aptitude</b> will search for dependency chains beginning at manually installed packages. This effectively shows the packages that have caused or would cause a given package to be installed.</p>

<p><br/>
<b>Note</b>
<br/>
<b>aptitude why</b> does not perform full dependency resolution; it only displays direct relationships between packages. For instance, if A requires B, C requires D, and B and C conflict, “<b>aptitude why-not D</b>” will not produce the answer “A depends on B, B conflicts with C, and D depends on C”.</p>
<p>By default <b>aptitude</b> outputs only the “most installed, strongest, tightest, shortest” dependency chain. That is, it looks for a chain that only contains packages which are installed or will be installed; it looks for the strongest possible dependencies under that restriction; it looks for chains that avoid ORed dependencies and Provides; and it looks for the shortest dependency chain meeting those criteria. These rules are progressively weakened until a match is found.</p><p>If the verbosity level is 1 or more, then <i>all</i> the explanations <b>aptitude</b> can find will be displayed, in inverse order of relevance. If the verbosity level is 2 or more, a truly excessive amount of debugging information will be printed to standard output.</p>
<p>This command returns 0 if successful, 1 if no explanation could be constructed, and -1 if an error occurred.</p> <p><b>clean</b></p>
<p>Removes all previously downloaded <b>.deb</b> files from the package cache directory (usually /var/cache/apt/archives).</p>
<p><b>autoclean</b></p>
<p>Removes any cached packages which can no longer be downloaded. This allows you to prevent a cache from growing out of control over time without completely emptying it.</p>
<p><b>changelog</b></p>
<p>Downloads and displays the Debian changelog for each of the given source or binary packages.</p><p>By default, the changelog for the version which would be installed with “<b>aptitude install</b>” is downloaded. You can select a particular version of a package by appending <b>=</b><b>&lt;</b><i>version</i>&gt; to the package name; you can select the version from a particular archive or release by appending <b>/</b><b>&lt;</b><i>archive</i>&gt; or <b>/</b><b>&lt;</b><i>release</i>&gt; to the package name (for instance, <b>/unstable</b> or <b>/sid</b>).</p> <p><b>download</b></p>
<p>Downloads the <b>.deb</b> file for the given package to the current directory.</p><p>This is a thin wrapper over <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8).</p> <p><b>extract-cache-subset</b></p>
<p>Copy the apt configuration directory (<b>/etc/apt</b>) and a subset of the package database to the specified directory. If no packages are listed, the entire package database is copied; otherwise only the entries corresponding to the named packages are copied. Each package name may be a search pattern, and all the packages matching that pattern will be selected (see the section “Search Patterns” in the <b>aptitude</b> reference manual). Any existing package database files in the output directory will be overwritten.</p><p>Dependencies in binary package stanzas will be rewritten to remove references to packages not in the selected set.</p> <p><b>help</b></p>
<p>Displays a brief summary of the available commands and options.</p> <h2>OPTIONS</h2>
<p>The following options may be used to modify the behavior of the actions described above. Note that while all options will be accepted for all commands, some options don't apply to particular commands and will be ignored by those commands.</p>
<p><b>--add-user-tag </b><b>&lt;</b><i>tag</i>&gt;</p>
<p>For <b>full-upgrade</b>, <b>safe-upgrade</b>, <b>forbid-version</b>, <b>hold</b>, <b>install</b>, <b>keep-all</b>, <b>markauto</b>, <b>unmarkauto</b>, <b>purge</b>, <b>reinstall</b>, <b>remove</b>, <b>unhold</b>, and <b>unmarkauto</b>: add the user tag &lt;<i>tag</i>&gt; to all packages that are installed, removed, or upgraded by this command as if with the <b>add-user-tag</b> command.</p>
<p><b>--add-user-tag-to </b><b>&lt;</b><i>tag</i>&gt;<b>,</b><b>&lt;</b><i>pattern</i>&gt;</p>
<p>For <b>full-upgrade</b>, <b>safe-upgrade</b>, <b>forbid-version</b>, <b>hold</b>, <b>install</b>, <b>keep-all</b>, <b>markauto</b>, <b>unmarkauto</b>, <b>purge</b>, <b>reinstall</b>, <b>remove</b>, <b>unhold</b>, and <b>unmarkauto</b>: add the user tag &lt;<i>tag</i>&gt; to all packages that match &lt;<i>pattern</i>&gt; as if with the <b>add-user-tag</b> command. The pattern is a search pattern as described in the section “Search Patterns” in the <b>aptitude</b> reference manual.</p><p>For instance, <b>aptitude safe-upgrade --add-user-tag-to &quot;new-installs,?action(install)&quot;</b> will add the tag <b>new-installs</b> to all the packages installed by the <b>safe-upgrade</b> command.</p> <p><b>--allow-new-upgrades</b></p>
<p>When the safe resolver is being used (i.e., <b>--safe-resolver</b> was passed, the action is <b>safe-upgrade</b>, or <b>Aptitude::Always-Use-Safe-Resolver</b> is set to <b>true</b>), allow the dependency resolver to install upgrades for packages regardless of the value of <b>Aptitude::Safe-Resolver::No-New-Upgrades</b>.</p>
<p><b>--allow-new-installs</b></p>
<p>Allow the <b>safe-upgrade</b> command to install new packages; when the safe resolver is being used (i.e., <b>--safe-resolver</b> was passed, the action is <b>safe-upgrade</b>, or <b>Aptitude::Always-Use-Safe-Resolver</b> is set to <b>true</b>), allow the dependency resolver to install new packages. This option takes effect regardless of the value of <b>Aptitude::Safe-Resolver::No-New-Installs</b>.</p>
<p><b>--allow-untrusted</b></p>
<p>Install packages from untrusted sources without prompting. You should only use this if you know what you are doing, as it could easily compromise your system's security.</p>
<p><b>--disable-columns</b></p>
<p>This option causes <b>aptitude search</b> and <b>aptitude versions</b> to output their results without any special formatting. In particular: normally <b>aptitude</b> will add whitespace or truncate search results in an attempt to fit its results into vertical “columns”. With this flag, each line will be formed by replacing any format escapes in the format string with the corresponding text; column widths will be ignored.</p><p>For instance, the first few lines of output from “<b>aptitude search -F '%p %V' --disable-columns libedataserver</b>” might be:</p>
 <pre>disksearch 1.2.1-3
hp-search-mac 0.1.3
libbsearch-ruby 1.5-5
libbsearch-ruby1.8 1.5-5
libclass-dbi-abstractsearch-perl 0.07-2
libdbix-fulltextsearch-perl 0.73-10</pre> <p>As in the above example, <b>--disable-columns</b> is often useful in combination with a custom display format set using the command-line option <b>-F</b>.</p>
<p>This corresponds to the configuration option <b>Aptitude::CmdLine::Disable-Columns</b>.</p> <p><b>-D</b>, <b>--show-deps</b></p>
<p>For commands that will install or remove packages (<b>install</b>, <b>full-upgrade</b>, etc), show brief explanations of automatic installations and removals.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Show-Deps</b>.</p> <p><b>-d</b>, <b>--download-only</b></p>
<p>Download packages to the package cache as necessary, but do not install or remove anything. By default, the package cache is stored in /var/cache/apt/archives.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Download-Only</b>.</p> <p><b>-F</b> &lt;<i>format</i>&gt;, <b>--display-format</b> &lt;<i>format</i>&gt;</p>
<p>Specify the format which should be used to display output from the <b>search</b> and <b>versions</b> commands. For instance, passing “<b>%p %v %V</b>” for &lt;<i>format</i>&gt; will display a package's name, followed by its currently installed version and its candidate version (see the section “Customizing how packages are displayed” in the <b>aptitude</b> reference manual for more information).</p><p>The command-line option <b>--disable-columns</b> is often useful in combination with <b>-F</b>.</p>
<p>For <b>search</b>, this corresponds to the configuration option <b>Aptitude::CmdLine::Package-Display-Format</b>; for <b>versions</b>, this corresponds to the configuration option <b>Aptitude::CmdLine::Version-Display-Format</b>.</p> <p><b>-f</b></p>
<p>Try hard to fix the dependencies of broken packages, even if it means ignoring the actions requested on the command line.</p><p>This corresponds to the configuration item <b>Aptitude::CmdLine::Fix-Broken</b>.</p> <p><b>--full-resolver</b></p>
<p>When package dependency problems are encountered, use the default “full” resolver to solve them. Unlike the “safe” resolver activated by <b>--safe-resolver</b>, the full resolver will happily remove packages to fulfill dependencies. It can resolve more situations than the safe algorithm, but its solutions are more likely to be undesirable.</p><p>This option can be used to force the use of the full resolver even when <b>Aptitude::Always-Use-Safe-Resolver</b> is true.</p> <p><b>--group-by</b> &lt;<i>grouping-mode</i>&gt;</p>
<p>Control how the <b>versions</b> command groups its output. The following values are recognized:</p>
<p>•<b>archive</b> to group packages by the archive they occur in (“<b>stable</b>”, “<b>unstable</b>”, etc). If a package occurs in several archives, it will be displayed in each of them.</p>

<p>•<b>auto</b> to group versions by their package unless there is exactly one argument and it is not a search pattern.</p>

<p>•<b>none</b> to display all the versions in a single list without any grouping.</p>

<p>•<b>package</b> to group versions by their package.</p>

<p>•<b>source-package</b> to group versions by their source package.</p>

<p>•<b>source-version</b> to group versions by their source package and source version.</p>
<p>This corresponds to the configuration option <b>Aptitude::CmdLine::Versions-Group-By</b>.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display a brief help message. Identical to the <b>help</b> action.</p>
<p><b>--log-file=</b><b>&lt;</b><i>file</i>&gt;</p>
<p>If &lt;<i>file</i>&gt; is a nonempty string, log messages will be written to it, except that if &lt;<i>file</i>&gt; is “<b>-</b>”, the messages will be written to standard output instead. If this option appears multiple times, the last occurrence is the one that will take effect.</p><p>This does not affect the log of installations that <b>aptitude</b> has performed (/var/log/aptitude); the log messages written using this configuration include internal program events, errors, and debugging messages. See the command-line option <b>--log-level</b> to get more control over what gets logged.</p>
<p>This corresponds to the configuration option <b>Aptitude::Logging::File</b>.</p> <p><b>--log-level=</b><b>&lt;</b><i>level</i>&gt;, <b>--log-level=</b><b>&lt;</b><i>category</i>&gt;<b>:</b><b>&lt;</b><i>level</i>&gt;</p>
<p><b>--log-level=</b><b>&lt;</b><i>level</i>&gt; causes <b>aptitude</b> to only log messages whose level is &lt;<i>level</i>&gt; or higher. For instance, setting the log level to <b>error</b> will cause only messages at the log levels <b>error</b> and <b>fatal</b> to be displayed; all others will be hidden. Valid log levels (in descending order) are <b>off</b>, <b>fatal</b>, <b>error</b>, <b>warn</b>, <b>info</b>, <b>debug</b>, and <b>trace</b>. The default log level is <b>warn</b>.</p><p><b>--log-level=</b><b>&lt;</b><i>category</i>&gt;<b>:</b><b>&lt;</b><i>level</i>&gt; causes messages in &lt;<i>category</i>&gt; to only be logged if their level is &lt;<i>level</i>&gt; or higher.</p>
<p><b>--log-level</b> may appear multiple times on the command line; the most specific setting is the one that takes effect, so if you pass <b>--log-level=aptitude.resolver:fatal</b> and <b>--log-level=aptitude.resolver.hints.match:trace</b>, then messages in <b>aptitude.resolver.hints.parse</b> will only be printed if their level is <b>fatal</b>, but all messages in <b>aptitude.resolver.hints.match</b> will be printed. If you set the level of the same category two or more times, the last setting is the one that will take effect.</p>
<p>This does not affect the log of installations that <b>aptitude</b> has performed (/var/log/aptitude); the log messages written using this configuration include internal program events, errors, and debugging messages. See the command-line option <b>--log-file</b> to change where log messages go.</p>
<p>This corresponds to the configuration group <b>Aptitude::Logging::Levels</b>.</p> <p><b>--log-resolver</b></p>
<p>Set some standard log levels related to the resolver, to produce logging output suitable for processing with automated tools. This is equivalent to the command-line options <b>--log-level=aptitude.resolver.search:trace --log-level=aptitude.resolver.search.tiers:info</b>.</p>
<p><b>--no-new-installs</b></p>
<p>Prevent <b>safe-upgrade</b> from installing any new packages; when the safe resolver is being used (i.e., <b>--safe-resolver</b> was passed or <b>Aptitude::Always-Use-Safe-Resolver</b> is set to <b>true</b>), forbid the dependency resolver from installing new packages. This option takes effect regardless of the value of <b>Aptitude::Safe-Resolver::No-New-Installs</b>.</p><p>This mimics the historical behavior of <b>apt-get upgrade</b>.</p> <p><b>--no-new-upgrades</b></p>
<p>When the safe resolver is being used (i.e., <b>--safe-resolver</b> was passed or <b>Aptitude::Always-Use-Safe-Resolver</b> is set to <b>true</b>), forbid the dependency resolver from installing upgrades for packages regardless of the value of <b>Aptitude::Safe-Resolver::No-New-Upgrades</b>.</p>
<p><b>--no-show-resolver-actions</b></p>
<p>Do not display the actions performed by the “safe” resolver, overriding any configuration option or earlier <b>--show-resolver-actions</b>.</p>
<p><b>-O</b> &lt;<i>order</i>&gt;, <b>--sort</b> &lt;<i>order</i>&gt;</p>
<p>Specify the order in which output from the <b>search</b> and <b>versions</b> commands should be displayed. For instance, passing “<b>installsize</b>” for &lt;<i>order</i>&gt; will list packages in order according to their size when installed (see the section “Customizing how packages are sorted” in the <b>aptitude</b> reference manual for more information).</p><p>Prepending the order keyword with a tilde character (<b>~</b>) reverses the order from ascending to descending.</p>
<p>The default sort order is <b>name,version</b>.</p> <p><b>-o</b> &lt;<i>key</i>&gt;<b>=</b>&lt;<i>value</i>&gt;</p>
<p>Set a configuration file option directly; for instance, use <b>-o Aptitude::Log=/tmp/my-log</b> to log <b>aptitude</b>'s actions to /tmp/my-log. For more information on configuration file options, see the section “Configuration file reference” in the <b>aptitude</b> reference manual.</p>
<p><b>-P</b>, <b>--prompt</b></p>
<p>Always display a prompt before downloading, installing or removing packages, even when no actions other than those explicitly requested will be performed.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Always-Prompt</b>.</p> <p><b>--purge-unused</b></p>
<p>If <b>Aptitude::Delete-Unused</b> is set to “<b>true</b>” (its default), then in addition to removing each package that is no longer required by any installed package, <b>aptitude</b> will also purge them, removing their configuration files and perhaps other important data. For more information about which packages are considered to be “unused”, see the section “Managing Automatically Installed Packages” in the <b>aptitude</b> reference manual. <i>THIS OPTION CAN CAUSE DATA LOSS! DO NOT USE IT UNLESS YOU KNOW WHAT YOU ARE DOING!</i></p><p>This corresponds to the configuration option <b>Aptitude::Purge-Unused</b>.</p> <p><b>-q</b><b>[=&lt;</b><i>n</i>&gt;], <b>--quiet</b><b>[=&lt;</b><i>n</i>&gt;]</p>
<p>Suppress all incremental progress indicators, thus making the output loggable. This may be supplied multiple times to make the program quieter, but unlike <b>apt-get</b>, <b>aptitude</b> does not enable <b>-y</b> when <b>-q</b> is supplied more than once.</p><p>The optional <b>=</b><b>&lt;</b><i>n</i>&gt; may be used to directly set the amount of quietness (for instance, to override a setting in /etc/apt/apt.conf); it causes the program to behave as if <b>-q</b> had been passed exactly &lt;<i>n</i>&gt; times.</p> <p><b>-R</b>, <b>--without-recommends</b></p>
<p>Do <i>not</i> treat recommendations as dependencies when installing new packages (this overrides settings in /etc/apt/apt.conf and ~/.aptitude/config). Packages previously installed due to recommendations will not be removed.</p><p>This corresponds to the pair of configuration options <b>APT::Install-Recommends</b> and <b>APT::AutoRemove::RecommendsImportant</b>.</p> <p><b>-r</b>, <b>--with-recommends</b></p>
<p>Treat recommendations as dependencies when installing new packages (this overrides settings in /etc/apt/apt.conf and ~/.aptitude/config).</p><p>This corresponds to the configuration option <b>APT::Install-Recommends</b></p> <p><b>--remove-user-tag </b><b>&lt;</b><i>tag</i>&gt;</p>
<p>For <b>full-upgrade</b>, <b>safe-upgrade</b> <b>forbid-version</b>, <b>hold</b>, <b>install</b>, <b>keep-all</b>, <b>markauto</b>, <b>unmarkauto</b>, <b>purge</b>, <b>reinstall</b>, <b>remove</b>, <b>unhold</b>, and <b>unmarkauto</b>: remove the user tag &lt;<i>tag</i>&gt; from all packages that are installed, removed, or upgraded by this command as if with the <b>add-user-tag</b> command.</p>
<p><b>--remove-user-tag-from </b><b>&lt;</b><i>tag</i>&gt;<b>,</b><b>&lt;</b><i>pattern</i>&gt;</p>
<p>For <b>full-upgrade</b>, <b>safe-upgrade</b> <b>forbid-version</b>, <b>hold</b>, <b>install</b>, <b>keep-all</b>, <b>markauto</b>, <b>unmarkauto</b>, <b>purge</b>, <b>reinstall</b>, <b>remove</b>, <b>unhold</b>, and <b>unmarkauto</b>: remove the user tag &lt;<i>tag</i>&gt; from all packages that match &lt;<i>pattern</i>&gt; as if with the <b>remove-user-tag</b> command. The pattern is a search pattern as described in the section “Search Patterns” in the <b>aptitude</b> reference manual.</p><p>For instance, <b>aptitude safe-upgrade --remove-user-tag-from &quot;not-upgraded,?action(upgrade)&quot;</b> will remove the <b>not-upgraded</b> tag from all packages that the <b>safe-upgrade</b> command is able to upgrade.</p> <p><b>-s</b>, <b>--simulate</b></p>
<p>In command-line mode, print the actions that would normally be performed, but don't actually perform them. This does not require root privileges. In the visual interface, always open the cache in read-only mode regardless of whether you are root.</p><p>This corresponds to the configuration option <b>Aptitude::Simulate</b>.</p> <p><b>--safe-resolver</b></p>
<p>When package dependency problems are encountered, use a “safe” algorithm to solve them. This resolver attempts to preserve as many of your choices as possible; it will never remove a package or install a version of a package other than the package's default candidate version. It is the same algorithm used in <b>safe-upgrade</b>; indeed, <b>aptitude --safe-resolver full-upgrade</b> is equivalent to <b>aptitude safe-upgrade</b>. Because <b>safe-upgrade</b> always uses the safe resolver, it does not accept the <b>--safe-resolver</b> flag.</p><p>This option is equivalent to setting the configuration variable <b>Aptitude::Always-Use-Safe-Resolver</b> to <b>true</b>.</p> <p><b>--schedule-only</b></p>
<p>For commands that modify package states, schedule operations to be performed in the future, but don't perform them. You can execute scheduled actions by running <b>aptitude install</b> with no arguments. This is equivalent to making the corresponding selections in visual mode, then exiting the program normally.</p><p>For instance, <b>aptitude --schedule-only install evolution</b> will schedule the <b>evolution</b> package for later installation.</p> <p><b>--show-package-names</b> &lt;<i>when</i>&gt;</p>
<p>Controls when the <b>versions</b> command shows package names. The following settings are allowed:</p>
<p>•<b>always</b>: display package names every time that <b>aptitude versions</b> runs.</p>

<p>•<b>auto</b>: display package names when <b>aptitude versions</b> runs if the output is not grouped by package, and either there is a pattern-matching argument or there is more than one argument.</p>

<p>•<b>never</b>: never display package names in the output of <b>aptitude versions</b>.</p>
<p>This option corresponds to the configuration item <b>Aptitude::CmdLine::Versions-Show-Package-Names</b>.</p> <p><b>--show-resolver-actions</b></p>
<p>Display the actions performed by the “safe” resolver and by <b>safe-upgrade</b>.</p><p>When executing the command <b>safe-upgrade</b> or when the option --safe-resolver is present, <b>aptitude</b> will display a summary of the actions performed by the resolver before printing the installation preview. This is equivalent to the configuration option <b>Aptitude::Safe-Resolver::Show-Resolver-Actions</b>.</p> <p><b>--show-summary</b><b>[=&lt;</b><i>MODE</i>&gt;]</p>
<p>Changes the behavior of “<b>aptitude why</b>” to summarize each dependency chain that it outputs, rather than displaying it in long form. If this option is present and &lt;<i>MODE</i>&gt; is not “<b>no-summary</b>”, chains that contain Suggests dependencies will not be displayed: combine <b>--show-summary</b> with <b>-v</b> to see a summary of all the reasons for the target package to be installed.</p><p>&lt;<i>MODE</i>&gt; can be any one of the following:</p>

<p>1.<b>no-summary</b>: don't show a summary (the default behavior if <b>--show-summary</b> is not present).</p>

<p>2.<b>first-package</b>: display the first package in each chain. This is the default value of &lt;<i>MODE</i>&gt; if it is not present.</p>

<p>3.<b>first-package-and-type</b>: display the first package in each chain, along with the strength of the weakest dependency in the chain.</p>

<p>4.<b>all-packages</b>: briefly display each chain of dependencies leading to the target package.</p>

<p>5.<b>all-packages-with-dep-versions</b>: briefly display each chain of dependencies leading to the target package, including the target version of each dependency.</p>
<p>This option corresponds to the configuration item <b>Aptitude::CmdLine::Show-Summary</b>; if <b>--show-summary</b> is present on the command-line, it will override <b>Aptitude::CmdLine::Show-Summary</b>.</p>
<p><b>Example 12. Usage of --show-summary</b> <b>--show-summary</b> used with <b>-v</b> to display all the reasons a package is installed:</p>
 <pre>$ aptitude -v --show-summary why foomatic-db
Packages requiring foomatic-db:
  cupsys-driver-gutenprint
  foomatic-db-engine
  foomatic-db-gutenprint
  foomatic-db-hpijs
  foomatic-filters-ppds
  foomatic-gui
  kde
  printconf
  wine
$ aptitude -v --show-summary=first-package-and-type why foomatic-db
Packages requiring foomatic-db:
  [Depends] cupsys-driver-gutenprint
  [Depends] foomatic-db-engine
  [Depends] foomatic-db-gutenprint
  [Depends] foomatic-db-hpijs
  [Depends] foomatic-filters-ppds
  [Depends] foomatic-gui
  [Depends] kde
  [Depends] printconf
  [Depends] wine
$ aptitude -v --show-summary=all-packages why foomatic-db
Packages requiring foomatic-db:
  cupsys-driver-gutenprint D: cups-driver-gutenprint D: cups R: foomatic-filters R: foomatic-db-engine D: foomatic-db
  foomatic-filters-ppds D: foomatic-filters R: foomatic-db-engine D: foomatic-db
  kde D: kdeadmin R: system-config-printer-kde D: system-config-printer R: hal-cups-utils D: cups R: foomatic-filters R: foomatic-db-engine D: foomatic-db
  wine D: libwine-print D: cups-bsd R: cups R: foomatic-filters R: foomatic-db-engine D: foomatic-db
  foomatic-db-engine D: foomatic-db
  foomatic-db-gutenprint D: foomatic-db
  foomatic-db-hpijs D: foomatic-db
  foomatic-gui D: python-foomatic D: foomatic-db-engine D: foomatic-db
  printconf D: foomatic-db
$ aptitude -v --show-summary=all-packages-with-dep-versions why foomatic-db
Packages requiring foomatic-db:
  cupsys-driver-gutenprint D: cups-driver-gutenprint (&gt;= 5.0.2-4) D: cups (&gt;= 1.3.0) R: foomatic-filters (&gt;= 4.0) R: foomatic-db-engine (&gt;= 4.0) D: foomatic-db (&gt;= 20090301)
  foomatic-filters-ppds D: foomatic-filters R: foomatic-db-engine (&gt;= 4.0) D: foomatic-db (&gt;= 20090301)
  kde D: kdeadmin (&gt;= 4:3.5.5) R: system-config-printer-kde (&gt;= 4:4.2.2-1) D: system-config-printer (&gt;= 1.0.0) R: hal-cups-utils D: cups R: foomatic-filters (&gt;= 4.0) R: foomatic-db-engine (&gt;= 4.0) D: foomatic-db (&gt;= 20090301)
  wine D: libwine-print (= 1.1.15-1) D: cups-bsd R: cups R: foomatic-filters (&gt;= 4.0) R: foomatic-db-engine (&gt;= 4.0) D: foomatic-db (&gt;= 20090301)
  foomatic-db-engine D: foomatic-db
  foomatic-db-gutenprint D: foomatic-db
  foomatic-db-hpijs D: foomatic-db
  foomatic-gui D: python-foomatic (&gt;= 0.7.9.2) D: foomatic-db-engine D: foomatic-db (&gt;= 20090301)
  printconf D: foomatic-db
	    </pre> <p><b>--show-summary</b> used to list a chain on one line:</p>
 <pre>$ aptitude --show-summary=all-packages why aptitude-gtk libglib2.0-data
Packages requiring libglib2.0-data:
  aptitude-gtk D: libglib2.0-0 R: libglib2.0-data</pre> <p><b>-t</b> &lt;<i>release</i>&gt;, <b>--target-release</b> &lt;<i>release</i>&gt;</p>
<p>Set the release from which packages should be installed. For instance, “<b>aptitude -t experimental ...</b>” will install packages from the experimental distribution unless you specify otherwise.</p><p>This will affect the default candidate version of packages according to the rules described in <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5).</p>
<p>This corresponds to the configuration item <b>APT::Default-Release</b>.</p> <p><b>-V</b>, <b>--show-versions</b></p>
<p>Show which versions of packages will be installed.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Show-Versions</b>.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Causes some commands (for instance, <b>show</b>) to display extra information. This may be supplied multiple times to get more and more information.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Verbose</b>.</p> <p><b>--version</b></p>
<p>Display the version of <b>aptitude</b> and some information about how it was compiled.</p>
<p><b>--visual-preview</b></p>
<p>When installing or removing packages from the command line, instead of displaying the usual prompt, start up the visual interface and display its preview screen.</p>
<p><b>-W</b>, <b>--show-why</b></p>
<p>In the preview displayed before packages are installed or removed, show which manually installed package requires each automatically installed package. For instance:</p> <pre>$ aptitude --show-why install mediawiki
...
The following NEW packages will be installed:
  libapache2-mod-php5{a} (for mediawiki)  mediawiki  php5{a} (for mediawiki)
  php5-cli{a} (for mediawiki)  php5-common{a} (for mediawiki)
  php5-mysql{a} (for mediawiki)</pre> <p>When combined with <b>-v</b> or a non-zero value for <b>Aptitude::CmdLine::Verbose</b>, this displays the entire chain of dependencies that lead each package to be installed. For instance:</p>
 <pre>$ aptitude -v --show-why install libdb4.2-dev
The following NEW packages will be installed:
  libdb4.2{a} (libdb4.2-dev D: libdb4.2)  libdb4.2-dev
The following packages will be REMOVED:
  libdb4.4-dev{a} (libdb4.2-dev C: libdb-dev P&lt;- libdb-dev)</pre> <p>This option will also describe why packages are being removed, as shown above. In this example, libdb4.2-dev conflicts with libdb-dev, which is provided by libdb-dev.</p>
<p>This argument corresponds to the configuration option <b>Aptitude::CmdLine::Show-Why</b> and displays the same information that is computed by <b>aptitude why</b> and <b>aptitude why-not</b>.</p> <p><b>-w</b> &lt;<i>width</i>&gt;, <b>--width</b> &lt;<i>width</i>&gt;</p>
<p>Specify the display width which should be used for output from the <b>search</b> and <b>versions</b> commands (in the command line).</p><p>By default and when the output is seen directly in a terminal, the terminal width is used. When the output is redirected or piped, a very large &quot;unlimited&quot; line width is used, and this option is ignored.</p>
<p>This corresponds to the configuration option <b>Aptitude::CmdLine::Package-Display-Width</b></p> <p><b>-y</b>, <b>--assume-yes</b></p>
<p>When a yes/no prompt would be presented, assume that the user entered “yes”. In particular, suppresses the prompt that appears when installing, upgrading, or removing packages. Prompts for “dangerous” actions, such as removing essential packages, will still be displayed. This option overrides <b>-P</b>.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Assume-Yes</b>.</p> <p><b>-Z</b></p>
<p>Show how much disk space will be used or freed by the individual packages being installed, upgraded, or removed.</p><p>This corresponds to the configuration option <b>Aptitude::CmdLine::Show-Size-Changes</b>.</p> <p>The following options apply to the visual mode of the program, but are primarily for internal use; you generally won't need to use them yourself.</p>
<p><b>--autoclean-on-startup</b></p>
<p>Deletes old downloaded files when the program starts (equivalent to starting the program and immediately selecting Actions → Clean obsolete files). You cannot use this option and “<b>--clean-on-startup</b>”, “<b>-i</b>”, or “<b>-u</b>” at the same time.</p>
<p><b>--clean-on-startup</b></p>
<p>Cleans the package cache when the program starts (equivalent to starting the program and immediately selecting Actions → Clean package cache). You cannot use this option and “<b>--autoclean-on-startup</b>”, “<b>-i</b>”, or “<b>-u</b>” at the same time.</p>
<p><b>-i</b></p>
<p>Displays a download preview when the program starts (equivalent to starting the program and immediately pressing “g”). You cannot use this option and “<b>--autoclean-on-startup</b>”, “<b>--clean-on-startup</b>”, or “<b>-u</b>” at the same time.</p>
<p><b>-S</b> &lt;<i>fname</i>&gt;</p>
<p>Loads the extended state information from &lt;<i>fname</i>&gt; instead of the standard state file.</p>
<p><b>-u</b></p>
<p>Begins updating the package lists as soon as the program starts. You cannot use this option and “<b>--autoclean-on-startup</b>”, “<b>--clean-on-startup</b>”, or “<b>-i</b>” at the same time.</p> <h2>ENVIRONMENT</h2>
<p><b>HOME</b></p>
<p>If $HOME/.aptitude exists, <b>aptitude</b> will store its configuration file in $HOME/.aptitude/config. Otherwise, it will look up the current user's home directory using <b>getpwuid</b>(2) and place its configuration file there.</p>
<p><b>PAGER</b></p>
<p>If this environment variable is set, <b>aptitude</b> will use it to display changelogs when “<b>aptitude changelog</b>” is invoked. If not set, it defaults to <b>more</b>.</p>
<p><b>TMP</b></p>
<p>If <b>TMPDIR</b> is unset, <b>aptitude</b> will store its temporary files in <b>TMP</b> if that variable is set. Otherwise, it will store them in /tmp.</p>
<p><b>TMPDIR</b></p>
<p><b>aptitude</b> will store its temporary files in the directory indicated by this environment variable. If <b>TMPDIR</b> is not set, then <b>TMP</b> will be used; if <b>TMP</b> is also unset, then <b>aptitude</b> will use /tmp.</p> <h2>FILES</h2>
<p>/var/lib/aptitude/pkgstates</p>
<p>The file in which stored package states and some package flags are stored.</p>
<p>/etc/apt/apt.conf, /etc/apt/apt.conf.d/*, ~/.aptitude/config</p>
<p>The configuration files for <b>aptitude</b>. ~/.aptitude/config overrides /etc/apt/apt.conf. See <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for documentation of the format and contents of these files.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8), /usr/share/doc/aptitude/html/&lt;<i>lang</i>&gt;/index.html from the package aptitude-doc-&lt;<i>lang</i>&gt;</p> <h2>AUTHORS</h2>
<p><b>Daniel Burrows</b> &lt;dburrows@debian.org&gt;</p>
<p>Main author of the document.</p>
<p><b>Manuel A. Fernandez Montecelo</b> &lt;mafm@debian.org&gt;</p>
<p>Main maintainer after Daniel Burrows, documentation about new features, corrections and formatting.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2011 Daniel Burrows.</p>
<p>Copyright 2014-2016 Manuel A. Fernandez Montecelo</p>
<p>This manual page is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This manual page is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
