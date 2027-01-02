---
title: "dh-make-perl(1)"
name: "dh-make-perl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-make-perl/"
description: "dh-make-perl – Create debian source packages from Perl modules"
---

<p>dh-make-perl – Create debian source packages from Perl modules</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>dh-make-perl [make] {<i>SOURCE_DIR</i> | --cpan <i>MODULE</i>|<i>DIST</i>} <i>options...</i></dt> 
 
<dt>dh-make-perl refresh {<i>--only ...</i>} [directory]</dt> 
 
<dt>dh-make-perl locate Foo::Bar ...</dt> 
 
<dt>dh-make-perl refresh-cache</dt> 
 
<dt>dh-make-perl dump-config</dt> 
 
<dt>dh-make-perl help</dt> 
 
<dt>cpan2deb <i>MODULE</i>|<i>DIST</i> <i>options...</i></dt> 
 
<dt>cpan2dsc <i>MODULE</i>|<i>DIST</i> <i>options...</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>dh-make-perl</b> will create the files required to build a debian source package out of a Perl module or CPAN distribution. This works for most simple packages and is also useful for getting started with packaging Perl modules.</p>
<p>You can specify a module or distribution name with the --cpan switch and <b>dh-make-perl</b> will download it for you from a CPAN mirror, or you can specify the directory with the already unpacked sources. If neither --cpan nor a directory is given as argument, <b>dh-make-perl</b> tries to create a Perl package from the data in the current directory.</p>
<p>You can build and install the debian binary package using the &quot;--build&quot; and &quot;--install&quot; command line switches.</p>
<p>If <b>dh-make-perl</b> is called as</p>

<pre>    cpan2deb &lt;options...&gt; Foo::Bar
</pre>
<p>it behaves like</p>

<pre>    dh-make-perl make &lt;options...&gt; --build --cpan Foo::Bar
</pre>
<p>If <b>dh-make-perl</b> is called as</p>

<pre>    cpan2dsc &lt;options...&gt; Foo::Bar
</pre>
<p>it behaves like</p>

<pre>    dh-make-perl make &lt;options...&gt; --build-source --cpan Foo::Bar
</pre>
<p>Using this program is no excuse for not reading the debian developer documentation, including the Debian policy, the Debian Perl policy, the packaging manual and so on.</p> <h3>COMMANDS</h3>
<dl> 
<dt>make</dt> 
<dd>Default command if no command is given. Creates &quot;debianisation&quot; from scratch. Fails with an error if <i>debian/</i> directory already exists.</dd> 
<dt>refresh [directory]</dt> 
<dd>For refreshing a package. &quot;directory&quot; defaults to the current working directory. Rebuilds <i>debian/copyright</i>, <i>debian/rules</i> using the current templates. Before any changes are made to these files, a backup copy is created with a .bak suffix. <p>This is useful when <i>debian/rules</i> was created using older templates and doesn't contain much customizations. As always, you're strongly encouraged to verify if <i>debian/rules</i> looks sane.</p> <p>&quot;refresh&quot; also tries to update dependency lists in <i>debian/control</i> from <i>META.yml</i>.</p> <p>When updating <i>debian/copyright</i> dh-make-perl tries to be clever about remembering email addresses. It gets the list of copyright holders and their emails for <i>debian/*</i> from the sign off lines in <i>debian/changelog</i>. However to allow for email addresses changing, it looks for change lines of the form</p>  <pre>      * Email change: Debbie Devlin -&gt; devlin@debian.org
    </pre> <p>So now &quot;Debbie Devlin &lt;devlin@debian.org&gt;&quot; will be used in the copyright instead of &quot;Debbie Devlin &lt;debbie@devlin.org&gt;&quot;.</p> </dd> 
<dt><b>--only</b> | <b>-o</b> <i>control|copyright|docs|examples|rules</i></dt> 
<dd>This option allows one to update only one or more file(s) in the debian/ directory when <b>dh-make-perl</b> is run in &quot;refresh&quot; mode. Filenames are separated by a comma. The option can be given multiple times, accumulating arguments.</dd> 
<dt>locate <i>MODULE</i> ...</dt> 
<dd>Tries to locate the package that contains the given Perl <i>MODULE</i>s. <p>Example:</p>  <pre>    dh-make-perl locate IPC::Run3 XML::Tidy
    </pre> </dd> 
<dt>refresh-cache</dt> 
<dd><b>dh-make-perl</b> parses the Contents files, fetched by <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1) and stores the result in a cache. The cache is refreshed automatically if it is older than any Contents file. However, if you run <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1) in your nightly cron job, the first time you run <b>dh-make-perl</b> during the day, you shall wait for the cache to be reconstructed. With this option, you can move the cache re-creation to the cron job, right after &quot;apt-file update&quot;. <p>Does nothing if the cache is newer that the Contents files.</p> </dd> 
<dt>dump-config</dt> 
<dd>Causes the current config, including any default settings to be printed to the standard output. <p>Useful for populating dh-make-perl.conf file.</p> </dd> 
<dt>help</dt> 
<dd>Displays short usage information.</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>--arch</b> <i>any</i> | <i>all</i></dt> 
<dd>This switches between arch-dependent and arch-independent packages. If <b>--arch</b> isn't used, <b>dh-make-perl</b> uses a relatively good-working algorithms to decide this alone.</dd> 
<dt><b>--backups</b> | <b>--no-backups</b></dt> 
<dd>In &quot;refresh&quot; mode, create backups of <i>debian/copyright</i> and <i>debian/rules</i> before overwriting them. On by default.</dd> 
<dt><b>--basepkgs</b></dt> 
<dd>Explicitly gives a comma-separated list of packages to consider &quot;base&quot; packages (i.e. packages that should always be available in Debian systems). This option defaults to &quot;perl,perl-base&quot; - it is used to check for module dependencies. If a needed module is in the &quot;basepkgs&quot;, it won't be mentioned in the &quot;depends:&quot; field of &quot;debian/control&quot;. <p>If this option is specified, the above mentioned default packages will not be included (but will be mentioned as explicit dependencies in the resulting package). You can, of course, mention your own modules and explicitly specify the default values.</p> <p>Note that this option should be used sparingly and with care, as it might lead to packages not being rebuildable because of unfulfilled dependencies.</p> </dd> 
<dt><b>--bdepends</b> <i>BUILD-DEPENDS</i></dt> 
<dd>Manually specify a string to be <b>added</b> to the module's build-dependencies (that is, the packages and their versions that have to be installed in order to successfully build the package). Keep in mind that packages generated by <b>dh-make-perl</b> require debhelper to be specified as a build dependency. Same note as for --depends applies here - use only when needed.</dd> 
<dt><b>--bdependsi</b> <i>BUILD-DEPENDS-INDEP</i></dt> 
<dd>Manually specify a string to be <b>added</b> to the module's build-dependencies for architecture-independent builds. Same notes as those for the --depends and --bdepends options apply here.</dd> 
<dt><b>--build</b></dt> 
<dd>Builds the binary package (i.e. the .deb file) after setting the package directory up. <p>NB: This builds only a binary package (by calling &quot;fakeroot debian/rules binary&quot;) and does not sign the package. It is meant for a quick local install of a package, not for creating a package ready for submission to the Debian archive.</p> </dd> 
<dt><b>--build-script</b> <i>path</i></dt> 
<dd>Use specified script for building the binary package. The script is run in the working directory, where <i>debian/</i> directory is, with no arguments. The result of the build process is expected to appear in the parent directory.</dd> 
<dt><b>--build-source</b></dt> 
<dd>Builds the source package (i.e. the .dsc and .debian.tar.gz files) after setting the package directory up. <p>NB: This builds only a source package (by calling &quot;dpkg-source -b&quot;) and does not sign the package. It is meant for a quick local install of a source package to be thrown into e.g. a pbuilder, not for creating a source package ready for submission to the Debian archive.</p> </dd> 
<dt><b>--closes</b> <i>ITPBUG</i></dt> 
<dd>Manually specify the ITP bug number that this package closes. If not given, <b>dh-make-perl</b> will try to connect to bugs.debian.org to fetch the appropriate bug number, using WWW::Mechanize.</dd> 
<dt><b>--core-ok</b></dt> 
<dd>Allows building core Perl modules. By default, <b>dh-make-perl</b> will not allow building a module that is shipped as part of the standard Perl library; by specifying this option, <b>dh-make-perl</b> will build them anyway. <p>Note that, although it is not probable, this might break unrelated items in your system - if a newer version of a core module breaks the API, all kinds of daemons might get upset ;-)</p> </dd> 
<dt><b>--cpan</b> <i>MODULE</i>|<i>DIST</i></dt> 
<dd>Instructs <b>dh-make-perl</b> to fetch and extract the given CPAN module or distribution. Works both with &quot;Foo::Bar&quot; and &quot;Foo-Bar&quot;.</dd> 
<dt><b>--cpan-mirror</b> <i>MIRROR</i></dt> 
<dd>Specifies a CPAN site to use as mirror.</dd> 
<dt><b>--data-dir</b> <i>DIRECTORY</i></dt> 
<dd>Use another data directory, instead of the default, &quot;/usr/share/dh-make-perl&quot; <p>Data directory is were <b>dh-make-perl</b> looks for its default rules.* templates. It is similar to <b>--config-dir</b>, but does not change the location of the APT Contents cache file. If both are given, <b>--config-dir</b> takes precedence.</p> </dd> 
<dt><b>--depends</b> <i>DEPENDS</i></dt> 
<dd>Manually specify a string to be <b>added</b> to the module's dependencies. This should be used when building modules where <b>dh-make-perl</b> cannot guess the Perl dependencies (such as modules built using Module::Install), or when the Perl code depends on non-Perl binaries or libraries. Usually, <b>dh-make-perl</b> will figure out the dependencies by itself. If you need to pass <b>dh-make-perl</b> dependency information, you must do it using the debian package format. i.e.  <pre>    dh-make-perl --depends libtest-more-perl
    </pre> <p>If you need to override the detection and specify the full dependency list by hand, use <b>--force-depends</b>.</p> </dd> 
<dt><b>--desc</b> <i>SHORT DESCRIPTION</i></dt> 
<dd>Uses the argument to --desc as short description for the package.</dd> 
<dt><b>--dh</b> <i>VERSION</i></dt> 
<dd>Set desired debhelper compatibility level. The default is 13. <p>Since version 0.77, <b>dh-make-perl</b> only supports debhelper compatibility levels <b>&gt;=8</b>.</p> <p>See <b>debhelper</b>(1).</p> </dd> 
<dt><b>--dist</b> <i>DISTRIBUTION</i></dt> 
<dd>Limit the distributions whose &quot;Contents&quot; files are parsed. The argument is a distribution name. <p>Default: empty, meaning no filtering.</p> <p>Example: <br/> dh-make-perl --dist etch</p> </dd> 
<dt><b>--email</b> | <b>-e</b> <i>EMAIL</i></dt> 
<dd>Manually specify the Maintainer email address to use in debian/control and in debian/changelog.</dd> 
<dt><b>--exclude</b> | <b>-i</b> [<i>REGEX</i>]</dt> 
<dd>This allows you to specify a PCRE to exclude some files from the search for docs and stuff like that. If no argument is given (but the switch is specified - not specifying the switch will include everything), it defaults to dpkg-source's default values.</dd> 
<dt><b>--force-depends</b> <i>STRING</i></dt> 
<dd>Completely override detected run-time dependencies, replacing them with the given <i>STRING</i>.</dd> 
<dt><b>--guess-nocheck</b> | <b>--no-guess-nocheck</b></dt> 
<dd>This adds &lt;!nocheck&gt; to the build-time dependencies where appropriate. Uses a hardcoded list with exceptions so it is not turned on by default. <p>Default: --no-guess-nocheck</p> </dd> 
<dt><b>--install</b></dt> 
<dd>Installs the freshly built package. Specifying --install implies --build - The package will not be installed unless it was built (obviously ;-) )</dd> 
<dt><b>--install-deps</b></dt> 
<dd>Install all dependencies for the module, as long as those dependencies are available as Debian packages.</dd> 
<dt><b>--install-build-deps</b></dt> 
<dd>Install dependencies required for building the module, as long as those dependencies are available as Debian packages.</dd> 
<dt><b>--install-with</b> <i>apt|apt-get|aptitude|dpkg</i></dt> 
<dd>Change the tool that is used to install the package when <b>--install</b> is given. <p>Default is <b>apt</b>.</p> </dd> 
<dt><b>--intrusive</b></dt> 
<dd>When determining module dependencies, if Module::Depends fails, tries again with Module::Depends::Intrusive. M:D:I loads all .pm files, intercepting loading of other modules, effectively running untrusted code on your behalf. Use with caution.</dd> 
<dt><b>--network</b></dt> 
<dd>Enables querying of Debian WNPP lists for ITP and similar bugs. Enabled by default, use &quot;--no-network&quot; to disable.</dd> 
<dt><b>--notest</b></dt> 
<dd>This option for not running the automatic testing of the module as part of the build script has been removed in 0.54. Please put nocheck in the DEB_BUILD_OPTIONS environment variable if you want to skip the tests when building a package.</dd> 
<dt><b>--config-dir</b> <i>DIRECTORY</i></dt> 
<dd>Where the configuration files are stored. This option has precedence over <b>--home-dir</b>. <p>Default: ~/.dh-make-perl (if present), $XDG_CONFIG_HOME/dh-make-perl, ~/.config/dh-make-perl</p> </dd> 
<dt><b>--cache-dir</b> <i>DIRECTORY</i></dt> 
<dd>Where APT Contents and other caches are stored. This option has precedence over <b>--home-dir</b>. <p>Default: ~/.dh-make-perl (if present), $XDG_CACHE_HOME/dh-make-perl, ~/.cache/dh-make-perl</p> </dd> 
<dt><b>--home-dir</b> <i>DIRECTORY</i></dt> 
<dd>Legacy option to specify both the config and cache directories. See <b>--config-dir</b> and <b>--cache-dir</b>.</dd> 
<dt><b>--packagename</b> | <b>-p</b> <i>PACKAGENAME</i></dt> 
<dd>Manually specify the Package Name, useful when the module has dashes in its name.</dd> 
<dt><b>--pkg-perl</b></dt> 
<dd>Useful when preparing a package for the Debian Perl Group &lt;https://perl-team.pages.debian.net/&gt;. <p>Sets &quot;Maintainer&quot;, &quot;Uploaders&quot;, &quot;Vcs-Git&quot; and &quot;Vcs-Browser&quot; fields in <i>debian/control</i> accordingly. Also, when &quot;--vcs git&quot; is used (the default), sets up a Git remote pointing to the right place on <i>salsa.debian.org</i>.</p> </dd> 
<dt><b>--recursive</b></dt> 
<dd>Valid only in &quot;make&quot; mode with &quot;--cpan&quot; or <i>directory</i> arguments. Causes dh-make-perl to try to create packaging (and possibly build and install the packages if &quot;--build&quot; and &quot;--install&quot; options are also given) for any dependencies which are missing packages. <p>This works like this: when the 'main' package is constructed, any missing packages are put in a list, and then the &quot;debianisation&quot; procedure is run in turn on each of them, recursively.</p> </dd> 
<dt><b>--requiredeps</b></dt> 
<dd>Fail if a dependency Perl package was not found.</dd> 
<dt><b>--revision</b> <i>REVISION</i></dt> 
<dd>Specifies the debian revision of the resulting package. <p>Useful when you want to let dh-make-perl discover the ustream version, but still enforce a specific debian revision, e.g. when backporting.</p> <p>Overridden by --version.</p> </dd> 
<dt><b>--source-format</b> <i>format</i></dt> 
<dd>When creating or refreshing packaging, use the specified source format. Defaults to &quot;3.0 (quilt)&quot;.</dd> 
<dt><b>--vcs</b> <i>VCS</i></dt> 
<dd>In <b>--pkg-perl</b> mode, use the specified version control system in the generated <i>Vcs-*</i> fields. The default is &quot;git&quot;. <p>If <i>VCS</i> is &quot;git&quot;, &quot;dh-make-perl&quot; will setup a Git repository with three branches:</p> </dd>
</dl> <dl> 
<dt>upstream/latest</dt> 
<dd>The initial branch containing upstream sources</dd> 
<dt>debian/latest</dt> 
<dd>The branch where packaging is done, forked off &quot;upstream/latest&quot; and with the contents of the &quot;debian/&quot; directory added.</dd> 
<dt>pristine-tar</dt> 
<dd>A branch to keep <b>pristine-tar</b>(1) data.</dd>
</dl> <p>If <b>--pkg-perl</b> is also given, an &quot;origin&quot; remote is added pointing to the repository on <i>salsa.debian.org</i>.</p> <dl> 
<dt><b>--verbose</b> | <b>--no-verbose</b></dt> 
<dd>Print additional information while processing. <p>--verbose is on by default in &quot;make&quot; mode, off otherwise.</p> </dd> 
<dt><b>--version</b> <i>VERSION</i></dt> 
<dd>Specifies the upstream version of the resulting package. Usually calculated correctly but <b>--version</b> can override wrong guesses. <p><i>Note</i> that this is just the upstream version and is also used for the tag in the &quot;upstream&quot; branch. If you need to also specify the Debian revision, use <b>--revision</b>.</p> </dd>
</dl> <h3>DEPENDENCY RESOLUTION</h3>
<p>For mapping upstream build, test, and runtime requirements to build and runtime dependencies on Debian packages, <b>dh-make-perl</b> can use APT's <i>Contents</i> files, if <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1) is installed, and additionally <i>/var/lib/dpkg/available</i>, using &quot;libdpkg-perl&quot;.</p> <h2>FILES</h2>
<p>The following directories will be searched to find additional files required by <b>dh-make-perl</b>:</p>

<pre>        /usr/share/dh-make-perl/
        $HOME/.dh-make-perl/
</pre>
<dl> 
<dt>•</dt> 
<dd>dh-make-perl.conf <p>User configuration. The file is in YAML format. The keys are option names, as documented in &quot;OPTIONS&quot; (without leading <i>--</i>).</p> <p>See the output of &quot;dh-make-perl --dump-config&quot;, which can also be used for population of <i>dh-make-perl.conf</i>.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>HOME - get user's home directory</p>
<p>DEBFULLNAME - get the real name of the maintainer</p>
<p>LOGNAME or USER - get the username</p>
<p>DEBEMAIL or EMAIL - get the email address of the user</p> <h2>BUGS</h2>
<p>Several, let me know when you find them.</p> <h2>AUTHOR</h2>
<p>Paolo Molaro &lt;lupus@debian.org&gt; (MIA)</p>
<p>Maintained for a time by Ivan Kohler &lt;ivan-debian@420.am&gt;.</p>
<p>Maintained for a time by Marc Brockschmidt &lt;marc@dch-faq.de&gt;.</p>
<p>Maintained for a time by Gunnar Wolf &lt;gwolf@gwolf.org&gt;.</p>
<p>Now team-maintained by the Debian Perl Group, https://salsa.debian.org/perl-team/modules/packages/dh-make-perl</p>
<p>Patches from:</p>
<dl> 
<dt>Adam Sjoegren &lt;asjo@koldfront.dk&gt;</dt> 
 
<dt>Adrian Phillips &lt;adrianp@powertech.no&gt;</dt> 
 
<dt>Amos Shapira &lt;amos.shapira@gmail.com&gt;</dt> 
 
<dt>Ansgar Burchardt &lt;ansgar@debian.org&gt;</dt> 
 
<dt>Axel Beckert &lt;abe@debian.org&gt;</dt> 
 
<dt>Carnë Draug &lt;carandraug+dev@gmail.com&gt;</dt> 
 
<dt>Christian Kurz &lt;shorty@debian.org&gt;</dt> 
 
<dt>Christopher Hoskin &lt;mans0954@debian.org&gt;</dt> 
 
<dt>Damyan Ivanov &lt;divanov@creditreform.bg&gt;</dt> 
 
<dt>David Paleino &lt;d.paleino@gmail.com&gt;</dt> 
 
<dt>David Pashley &lt;david@davidpashley.com&gt;</dt> 
 
<dt>Dima Kogan &lt;dima@secretsauce.net&gt;</dt> 
 
<dt>Edward Betts &lt;edward@debian.org&gt;</dt> 
 
<dt>Fermin Galan &lt;galan@dit.upm.es&gt;</dt> 
 
<dt>Geoff Richards &lt;qef@ungwe.org&gt;</dt> 
 
<dt>Gergely Nagy &lt;algernon@bonehunter.rulez.org&gt;</dt> 
 
<dt>gregor herrmann &lt;gregoa@debian.org&gt;</dt> 
 
<dt>Hilko Bengen &lt;bengen@debian.org&gt;</dt> 
 
<dt>Kees Cook &lt;keex@outflux.net&gt;</dt> 
 
<dt>Jesper Krogh &lt;jesper@krogh.cc&gt;</dt> 
 
<dt>Johnny Morano &lt;jmorano@moretrix.com&gt;</dt> 
 
<dt>Juerd &lt;juerd@ouranos.juerd.net&gt;</dt> 
 
<dt>Marc Chantreux &lt;mc@unistra.fr&gt;</dt> 
 
<dt>Matt Hope &lt;dopey@debian.org&gt;</dt> 
 
<dt>Matthew Gabeler-Lee &lt;cheetah@fastcat.org&gt;</dt> 
 
<dt>Maximilian Gass &lt;mxey@cloudconnected.org&gt;</dt> 
 
<dt>Noel Maddy &lt;noel@zhtwn.com&gt;</dt> 
 
<dt>Oleg Gashev &lt;oleg@gashev.net&gt;</dt> 
 
<dt>Oliver Gorwits &lt;oliver.gorwits@oucs.ox.ac.uk&gt;</dt> 
 
<dt>Paul Fenwick &lt;pjf@perltraining.com.au&gt;</dt> 
 
<dt>Peter Flanigan &lt;Support@RoxSoft.co.uk&gt;</dt> 
 
<dt>Peter Moerch &lt;mn3k66i02@sneakemail.com&gt;</dt> 
 
<dt>Peter Pentchev &lt;roam@ringlet.net&gt;</dt> 
 
<dt>Ryan Niebur &lt;ryanryan52@gmail.com&gt;</dt> 
 
<dt>Salvatore Bonaccorso &lt;carnil@debian.org&gt;</dt> 
 
<dt>Stephen Oberholtzer &lt;oliverklozoff@gmail.com&gt;</dt> 
 
<dt>Tim Retout &lt;diocles@debian.org&gt;</dt> 
 
<dt>Ton Nijkes &lt;tonn@wau.mis.ah.nl&gt;</dt> 

</dl>
<p>... And others who, sadly, we have forgot to add :-/</p>
