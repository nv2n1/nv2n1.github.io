---

title: "cpanm(1)"
name: "cpanm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpanm/"
description: "cpanm – get, unpack build and install modules from CPAN"
---

<p>cpanm – get, unpack build and install modules from CPAN</p> <h2>SYNOPSIS</h2>
<pre><code>  cpanm Test::More                                 # install Test::More
  cpanm MIYAGAWA/Plack-0.99_05.tar.gz              # full distribution path
  cpanm http://example.org/LDS/CGI.pm-3.20.tar.gz  # install from URL
  cpanm ~/dists/MyCompany-Enterprise-1.00.tar.gz   # install from a local file
  cpanm --interactive Task::Kensho                 # Configure interactively
  cpanm .                                          # install from local directory
  cpanm --installdeps .                            # install all the deps for the current directory
  cpanm -L extlib Plack                            # install Plack and all non-core deps into extlib
  cpanm --mirror http://cpan.cpantesters.org/ DBI  # use the fast-syncing mirror
  cpanm --from https://cpan.metacpan.org/ Plack    # use only the HTTPS mirror</code></pre><h2>COMMANDS</h2>
<dl> 
<dt>(arguments)</dt> 
<dd>Command line arguments can be either a module name, distribution file, local file path, HTTP URL or git repository URL. Following commands will all work as you expect.  <pre>    cpanm Plack
    cpanm Plack/Request.pm
    cpanm MIYAGAWA/Plack-1.0000.tar.gz
    cpanm /path/to/Plack-1.0000.tar.gz
    cpanm http://cpan.metacpan.org/authors/id/M/MI/MIYAGAWA/Plack-0.9990.tar.gz
    cpanm git://github.com/plack/Plack.git
    </pre> <p>Additionally, you can use the notation using &quot;~&quot; and &quot;@&quot; to specify version for a given module. &quot;~&quot; specifies the version requirement in the CPAN::Meta::Spec format, while &quot;@&quot; pins the exact version, and is a shortcut for &quot;~&quot;== VERSION&quot;&quot;.</p>  <pre>    cpanm Plack~1.0000                 # 1.0000 or later
    cpanm Plack~&quot;&gt;= 1.0000, &lt; 2.0000&quot;  # latest of 1.xxxx
    cpanm Plack@0.9990                 # specific version. same as Plack~&quot;== 0.9990&quot;
    </pre> <p>The version query including specific version or range will be sent to MetaCPAN to search for previous releases. The query will search for BackPAN archives by default, unless you specify &quot;--dev&quot; option, in which case, archived versions will be filtered out.</p> <p>For a git repository, you can specify a branch, tag, or commit SHA to build. The default is &quot;master&quot;</p>  <pre>    cpanm git://github.com/plack/Plack.git@1.0000        # tag
    cpanm git://github.com/plack/Plack.git@devel         # branch
    </pre> </dd> 
<dt>-i, --install</dt> 
<dd>Installs the modules. This is a default behavior and this is just a compatibility option to make it work like cpan or cpanp.</dd> 
<dt>--self-upgrade</dt> 
<dd>Upgrades itself. It's just an alias for:  <pre>  cpanm App::cpanminus
    </pre> </dd> 
<dt>--info</dt> 
<dd>Displays the distribution information in &quot;AUTHOR/Dist-Name-ver.tar.gz&quot; format in the standard out.</dd> 
<dt>--installdeps</dt> 
<dd>Installs the dependencies of the target distribution but won't build itself. Handy if you want to try the application from a version controlled repository such as git.  <pre>  cpanm --installdeps .
    </pre> </dd> 
<dt>--look</dt> 
<dd>Download and unpack the distribution and then open the directory with your shell. Handy to poke around the source code or do manual testing.</dd> 
<dt>-h, --help</dt> 
<dd>Displays the help message.</dd> 
<dt>-V, --version</dt> 
<dd>Displays the version number.</dd>
</dl> <h2>OPTIONS</h2>
<p>You can specify the default options in &quot;PERL_CPANM_OPT&quot; environment variable.</p>
<dl> 
<dt>-f, --force</dt> 
<dd>Force install modules even when testing failed.</dd> 
<dt>-n, --notest</dt> 
<dd>Skip the testing of modules. Use this only when you just want to save time for installing hundreds of distributions to the same perl and architecture you've already tested to make sure it builds fine. <p>Defaults to false, and you can say &quot;--no-notest&quot; to override when it is set in the default options in &quot;PERL_CPANM_OPT&quot;.</p> </dd> 
<dt>--test-only</dt> 
<dd>Run the tests only, and do not install the specified module or distributions. Handy if you want to verify the new (or even old) releases pass its unit tests without installing the module. <p>Note that if you specify this option with a module or distribution that has dependencies, these dependencies will be installed if you don't currently have them.</p> </dd> 
<dt>-S, --sudo</dt> 
<dd>Switch to the root user with &quot;sudo&quot; when installing modules. Use this if you want to install modules to the system perl include path. <p>Defaults to false, and you can say &quot;--no-sudo&quot; to override when it is set in the default options in &quot;PERL_CPANM_OPT&quot;.</p> </dd> 
<dt>-v, --verbose</dt> 
<dd>Makes the output verbose. It also enables the interactive configuration. (See --interactive)</dd> 
<dt>-q, --quiet</dt> 
<dd>Makes the output even more quiet than the default. It only shows the successful/failed dependencies to the output.</dd> 
<dt>-l, --local-lib</dt> 
<dd>Sets the local::lib compatible path to install modules to. You don't need to set this if you already configure the shell environment variables using local::lib, but this can be used to override that as well.</dd> 
<dt>-L, --local-lib-contained</dt> 
<dd>Same with &quot;--local-lib&quot; but with --self-contained set. All non-core dependencies will be installed even if they're already installed. <p>For instance,</p>  <pre>  cpanm -L extlib Plack
    </pre> <p>would install Plack and all of its non-core dependencies into the directory &quot;extlib&quot;, which can be loaded from your application with:</p>  <pre>  use local::lib '/path/to/extlib';
    </pre> <p>Note that this option does <b>NOT</b> reliably work with perl installations supplied by operating system vendors that strips standard modules from perl, such as RHEL, Fedora and CentOS, <b>UNLESS</b> you also install packages supplying all the modules that have been stripped. For these systems you will probably want to install the &quot;perl-core&quot; meta-package which does just that.</p> </dd> 
<dt>--self-contained</dt> 
<dd>When examining the dependencies, assume no non-core modules are installed on the system. Handy if you want to bundle application dependencies in one directory so you can distribute to other machines.</dd> 
<dt>--exclude-vendor</dt> 
<dd>Don't include modules installed under the 'vendor' paths when searching for core modules when the &quot;--self-contained&quot; flag is in effect. This restores the behaviour from before version 1.7023</dd> 
<dt>--mirror</dt> 
<dd>Specifies the base URL for the CPAN mirror to use, such as &quot;http://cpan.cpantesters.org/&quot; (you can omit the trailing slash). You can specify multiple mirror URLs by repeating the command line option. <p>You can use a local directory that has a CPAN mirror structure (created by tools such as OrePAN or Pinto) by using a special URL scheme &quot;file://&quot;. If the given URL begins with `/` (without any scheme), it is considered as a file scheme as well.</p>  <pre>  cpanm --mirror file:///path/to/mirror
  cpanm --mirror ~/minicpan      # Because shell expands ~ to /home/user
    </pre> <p>Defaults to &quot;http://www.cpan.org/&quot;.</p> </dd> 
<dt>--mirror-only</dt> 
<dd>Download the mirror's 02packages.details.txt.gz index file instead of querying the CPAN Meta DB. This will also effectively opt out sending your local perl versions to backend database servers such as CPAN Meta DB and MetaCPAN. <p>Select this option if you are using a local mirror of CPAN, such as minicpan when you're offline, or your own CPAN index (a.k.a darkpan).</p> </dd> 
<dt>--from, -M</dt> 
<dd> <pre>  cpanm -M https://cpan.metacpan.org/
  cpanm --from https://cpan.metacpan.org/
    </pre> <p>Use the given mirror URL and its index as the <i>only</i> source to search and download modules from.</p> <p>It works similar to &quot;--mirror&quot; and &quot;--mirror-only&quot; combined, with a small difference: unlike &quot;--mirror&quot; which <i>appends</i> the URL to the list of mirrors, &quot;--from&quot; (or &quot;-M&quot; for short) uses the specified URL as its <i>only</i> source to download index and modules from. This makes the option always override the default mirror, which might have been set via global options such as the one set by &quot;PERL_CPANM_OPT&quot; environment variable.</p> <p><b>Tip:</b> It might be useful if you name these options with your shell aliases, like:</p>  <pre>  alias minicpanm='cpanm --from ~/minicpan'
  alias darkpan='cpanm --from http://mycompany.example.com/DPAN'
    </pre> </dd> 
<dt>--mirror-index</dt> 
<dd><b>EXPERIMENTAL</b>: Specifies the file path to &quot;02packages.details.txt&quot; for module search index.</dd> 
<dt>--cpanmetadb</dt> 
<dd><b>EXPERIMENTAL</b>: Specifies an alternate URI for CPAN MetaDB index lookups.</dd> 
<dt>--metacpan</dt> 
<dd>Prefers MetaCPAN API over CPAN MetaDB.</dd> 
<dt>--cpanfile</dt> 
<dd><b>EXPERIMENTAL</b>: Specified an alternate path for cpanfile to search for, when &quot;--installdeps&quot; command is in use. Defaults to &quot;cpanfile&quot;.</dd> 
<dt>--prompt</dt> 
<dd>Prompts when a test fails so that you can skip, force install, retry or look in the shell to see what's going wrong. It also prompts when one of the dependency failed if you want to proceed the installation. <p>Defaults to false, and you can say &quot;--no-prompt&quot; to override if it's set in the default options in &quot;PERL_CPANM_OPT&quot;.</p> </dd> 
<dt>--dev</dt> 
<dd><b>EXPERIMENTAL</b>: search for a newer developer release as well. Defaults to false.</dd> 
<dt>--reinstall</dt> 
<dd>cpanm, when given a module name in the command line (i.e. &quot;cpanm Plack&quot;), checks the locally installed version first and skips if it is already installed. This option makes it skip the check, so:  <pre>  cpanm --reinstall Plack
    </pre> <p>would reinstall Plack even if your locally installed version is latest, or even newer (which would happen if you install a developer release from version control repositories).</p> <p>Defaults to false.</p> </dd> 
<dt>--interactive</dt> 
<dd>Makes the configuration (such as &quot;Makefile.PL&quot; and &quot;Build.PL&quot;) interactive, so you can answer questions in the distribution that requires custom configuration or Task:: distributions. <p>Defaults to false, and you can say &quot;--no-interactive&quot; to override when it's set in the default options in &quot;PERL_CPANM_OPT&quot;.</p> </dd> 
<dt>--pp, --pureperl</dt> 
<dd>Prefer Pure perl build of modules by setting &quot;PUREPERL_ONLY=1&quot; for MakeMaker and &quot;--pureperl-only&quot; for Build.PL based distributions. Note that not all of the CPAN modules support this convention yet.</dd> 
<dt>--with-recommends, --with-suggests</dt> 
<dd><b>EXPERIMENTAL</b>: Installs dependencies declared as &quot;recommends&quot; and &quot;suggests&quot; respectively, per META spec. When these dependencies fail to install, cpanm continues the installation, since they're just recommendation/suggestion. <p>Enabling this could potentially make a circular dependency for a few modules on CPAN, when &quot;recommends&quot; adds a module that &quot;recommends&quot; back the module in return.</p> <p>There's also &quot;--without-recommend&quot; and &quot;--without-suggests&quot; to override the default decision made earlier in &quot;PERL_CPANM_OPT&quot;.</p> <p>Defaults to false for both.</p> </dd> 
<dt>--with-develop</dt> 
<dd><b>EXPERIMENTAL</b>: Installs develop phase dependencies in META files or &quot;cpanfile&quot; when used with &quot;--installdeps&quot;. Defaults to false.</dd> 
<dt>--with-configure</dt> 
<dd><b>EXPERIMENTAL</b>: Installs configure phase dependencies in &quot;cpanfile&quot; when used with &quot;--installdeps&quot;. Defaults to false.</dd> 
<dt>--with-feature, --without-feature, --with-all-features</dt> 
<dd><b>EXPERIMENTAL</b>: Specifies the feature to enable, if a module supports optional features per META spec 2.0.  <pre>    cpanm --with-feature=opt_csv Spreadsheet::Read
    </pre> <p>the features can also be interactively chosen when &quot;--interactive&quot; option is enabled.</p> <p>&quot;--with-all-features&quot; enables all the optional features, and &quot;--without-feature&quot; can select a feature to disable.</p> </dd> 
<dt>--configure-timeout, --build-timeout, --test-timeout</dt> 
<dd>Specify the timeout length (in seconds) to wait for the configure, build and test process. Current default values are: 60 for configure, 3600 for build and 1800 for test.</dd> 
<dt>--configure-args, --build-args, --test-args, --install-args</dt> 
<dd><b>EXPERIMENTAL</b>: Pass arguments for configure/build/test/install commands respectively, for a given module to install.  <pre>    cpanm DBD::mysql --configure-args=&quot;--cflags=... --libs=...&quot;
    </pre> <p>The argument is only enabled for the module passed as a command line argument, not dependencies.</p> </dd> 
<dt>--scandeps</dt> 
<dd><b>DEPRECATED</b>: Scans the depencencies of given modules and output the tree in a text format. (See &quot;--format&quot; below for more options) <p>Because this command doesn't actually install any distributions, it will be useful that by typing:</p>  <pre>  cpanm --scandeps Catalyst::Runtime
    </pre> <p>you can make sure what modules will be installed.</p> <p>This command takes into account which modules you already have installed in your system. If you want to see what modules will be installed against a vanilla perl installation, you might want to combine it with &quot;-L&quot; option.</p> </dd> 
<dt>--format</dt> 
<dd><b>DEPRECATED</b>: Determines what format to display the scanned dependency tree. Available options are &quot;tree&quot;, &quot;json&quot;, &quot;yaml&quot; and &quot;dists&quot;.</dd>
</dl> <dl> 
<dt>tree</dt> 
<dd>Displays the tree in a plain text format. This is the default value.</dd> 
<dt>json, yaml</dt> 
<dd>Outputs the tree in a JSON or YAML format. JSON and YAML modules need to be installed respectively. The output tree is represented as a recursive tuple of:  <pre>  [ distribution, dependencies ]
    </pre> <p>and the container is an array containing the root elements. Note that there may be multiple root nodes, since you can give multiple modules to the &quot;--scandeps&quot; command.</p> </dd> 
<dt>dists</dt> 
<dd>&quot;dists&quot; is a special output format, where it prints the distribution filename in the <i>depth first order</i> after the dependency resolution, like:  <pre>  GAAS/MIME-Base64-3.13.tar.gz
  GAAS/URI-1.58.tar.gz
  PETDANCE/HTML-Tagset-3.20.tar.gz
  GAAS/HTML-Parser-3.68.tar.gz
  GAAS/libwww-perl-5.837.tar.gz
    </pre> <p>which means you can install these distributions in this order without extra dependencies. When combined with &quot;-L&quot; option, it will be useful to replay installations on other machines.</p> </dd>
</dl> 
<dl> 
<dt>--save-dists</dt> 
<dd>Specifies the optional directory path to copy downloaded tarballs in the CPAN mirror compatible directory structure i.e. <i>authors/id/A/AU/AUTHORS/Foo-Bar-version.tar.gz</i> <p>If the distro tarball did not come from CPAN, for example from a local file or from GitHub, then it will be saved under <i>vendor/Foo-Bar-version.tar.gz</i>.</p> </dd> 
<dt>--uninst-shadows</dt> 
<dd>Uninstalls the shadow files of the distribution that you're installing. This eliminates the confusion if you're trying to install core (dual-life) modules from CPAN against perl 5.10 or older, or modules that used to be XS-based but switched to pure perl at some version. <p>If you run cpanm as root and use &quot;INSTALL_BASE&quot; or equivalent to specify custom installation path, you SHOULD disable this option so you won't accidentally uninstall dual-life modules from the core include path.</p> <p>Defaults to true if your perl version is smaller than 5.12, and you can disable that with &quot;--no-uninst-shadows&quot;.</p> <p><b>NOTE</b>: Since version 1.3000 this flag is turned off by default for perl newer than 5.12, since with 5.12 @INC contains site_perl directory <i>before</i> the perl core library path, and uninstalling shadows is not necessary anymore and does more harm by deleting files from the core library path.</p> </dd> 
<dt>--uninstall, -U</dt> 
<dd>Uninstalls a module from the library path. It finds a packlist for given modules, and removes all the files included in the same distribution. <p>If you enable local::lib, it only removes files from the local::lib directory.</p> <p>If you try to uninstall a module in &quot;perl&quot; directory (i.e. core module), an error will be thrown.</p> <p>A dialog will be prompted to confirm the files to be deleted. If you pass &quot;-f&quot; option as well, the dialog will be skipped and uninstallation will be forced.</p> </dd> 
<dt>--cascade-search</dt> 
<dd><b>EXPERIMENTAL</b>: Specifies whether to cascade search when you specify multiple mirrors and a mirror doesn't have a module or has a lower version of the module than requested. Defaults to false.</dd> 
<dt>--skip-installed</dt> 
<dd>Specifies whether a module given in the command line is skipped if its latest version is already installed. Defaults to true. <p><b>NOTE</b>: The &quot;PERL5LIB&quot; environment variable have to be correctly set for this to work with modules installed using local::lib, unless you always use the &quot;-l&quot; option.</p> </dd> 
<dt>--skip-satisfied</dt> 
<dd><b>EXPERIMENTAL</b>: Specifies whether a module (and version) given in the command line is skipped if it's already installed. <p>If you run:</p>  <pre>  cpanm --skip-satisfied CGI DBI~1.2
    </pre> <p>cpanm won't install them if you already have CGI (for whatever versions) or have DBI with version higher than 1.2. It is similar to &quot;--skip-installed&quot; but while &quot;--skip-installed&quot; checks if the <i>latest</i> version of CPAN is installed, &quot;--skip-satisfied&quot; checks if a requested version (or not, which means any version) is installed.</p> <p>Defaults to false.</p> </dd> 
<dt>--verify</dt> 
<dd>Verify the integrity of distribution files retrieved from CPAN using CHECKSUMS file, and SIGNATURES file (if found in the distribution). Defaults to false. <p>Using this option does not verify the integrity of the CHECKSUMS file, and it's unsafe to rely on this option if you're using a CPAN mirror that you do not trust.</p> </dd> 
<dt>--report-perl-version</dt> 
<dd>Whether it reports the locally installed perl version to the various web server as part of User-Agent. Defaults to true unless CI related environment variables such as &quot;TRAVIS&quot;, &quot;CI&quot; or &quot;AUTOMATED_TESTING&quot; is enabled. You can disable it by using &quot;--no-report-perl-version&quot;.</dd> 
<dt>--auto-cleanup</dt> 
<dd>Specifies the number of days in which cpanm's work directories expire. Defaults to 7, which means old work directories will be cleaned up in one week. <p>You can set the value to 0 to make cpan never cleanup those directories.</p> </dd> 
<dt>--man-pages</dt> 
<dd>Generates man pages for executables (man1) and libraries (man3). <p>Defaults to true (man pages generated) unless &quot;-L|--local-lib-contained&quot; option is supplied in which case it's set to false. You can disable it with &quot;--no-man-pages&quot;.</p> </dd> 
<dt>--lwp</dt> 
<dd>Uses LWP module to download stuff over HTTP. Defaults to true, and you can say &quot;--no-lwp&quot; to disable using LWP, when you want to upgrade LWP from CPAN on some broken perl systems.</dd> 
<dt>--wget</dt> 
<dd>Uses GNU Wget (if available) to download stuff. Defaults to true, and you can say &quot;--no-wget&quot; to disable using Wget (versions of Wget older than 1.9 don't support the &quot;--retry-connrefused&quot; option used by cpanm).</dd> 
<dt>--curl</dt> 
<dd>Uses cURL (if available) to download stuff. Defaults to true, and you can say &quot;--no-curl&quot; to disable using cURL. <p>Normally with &quot;--lwp&quot;, &quot;--wget&quot; and &quot;--curl&quot; options set to true (which is the default) cpanm tries LWP, Wget, cURL and HTTP::Tiny (in that order) and uses the first one available.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>PERL_CPANM_HOME</dt> 
<dd>The directory cpanm should use to store downloads and build and test modules. Defaults to the &quot;.cpanm&quot; directory in your user's home directory.</dd> 
<dt>PERL_CPANM_OPT</dt> 
<dd>If set, adds a set of default options to every cpanm command. These options come first, and so are overridden by command-line options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>App::cpanminus</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010- Tatsuhiko Miyagawa.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
