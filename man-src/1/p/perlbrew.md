---
title: "perlbrew(1)"
name: "perlbrew"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlbrew/"
description: "perlbrew – Perl environment manager."
---

<p>perlbrew – Perl environment manager.</p> <h2>SYNOPSIS</h2>
<p>perlbrew command syntax:</p><pre><code>    perlbrew &lt;command&gt; [options] [arguments]</code></pre><p>Commands:</p><pre><code>    init           Initialize perlbrew environment.
    info           Show useful information about the perlbrew installation
    install        Install perl
    uninstall      Uninstall the given installation
    available      List perls available to install
    lib            Manage local::lib directories.
    alias          Give perl installations a new name
    upgrade-perl   Upgrade the current perl
    list           List perl installations
    use            Use the specified perl in current shell
    off            Turn off perlbrew in current shell
    switch         Permanently use the specified perl as default
    switch-off     Permanently turn off perlbrew (revert to system perl)
    exec           Execute programs with specified perl environments.
    list-modules   List installed CPAN modules for the current Perl version in use
    clone-modules  Re-installs all CPAN modules from one installation to another
    self-install       Install perlbrew itself under PERLBREW_ROOT/bin
    self-upgrade       Upgrade perlbrew itself.
    install-patchperl  Install patchperl
    install-cpanm      Install cpanm, a friendly companion.
    install-cpm        Install cpm, a faster but still friendly companion.
    install-multiple   Install multiple versions and flavors of perl
    download       Download the specified perl distribution tarball.
    clean          Purge tarballs and build directories
    version        Display version
    help           Read more detailed instructions</code></pre><p>Generic command options:</p><pre><code>    -q --quiet     Be quiet on informative output message.
    -v --verbose   Tell me more about it.</code></pre><p>See `perlbrew help` for the full documentation of perlbrew, or</p><p>See `perlbrew help &lt;command&gt;` for detail description of the command.</p><h2>CONFIGURATION</h2>
<dl> 
<dt>PERLBREW_ROOT</dt> 
<dd>By default, perlbrew builds and installs perls into &quot;$ENV{HOME}/perl5/perlbrew&quot; directory. To use a different directory, set this environment variable in your &quot;bashrc&quot; to the directory in your shell RC before sourcing perlbrew's RC. <p>It is possible to share one perlbrew root with multiple user account on the same machine. Therefore people do not have to install the same version of perl over an over. Let's say &quot;/opt/perl5&quot; is the directory we want to share. All users should be able append this snippet to their bashrc to make it effective:</p>  <pre>    export PERLBREW_ROOT=/opt/perl5
    source ${PERLBREW_ROOT}/etc/bashrc
    </pre> <p>After doing so, everyone's PATH should include &quot;/opt/perl5/bin&quot; and &quot;/opt/perl5/perls/${PERLBREW_PERL}/bin&quot;. Each user can invoke &quot;perlbrew switch&quot; and &quot;perlbrew use&quot; to independently switch to different perl environment of their choice. However, only the user with write permission to $PERLBREW_ROOT may install CPAN modules. This is both good and bad depending on the working convention of your team.</p> <p>If you wish to install CPAN modules only for yourself, you should use the &quot;lib&quot; command to construct a personal local::lib environment. local::lib environments are personal, and are not shared between different users. For more detail, read &quot;perlbrew help lib&quot; and the documentation of local::lib.</p> <p>If you want even a cooler module isolation and wish to install CPAN modules used for just one project, you should use carton for this purpose.</p> <p>It is also possible to set this variable before installing perlbrew to make perlbrew install itself under the given PERLBREW_ROOT:</p>  <pre>    export PERLBREW_ROOT=/opt/perl5
    curl -L https://install.perlbrew.pl | bash
    </pre> <p>After doing this, the perlbrew executable is installed as &quot;/opt/perl5/bin/perlbrew&quot;</p> </dd> 
<dt>PERLBREW_HOME</dt> 
<dd>By default, perlbrew stores per-user setting to &quot;$ENV{HOME}/.perlbrew&quot; directory. To use a different directory, set this environment variable in your shell RC before sourcing perlbrew's RC. <p>In some cases, say, your home directory is on NFS and shared across multiple machines, you may wish to have several different perlbrew setting per-machine. To do so, you can use the &quot;PERLBREW_HOME&quot; environment variable to tell perlbrew where to look for the initialization file. Here's a brief bash snippet for the given scenario.</p>  <pre>    if [ &quot;$(hostname)&quot; == &quot;machine-a&quot; ]; then
        export PERLBREW_HOME=~/.perlbrew-a
    elif [ &quot;$(hostname)&quot; == &quot;machine-b&quot; ]; then
        export PERLBREW_HOME=~/.perlbrew-b
    fi
    source ~/perl5/perlbrew/etc/bashrc
    </pre> </dd> 
<dt>PERLBREW_CONFIGURE_FLAGS</dt> 
<dd>This environment variable specify the list of command like flags to pass through to 'sh Configure'. By default it is '-de'.</dd> 
<dt>PERLBREW_CPAN_MIRROR</dt> 
<dd>The CPAN mirror url of your choice. By default, &quot;https://cpan.metacpan.org&quot; is used.</dd>
</dl> <h2>COMMAND: INIT</h2>
<p>Usage: perlbrew init</p>
<p>The &quot;init&quot; command should be manually invoked whenever you (the perlbrew user) upgrade or reinstall perlbrew.</p>
<p>If the upgrade is done with &quot;self-upgrade&quot; command, or by running the one-line installer manually, this command is invoked automatically.</p> <h2>COMMAND: INFO</h2>
<dl> 
<dt><b>info</b> [module]</dt> 
<dd>Usage: perlbrew info [ &lt;module&gt; ] <p>Display useful information about the perlbrew installation.</p> <p>If a module is given the version and location of the module is displayed.</p> </dd>
</dl> <h2>COMMAND: INSTALL</h2>
<p>Usage:</p>

<pre>    perlbrew install [options] &lt;perl-release&gt;
    perlbrew install [options] /path/to/perl-5.14.0.tar.gz
    perlbrew install [options] /path/to/perl/git/checkout/dir
    perlbrew install [options] https://example.com/mirror/perl-5.12.3.tar.gz
</pre>
<p>Build and install the wanted perl. The last argument can be a short string designating a specific version which can be known from the output of &quot;perlbrew available&quot;, a path to a pre-downloaded tarball, a path to a git-checkout of perl5 repo, or a URL to a tarball.</p>
<p>The format of &lt;perl-release&gt; looks like:</p>
<dl> 
<dt>perl-&lt;version&gt;</dt> 
 
<dt>perl-stable</dt> 
 
<dt>perl-blead</dt> 
 
<dt>&lt;version&gt;</dt> 
 
<dt>stable</dt> 
 
<dt>blead</dt> 

</dl>
<p>Version numbers usually look like &quot;5.x.xx&quot;, or &quot;perl-5.xx.x-RCx&quot; for release candidates.</p>
<p>Version &quot;stable&quot; is a special token that means whatever the latest stable version is at the moment.</p>
<p>Version &quot;blead&quot; is also a special token that means whatever the latest version in the repository, which is downloaded from this specific URL regardless of mirror settings:</p>

<pre>    https://github.com/Perl/perl5/archive/blead.tar.gz
</pre>
<p>The specified perl is downloaded from the official CPAN website or from the mirror site configured before.</p>
<p>Version number alone without the &quot;perl-&quot; prefix means the official release provided by perl5 porters.</p>
<p>Options for &quot;install&quot; command:</p>

<pre>    -f --force     Force installation
    -j $n          Parallel building and testing. ex. C&lt;perlbrew install -j 5 perl-5.14.2&gt;
    -n --notest    Skip testing
       --switch    Automatically switch to this Perl once successfully
                   installed, as if with `perlbrew switch &lt;version&gt;`
       --as        Install the given version of perl by a name.
                   ex. C&lt;perlbrew install perl-5.6.2 --as legacy-perl&gt;
       --noman     Skip installation of manpages
       --thread    Build perl with usethreads enabled
       --multi     Build perl with usemultiplicity enabled
       --64int     Build perl with use64bitint enabled
       --64all     Build perl with use64bitall enabled
       --ld        Build perl with uselongdouble enabled
       --debug     Build perl with DEBUGGING enabled
       --clang     Build perl using the clang compiler
       --no-patchperl
                   Skip calling patchperl
    -D,-U,-A       Switches passed to perl Configure script.
                   ex. C&lt;perlbrew install perl-5.10.1 -D usemymalloc -U versiononly&gt;
    --destdir $path
                   Install perl as per 'make install DESTDIR=$path'
    --sitecustomize $filename
                   Specify a file to be installed as sitecustomize.pl
    --mirror $URL
        Specify a CPAN-mirror URL. The default value of this is &quot;https://www.cpan.org&quot;
</pre>
<p>By default, all installations are configured after their name like this:</p>

<pre>    sh Configure -de -Dprefix=$PERLBREW_ROOT/perls/&lt;name&gt;
</pre> <h2>COMMAND: INSTALL-MULTIPLE</h2>
<p>Usage: perlbrew install-multiple [options] &lt;perl-version-1&gt; &lt;perl-version-2&gt; ...</p>
<p>Build and install the given versions of perl.</p>
<p>&quot;install-multiple&quot; accepts the same set of options as the command &quot;install&quot; plus the following ones:</p>

<pre>    --both $flavor       Where $flavor is one of C&lt;thread&gt;, C&lt;multi&gt;, C&lt;ld&gt;,
                         C&lt;64int&gt;, C&lt;64all&gt;, C&lt;debug&gt; and C&lt;clang&gt;.
                         For every given perl version, install two
                         flavors, one with the flag C&lt;--$flavor&gt; set
                         and the other with out. C&lt;--both&gt; can be
                         passed multiple times with different values
                         and in that case, all the possible
                         combinations are generated.
    --common-variations  equivalent to C&lt;--both thread --both ld --both 64int&gt;
    --all-variations     generates all the possible flavor combinations
    --append $string     Appends the given string to the generated names
</pre>
<p>For instance:</p>

<pre>    perlbrew install-multiple 5.18.0 blead --both thread --both debug
</pre>
<p>Installs the following perls:</p>

<pre>    perl-blead
    perl-blead-debug
    perl-blead-thread-multi
    perl-blead-thread-multi-debug
    perl-5.18.0
    perl-5.18.0-debug
    perl-5.18.0-thread-multi
    perl-5.18.0-thread-multi-debug
</pre>
<p>(note that the &quot;multi&quot; flavor is selected automatically because &quot;thread&quot; requires it)</p>
<p>Another example using custom compilation flags:</p>

<pre>    perlbrew install-multiple 5.18.0 --both thread -Doptimize='-O3' --append='-O3'
</pre> <h2>COMMAND: UNINSTALL</h2>
<p>Usage:</p>

<pre>    perlbrew uninstall &lt;name&gt;
</pre>
<p>Alternatively:</p>

<pre>    perlbrew delete &lt;name&gt;
    perlbrew rm &lt;name&gt;
</pre>
<p>Uninstalls the given perl installation. The name is the installation name as in the output of `perlbrew list`. This effectively deletes the specified perl installation, and all libs associated with it.</p> <h2>COMMAND: USE</h2>
<p>Usage: perlbrew <b>use</b> [perl-&lt;version&gt; | &lt;version&gt; | &lt;name&gt;]</p>
<p>Use the given version perl in current shell. This will not effect newly opened shells.</p>
<p>Without a parameter, shows the version of perl currently in use.</p> <h2>COMMAND: SWITCH</h2>
<p>Usage: perlbrew switch [ &lt;name&gt; ]</p>
<p>Switch to the given version, and makes it the default for this and all future terminal sessions.</p>
<p>Without a parameter, shows the version of perl currently selected.</p> <h2>COMMAND: LIST</h2>
<p>Usage: perlbrew list</p>
<p>List all perl installations inside perlbrew root specified by $PERLBREW_ROOT environment variable. By default, the value is &quot;~/perl5/perlbrew&quot;.</p>
<p>If there are libs associated to some perl installations, they will be included as part of the name. The output items in this list can be the argument in various other commands.</p> <h2>COMMAND: AVAILABLE</h2>
<p>Usage: perlbrew available [--all]</p>
<p>List the recently available versions of perl on CPAN.</p>
<p>By default, the latest sub-version of each stable versions are listed.</p>
<p>To get a list of all perls ever released, inculding development and RC versions, run the command with &quot;--all&quot; option.</p> <h2>COMMAND: OFF</h2>
<p>Usage: perlbrew off</p>
<p>Temporarily disable perlbrew in the current shell. Effectively re-enables the default system Perl, whatever that is.</p>
<p>This command works only if you add the statement of `source $PERLBREW_ROOT/etc/bashrc` in your shell initialization (bashrc / zshrc).</p> <h2>COMMAND: SWITCH-OFF</h2>
<p>Usage: perlbrew switch-off</p>
<p>Permananently disable perlbrew. Use &quot;switch&quot; command to re-enable it. Invoke &quot;use&quot; command to enable it only in the current shell.</p>
<p>Re-enables the default system Perl, whatever that is.</p> <h2>COMMAND: ALIAS</h2>
<p>Usage: perlbrew alias [-f] create &lt;name&gt; &lt;alias&gt;</p>

<pre>    Create an alias for the installation named &lt;name&gt;.
</pre>
<p>Usage: perlbrew alias [-f] rename &lt;old_alias&gt; &lt;new_alias&gt;</p>

<pre>    Rename the alias to a new name.
</pre>
<p>Usage: perlbrew alias delete &lt;alias&gt;</p>

<pre>    Delete the given alias.
</pre> <h2>COMMAND: EXEC</h2>
<p>Usage: perlbrew exec [options] &lt;command&gt; &lt;args...&gt;</p>
<p>Options for &quot;exec&quot; command:</p>

<pre>    --with perl-version,... - only use these versions
    --min n.nnnnn           - minimum perl version
                              (format is the same as in 'use 5.012')
    --max n.nnnnn           - maximum perl version
    --halt-on-error         - stop on first nonzero exit status
</pre>
<p>Execute command for each perl installations, one by one.</p>
<p>For example, run a Hello program:</p>

<pre>    perlbrew exec perl -e 'print &quot;Hello from $]\n&quot;'
</pre>
<p>The output looks like this:</p>

<pre>    perl-5.12.2
    ==========
    Hello word from perl-5.012002
    perl-5.13.10
    ==========
    Hello word from perl-5.013010
    perl-5.14.0
    ==========
    Hello word from perl-5.014000
</pre>
<p>Notice that the command is not executed in parallel.</p>
<p>When &quot;--with&quot; argument is provided, the command will be only executed with the specified perl installations. The following command install Moose module into perl-5.12, regardless the current perl:</p>

<pre>    perlbrew exec --with perl-5.12 cpanm Moose
</pre>
<p>Multiple installation names can be provided:</p>

<pre>    perlbrew exec --with perl-5.12,perl-5.12-debug,perl-5.14.2 cpanm Moo
</pre>
<p>They are split by either spaces or commas. When spaces are used, it is required to quote the whole specification as one argument, but then commas can be used in the installation names:</p>

<pre>    perlbrew exec --with '5.12 5.12,debug 5.14.2@nobita @shizuka' cpanm Moo
</pre>
<p>As demonstrated above, &quot;perl-&quot; prefix can be omitted, and lib names can be specified too. Lib names can appear without a perl installation name, in such cases it is assumed to be &quot;current perl&quot;.</p>
<p>At the moment, any specified names that fails to be resolved as a real installation names are silently ignored in the output. Also, the command exit status are not populated back.</p> <h2>COMMAND: ENV</h2>
<p>Usage: perlbrew env [ &lt;name&gt; ]</p>
<p>Low-level command. Invoke this command to see the list of environment variables that are set by &quot;perlbrew&quot; itself for shell integration.</p>
<p>The output is something similar to this (if your shell is bash/zsh):</p>

<pre>    export PERLBREW_ROOT=/Users/gugod/perl5/perlbrew
    export PERLBREW_VERSION=0.31
    export PERLBREW_PATH=/Users/gugod/perl5/perlbrew/bin:/Users/gugod/perl5/perlbrew/perls/current/bin
    export PERLBREW_PERL=perl-5.14.1
</pre>
<p>tcsh / csh users should see 'setenv' statements instead of `export`.</p> <h2>COMMAND: SYMLINK-EXECUTABLES</h2>
<p>Usage: perlbrew symlink-executables [ &lt;name&gt; ]</p>
<p>Low-level command. This command is used to create the &quot;perl&quot; executable symbolic link to, say, &quot;perl5.13.6&quot;. This is only required for development version of perls.</p>
<p>You don't need to do this unless you have been using old perlbrew to install perls, and you find yourself confused because the perl that you just installed appears to be missing after invoking `use` or `switch`. perlbrew changes its installation layout since version 0.11, which generates symlinks to executables in a better way.</p>
<p>If you just upgraded perlbrew (from 0.11 or earlier versions) and &quot;perlbrew switch&quot; failed to work after you switch to a development release of perl, say, perl-5.13.6, run this command:</p>

<pre>    perlbrew symlink-executables perl-5.13.6
</pre>
<p>This essentially creates this symlink:</p>

<pre>   ${PERLBREW_ROOT}/perls/perl-5.13.6/bin/perl
   -&gt; ${PERLBREW_ROOT}/perls/perl-5.13.6/bin/perl5.13.6
</pre>
<p>Newly installed perls, whether they are development versions or not, does not need manually treatment with this command.</p> <h2>COMMAND: INSTALL-CPANM</h2>
<p>Usage: perlbrew install-cpanm</p>
<p>Install the &quot;cpanm&quot; standalone executable in &quot;$PERLBREW_ROOT/bin&quot;.</p>
<p>For more rationale about the existence of this command, read &lt;https://perlbrew.pl/Perlbrew-and-Friends.html&gt;</p>
<p>Usage: perlbrew install-cpm</p>
<p>Install the &quot;cpm&quot; standalone executable in &quot;$PERLBREW_ROOT/bin&quot;.</p> <h2>COMMAND: INSTALL-PATCHPERL</h2>
<p>Usage: perlbrew install-patchperl</p>
<p>Install the &quot;patchperl&quot; standalone executable in &quot;$PERLBREW_ROOT/bin&quot;. This is automatically invoked if your perlbrew installation is done with the installer, but not with cpan.</p>
<p>For more rationale about the existence of this command, read &lt;https://perlbrew.pl/Perlbrew-and-Friends.html&gt;</p> <h2>COMMAND: SELF-UPGRADE</h2>
<p>Usage: perlbrew self-upgrade</p>
<p>This command upgrades Perlbrew to its latest version.</p> <h2>COMMAND: SELF-INSTALL</h2>
<p>Usage: perlbrew self-install</p>
<p>NOTICE: You should not need to run this command in your daily routine.</p>
<p>This command installs perlbrew itself to &quot;$PERLBREW_ROOT/bin&quot;. It is intended to be used by the perlbrew installer. However, you could manually do the following to re-install only the &quot;perlbrew&quot; executable:</p>

<pre>    curl https://raw.githubusercontent.com/gugod/App-perlbrew/master/perlbrew -o perlbrew
    perl ./perlbrew self-install
</pre>
<p>It is slightly different from running the perlbrew installer because &quot;patchperl&quot; is not installed in this case.</p> <h2>COMMAND: CLEAN</h2>
<p>Usage: perlbrew clean</p>
<p>Removes all previously downloaded Perl tarballs and build directories.</p> <h2>COMMAND: VERSION</h2>
<p>Usage: perlbrew version</p>
<p>Show the version of perlbrew.</p> <h2>COMMAND: LIB</h2>
<p>Usage: perlbrew lib &lt;action&gt; &lt;lib-name&gt;</p>

<pre>    perlbrew lib list
    perlbrew lib create &lt;lib-name&gt;
    perlbrew lib delete &lt;lib-name&gt;
</pre>
<p>The `lib` command is used to manipulate local::lib roots inside perl installations. Effectively it is similar to `perl -Mlocal::lib=/path/to/lib-name`, but a little bit more than just that.</p>
<p>A lib name can be a short name, containing alphanumeric, like 'awesome', or a full name, prefixed by a perl installation name and a '@' sign, for example, 'perl-5.14.2@awesome'.</p>
<p>Here are some a brief examples to invoke the `lib` command:</p>

<pre>    # Create lib perl-5.12.3@shizuka
    perlbrew lib create perl-5.12.3@shizuka
    # Create lib perl-5.14.2@nobita and perl-5.14.2@shizuka
    perlbrew use perl-5.14.2
    perlbrew lib create nobita
    perlbrew lib create shizuka
    # See the list of use/switch targets
    perlbrew list
    # Activate a lib in current shell
    perlbrew use perl-5.12.3@shizuka
    perlbrew use perl-5.14.2@nobita
    perlbrew use perl-5.14.2@shizuka
    # Activate a lib as default
    perlbrew switch perl-5.12.3@shizuka
    perlbrew switch perl-5.14.2@nobita
    perlbrew switch perl-5.14.2@shizuka
    # Delete lib perl-5.14.2@nobita and perl-5.14.2@shizuka
    perlbrew use perl-5.14.2
    perlbrew lib delete nobita
    perlbrew lib delete shizuka
    # Delete lib perl-5.12.3@shizuka
    perlbrew lib delete perl-5.12.3@shizuka
</pre>
<p>Short lib names are local to current perl. A lib name 'nobita' can refer to 'perl-5.12.3@nobita' or 'perl-5.14.2@nobita', whichever is activated in the current shell.</p>
<p>When &quot;use&quot;ing or &quot;switch&quot;ing to a lib, always provide the long name. A simple rule: the argument to &quot;use&quot; or &quot;switch&quot; command should appear in the output of &quot;perlbrew list&quot;.</p> <h2>COMMAND: UPGRADE-PERL</h2>
<p>Usage: perlbrew upgrade-perl</p>
<p>Running this command upgrades the currently activated perl to its latest released brothers. If you have a shell with 5.32.0 activated, it upgrades it to 5.32.1.</p>
<p>Minor Perl releases (ex. 5.x.*) are binary compatible with one another, so this command offers you the ability to upgrade older perlbrew environments in place.</p> <h2>COMMAND: DOWNLOAD</h2>
<p>Usage: <br/> perlbrew download &lt;perl-release&gt;</p>
<p>Examples: <br/> perlbrew download perl-5.14.2 <br/> perlbrew download perl-5.16.1 <br/> perlbrew download perl-5.17.3</p>
<p>Download the specified version of perl distribution tarball under the directory &quot;$PERLBREW_ROOT/dists/&quot;.</p>
<p>The argument &quot;perl-release&quot; should be one of the items from &quot;perlbrew available&quot; command.</p> <h2>COMMAND: LIST-MODULES</h2>
<p>Usage: <br/> perlbrew list-modules</p>
<p>List all installed cpan modules for the current perl.</p>
<p>This command can be used in conjunction with `perlbrew exec` to migrate your module installation to different perl. The following command re-installs all modules under perl-5.16.0:</p>

<pre>    perlbrew list-modules | perlbrew exec --with perl-5.16.0 cpanm
</pre>
<p>Note that this installs the <i>latest</i> versions of the Perl modules on the new perl, which are not necessarily the <i>same</i> module versions you had installed previously.</p> <h2>COMMAND: CLONE-MODULES</h2>
<p>Usage:</p>

<pre>    perlbrew clone-modules [options] &lt;destination&gt;
    perlbrew clone-modules [options] &lt;source&gt; &lt;destination&gt;
</pre>
<p>Options:</p>

<pre>    --notest    Skip all module tests
</pre>
<p>This command re-installs all CPAN modules found from one installation to another. For example, this lists all modules under '5.26.1' and re-installs them under '5.27.7':</p>

<pre>    perlbrew clone-modules 5.26.1 5.27.7
</pre>
<p>The argument &quot;source&quot; is optional and defaults to the currently activated one. However if none is activated (perlbrew is switched off), it is an error.</p>
<p>Note that this does not guarantee that the versions of modules stay the same in the destination.</p> <h2>COMMAND: MAKE-SHIM</h2>
<p>Usage:</p>

<pre>    perlbrew make-shim &lt;program&gt;
    perlbrew make-shim -o &lt;shim-name&gt; &lt;program&gt;
    perlbrew make-shim --output &lt;shim-name&gt; &lt;program&gt;
</pre>
<p>This commands produce an executable file under current directory named &quot;program&quot;, or &quot;shim-name&quot; if given after &quot;--output&quot; (or &quot;-o&quot; for short). The output is a shell-wrapper, a shim, of the named program inside current perlbrew environment.</p>
<p>When the shim is executed, the original &quot;program&quot; is then executed with all relevant environment variable set to the perlbrew environment it is installed in, regardless which perlbrew environment is currently activated. The shim can also be moved to different directories and, such as the conventional &quot;~/.local/bin&quot;, so it is always available.</p>
<p>For example, you may find &quot;tldr&quot; from App::tldr a handy tool and decide to install it inside your daily working environment:</p>

<pre>    perlbrew use perl-5.36.1
    cpm install -g App::tldr
</pre>
<p>But when you occasionally have to switch to a different environment, &quot;PATH&quot; would be tweaked and the command &quot;tldr&quot; would went missing, and that is the expected outcome:</p>

<pre>    perlbrew use perl-5.18.4
    tldr perl  #=&gt; error: command not found
</pre>
<p>It would be nice if &quot;tldr&quot; can be made universally available. One way to mitigate such needs is to prepare install the &quot;tldr&quot; program outside of &quot;PERLBREW_ROOT&quot;, while still utilize perlbrew environment to run it.</p>
<p>For example, prepare a conventional directory &quot;~/.local/bin&quot; and put that in &quot;PATH&quot;, then:</p>

<pre>    perlbrew use perl-5.36.1
    cd /tmp
    perlbrew make-shim tldr
    mv /tmp/tldr ~/.local/bin/tldr
</pre>
<p>This &quot;~/.local/bin/tldr&quot; is a shell-wrapper of the actual &quot;tldr&quot; program, and it internally activates the perlbrew environment &quot;perl-5.36.1&quot;. Running the tldr shim will then always run the actual &quot;tldr&quot;, no matter which perlbrew environment is activated, or even if perlbrew is turned off. The only requirements is that the perlbrew environment &quot;perl-5.36.1&quot; and the installation of &quot;App::tldr&quot; has to remain.</p> <h2>COMMAND: MAKE-PP</h2>
<p>Usage:</p>

<pre>    perlbrew make-pp -i &lt;path&gt; -o &lt;path&gt;
    perlbrew make-pp --input &lt;path&gt; --output &lt;path&gt;
</pre>
<p>This command takes a path of a perl program (the input), and produce a PAR-packed version of that program to the specified path (the output). Essentially this is a wrapper of &quot;pp&quot; from PAR::Packer, hence the name.</p>
<p>This requires the current perlbrew environment to have PAR and PAR::Packer installed first. Otherwise &quot;make-pp&quot; bails out. In addition, if the current perl is not a perlbrew-managed perl, or if the given output path is already occupied, &lt;make-pp&gt; also bails out.</p>
<p>The produced file is a standalone binary executable containing these content:</p>

<pre>    1. The input perl program
    2. perl runtime
    3. all core perl libs of current perl
    4. the entire site lib
    5. the entire local lib (managed by `perlbrew lib` command), if active.
</pre>
<p>It is expected that the executable can then be running on a different machine of the same OS and arch.</p>
<p>Noted that this approach is the maximum overkill for packing one program as it'll be definitely packaing a lot more then the exact list of runtime dependencies of the named program. &quot;make-pp&quot; is meant for a lazy solution for a non-trivial problem of perfectly determing the runtime dependencies of an arbitarary program.</p> <h2>SEE ALSO</h2>
<p>App::perlbrew, App::cpanminus, Devel::PatchPerl</p>
