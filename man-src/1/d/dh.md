---

title: "dh(1)"
name: "dh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh/"
description: "dh – debhelper command sequencer"
---

<p>dh – debhelper command sequencer</p> <h2>SYNOPSIS</h2>
<pre><code>dh sequence [--with addon[,addon ...]] [--list] [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh</b> runs a sequence of debhelper commands. The supported <i>sequence</i>s correspond to the targets of a <i>debian/rules</i> file: <b>build-arch</b>, <b>build-indep</b>, <b>build</b>, <b>clean</b>, <b>install-indep</b>, <b>install-arch</b>, <b>install</b>, <b>binary-arch</b>, <b>binary-indep</b>, and <b>binary</b>.</p> <h2>OVERRIDE AND HOOK TARGETS</h2>
<p>A <i>debian/rules</i> file using <b>dh</b> can override the command that is run at any step in a sequence, by defining an override target. It is also possible to inject a command before or after any step without affecting the step itself.</p> <h3>Injecting commands before or after a step</h3>
<p><i>Note</i>: This feature requires debhelper 12.8 or later plus the package must use compatibility mode 10 or later.</p>
<p>To inject commands before <i>dh_command</i>, add a target named <b>execute_before_</b><i>dh_command</i> to the rules files. Similarly, if you want to inject commands after <i>dh_command</i>, add the target <b>execute_after_</b><i>dh_command</i>. Both targets can be used for the same <i>dh_command</i> and also even if the command is overridden (as described in &quot;Overriding a command&quot; below).</p>
<p>When these targets are defined, <b>dh</b> will call the targets respectively before or after it would invoke <i>dh_command</i> (or its override target).</p> <h3>Overriding a command</h3>
<p>To override <i>dh_command</i>, add a target named <b>override_</b><i>dh_command</i> to the rules file. When it would normally run <i>dh_command</i>, <b>dh</b> will instead call that target. The override target can then run the command with additional options, or run entirely different commands instead. See examples below.</p>
<p>As of <b>debhelper</b> version <b>13.25</b>, override targets (but not other hook targets) can use the <b>$(DH_OVERRIDDEN_COMMAND)</b> makefile variable to run the command being overridden exactly as it was. This can be useful if you want to add extra options like:</p>

<pre>    # These examples require debhelper/13.25 or later
    override_dh_auto_configure:
        $(DH_OVERRIDDEN_COMMAND) -- --with-foo --with-bar
    override_dh_auto_test:
        fakeroot $(DH_OVERRIDDEN_COMMAND)
</pre>
<p>Note this variable is only useful if you want to run the original command with something extra. If you just want to run the original command with no changes, use <b>execute_before_dh_foo</b> or/and <b>execute_after_dh_foo</b> instead.</p>
<p>Be careful with this variable. In older versions of <b>debhelper</b>, the variable is unset, which will cause it to expand to nothing. Depending on what else is on the line, this may not cause a failure where you expect it.</p>
<p>Additionally, be careful with typos. English has a grammatical irregularity here, where <b>override</b> has one <b>d</b> (target name; imperative) whereas the <b>OVERRIDDEN</b> has two <b>D</b>s (variable name; past particle). It is unfortunate and confusing, but that is how English grammar works.</p> <h3>Architecture dependent/independent override and hook targets</h3>
<p>The override and hook targets can also be defined to run only when building architecture dependent or architecture independent packages. Use targets with names like <b>override_</b><i>dh_command</i><b>-arch</b> and <b>execute_after_</b><i>dh_command</i><b>-indep</b>.</p>
<p>This feature is available since debhelper 8.9.7 (for override targets) and 12.8 (for hook targets).</p> <h3>Completely empty targets</h3>
<p>As a special optimization, <b>dh</b> will skip a target if it is completely empty and does not depend on any other target. This is mostly useful for override targets, where the command will simply be skipped without the overhead of invoking a dummy target.</p>
<p>Note that the target has to be completely empty for this to work:</p>

<pre>     # Skip dh_bar - the good and optimized way
     # Some rationale for skipping dh_bar goes here
     override_dh_bar:
     # Skip dh_foo - the slow way
     override_dh_foo:
        # Some rationale for skipping dh_foo goes here
        # (these comments causes a dummy target to be run)
</pre> <h3>Verifying targets are picked up by dh</h3>
<p>As of debhelper 13.10, you can use <b>dh_assistant</b>(1) to see which override and hook targets will be seen by <b>dh</b>. Here is an example run of <b>dh_assistant</b>(1) along with its output:</p>

<pre>    $ dh_assistant detect-hook-targets
    {
       &quot;commands-not-in-path&quot;: [
          &quot;dh_foo&quot;
       ],
       &quot;hook-targets&quot;: [
          {
             &quot;command&quot;: &quot;dh_strip_nondeterminism&quot;,
             &quot;is-empty&quot;: true,
             &quot;package-section-param&quot;: null,
             &quot;target-name&quot;: &quot;override_dh_strip_nondeterminism&quot;
          },
          {
             &quot;command&quot;: &quot;dh_foo&quot;,
             &quot;is-empty&quot;: false,
             &quot;package-section-param&quot;: &quot;-a&quot;,
             &quot;target-name&quot;: &quot;override_dh_foo-arch&quot;
          }
       ]
    }
</pre>
<p>The <b>commands-not-in-path</b> is useful for spotting mistakes in the hook target names. A non-empty value implies one of more hook targets are related to a command that is either not installed or no command with that name exists at all. It is generally worth double checking these.</p>
<p>Additionally, the <b>is-empty</b> attribute for each hook target can be used for seeing whether a hook target triggers the &quot;Completely empty targets&quot; optimization.</p>
<p>If you are interested in the other attributes, please read the <b>dh_assistant</b>(1) for the details.</p>
<p><i>Verifying targets are picked up by dh (when debhelper is older than 13.10)</i></p>
<p>On older versions of debhelper, you have to use <b>dh</b> with <b>--no-act</b>. You can use the following command as an example:</p>

<pre>    $ dh binary --no-act | grep dh_install | head -n5
         dh_installdirs
         dh_install
         debian/rules execute_after_dh_install
         dh_installdocs
         dh_installchangelogs
</pre>
<p>The <b>debian/rules execute_after_dh_install</b> in the output, which signals that <b>dh</b> registered a <b>execute_after_dh_install</b> target and would run it directly after <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1).</p>
<p>Note that &quot;Completely empty targets&quot; will be omitted in the listing above. This makes it a bit harder to spot as you are looking for the omission of a command name. But otherwise, the principle remains the same.</p> <h3>Caveats with hook targets and makefile conditionals</h3>
<p>If you choose to wrap a hook target in makefile conditionals, please be aware that <b>dh</b> computes all the hook targets ahead of time and caches the result for that run. Furthermore, the conditionals will be invoked again when <b>dh</b> calls the hook target later and will assume the answer did not change.</p>
<p>The parsing and caching <i>often</i> happens before <b>dh</b> knows whether it will build arch:any (-a) or/and arch:all (-i) packages, which can produce confusing results - especially when <b><a href="/docs/linux/man/1-dh_listpackages/">dh_listpackages</a></b>(1) is part of the conditional.</p>
<p>Most of the problems can be avoided by making the hook target unconditional and then have the &quot;body&quot; be partially or completely conditional. As an example:</p>

<pre>      # SIMPLE: It is well-defined what happens.  The hook target
      # is always considered.  The &quot;maybe run this&quot; bit is
      # conditional but dh_foo is definitely skipped.
      #
      # Note: The conditional is evaluated &quot;twice&quot; where its
      # influences what happens.  Once when dh check which hook
      # targets exist and once when the override_dh_foo hook target
      # is run.  If *either* times return false, &quot;maybe run this&quot;
      # is skipped.
      override_dh_foo:
      ifneq (...)
          maybe run this
      endif
      # SIMPLE: This is also well-defined.  The hook target is always
      # run and dh_bar is skipped.  The &quot;maybe run this&quot; bit is
      # conditional as one might expect.
      #
      # Note: The conditional is still evaluated multiple times (in
      # different process each time).  However, only the evaluation
      # that happens when the hook target is run influences what
      # happens.
      override_dh_bar:
          : # Dummy command to force the target to always be run
      ifneq (...)
          maybe run this
      endif
      # COMPLICATED: This case can be non-trivial and have sharp edges.
      # Use at your own peril if dh_listpackages in the conditional.
      #
      # Here, either dh_baz is run normally OR &quot;maybe run this&quot; is run
      # instead.
      #
      # And it gets even more complicated to reason about if dh needs to
      # recurse into debian/rules because you have an &quot;explicit&quot;
      # standard target (e.g. a &quot;build-arch:&quot; target separate from &quot;%:&quot;).
      ifneq (...)
      override_dh_baz:
          maybe run this
      endif
</pre>
<p>These recipes are also relevant for conditional dependency targets, which are often seen in a variant of the following example:</p>

<pre>      COND_TASKS =
      ifneq (...)
      COND_TASKS += maybe-run-this
      endif
      ...
      maybe-run-this:
          ...
      # SIMPLE: It is well-defined what happens.  Either the
      # $(COND_TASKS) are skipped or run.
      #
      # Note: The conditional is evaluated &quot;twice&quot; where its
      # influences what happens.  Once when dh check which hook
      # targets exist and once when the override_dh_foo hook target
      # is run.  If *either* times return false, $(COND_TASKS)
      # is skipped.
      override_dh_foo: $(COND_TASKS)
      # SIMPLE: This is also well-defined.  The hook target is always
      # run and dh_bar is skipped.  The $(COND_TASKS) bit is
      # conditional as one might expect.
      #
      # Note: The conditional is still evaluated multiple times (in
      # different process each time).  However, only the evaluation
      # that happens when the hook target is run influences what
      # happens.
      override_dh_bar: $(COND_TASKS)
          : # Dummy command to force the target to always be run
      # COMPLICATED: This case can be non-trivial and have sharp edges.
      # Use at your own peril if dh_listpackages in the conditional.
      #
      ifneq (...)
      override_dh_baz: $(COND_TASKS)
      endif
</pre>
<p>When in doubt, pick the relevant <b>SIMPLE</b> case in the examples above that match your need.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--with</b> <i>addon</i>[<b>,</b><i>addon</i> ...]</dt> 
<dd>Add the debhelper commands specified by the given addon to appropriate places in the sequence of commands that is run. This option can be repeated more than once, or multiple addons can be listed, separated by commas. This is used when there is a third-party package that provides debhelper commands. See the <i>PROGRAMMING</i> file for documentation about the sequence addon interface. <p>A <b>Build-Depends</b> relation on the package <b>dh-sequence-</b><i>addon</i> implies a <b>--with</b> <i>addon</i>. This avoids the need for an explicit <b>--with</b> in <i>debian/rules</i> that only duplicates what is already declared via the build dependencies in <i>debian/control</i>. The relation can (since 12.5) be made optional via e.g. build-profiles. This enables you to easily disable an addon that is only useful with certain profiles (e.g. to facilitate bootstrapping).</p> <p>Since debhelper 12.5, addons can also be activated in <b>indep</b>-only mode (via <b>Build-Depends-Indep</b>) or <b>arch</b>-only mode (via <b>Build-Depends-Arch</b>). Such addons are only active in the particular sequence (e.g. <b>binary-indep</b>) which simplifies dependency management for cross-builds.</p> <p>Please note that addons activated via <b>Build-Depends-Indep</b> or <b>Build-Depends-Arch</b> are subject to additional limitations to ensure the result is deterministic even when the addon is unavailable (e.g. during clean). This implies that some addons are incompatible with these restrictions and can only be used via <b>Build-Depends</b> (or manually via <i>debian/rules</i>). Currently, such addons can only add commands to sequences.</p> </dd> 
<dt><b>--without</b> <i>addon</i></dt> 
<dd>The inverse of <b>--with</b>, disables using the given addon. This option can be repeated more than once, or multiple addons to disable can be listed, separated by commas.</dd> 
<dt><b>--list</b>, <b>-l</b></dt> 
<dd>List all available addons. <p>When called only with this option, <b>dh</b> can be called from any directory (i.e. it does not need access to files from a source package).</p> </dd> 
<dt><b>--no-act</b></dt> 
<dd>Prints commands that would run for a given sequence, but does not run them. <p>Note that dh normally skips running commands that it knows will do nothing. With --no-act, the full list of commands in a sequence is printed.</p> </dd>
</dl>
<p>Other options passed to <b>dh</b> are passed on to each command it runs. This can be used to set an option like <b>-v</b> or <b>-X</b> or <b>-N</b>, as well as for more specialised options.</p> <h2>EXAMPLES</h2>
<p>To see what commands are included in a sequence, without actually doing anything:</p>

<pre>        dh binary-arch --no-act
</pre>
<p>This is a very simple rules file, for packages where the default sequences of commands work with no additional options.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
</pre>
<p>Often you'll want to pass an option to a specific debhelper command. The easy way to do with is by adding an override target for that command.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        override_dh_strip:
                dh_strip -Xfoo
        override_dh_auto_configure:
                dh_auto_configure -- --with-foo --disable-bar
</pre>
<p>Sometimes the automated <b><a href="/docs/linux/man/1-dh_auto_configure/">dh_auto_configure</a></b>(1) and <b><a href="/docs/linux/man/1-dh_auto_build/">dh_auto_build</a></b>(1) can't guess what to do for a strange package. Here's how to avoid running either and instead run your own commands.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        override_dh_auto_configure:
                ./mondoconfig
        override_dh_auto_build:
                make universe-explode-in-delight
</pre>
<p>Another common case is wanting to do something manually before or after a particular debhelper command is run.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        # Example assumes debhelper/12.8 and compat 10+
        execute_after_dh_fixperms:
                chmod 4755 debian/foo/usr/bin/foo
</pre>
<p>If you are on an older debhelper or compatibility level, the above example would have to be written as.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        # Older debhelper versions or using compat 9 or lower.
        override_dh_fixperms:
                dh_fixperms
                chmod 4755 debian/foo/usr/bin/foo
</pre>
<p>Python tools are not run by dh by default, due to the continual change in that area. Here is how to use <b>dh_python2</b>.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --with python2
</pre>
<p>Here is how to force use of Perl's <b>Module::Build</b> build system, which can be necessary if debhelper wrongly detects that the package uses MakeMaker.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --buildsystem=perl_build
</pre>
<p>Here is an example of overriding where the <b>dh_auto_</b><i>*</i> commands find the package's source, for a package where the source is located in a subdirectory.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --sourcedirectory=src
</pre>
<p>And here is an example of how to tell the <b>dh_auto_</b><i>*</i> commands to build in a subdirectory, which will be removed on <b>clean</b>.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --builddirectory=build
</pre>
<p>If your package can be built in parallel, please either use compat 10 or pass <b>--parallel</b> to dh. Then <b>dpkg-buildpackage -j</b> will work.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --parallel
</pre>
<p>If your package cannot be built reliably while using multiple threads, please pass <b>--no-parallel</b> to dh (or the relevant <b>dh_auto_</b><i>*</i> command):</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@ --no-parallel
</pre>
<p>Here is a way to prevent <b>dh</b> from running several commands that you don't want it to run, by defining empty override targets for each command.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        # Commands not to run:
        override_dh_auto_test override_dh_compress override_dh_fixperms:
</pre>
<p>A long build process for a separate documentation package can be separated out using architecture independent overrides. These will be skipped when running build-arch and binary-arch sequences.</p>

<pre>        #!/usr/bin/make -f
        %:
                dh $@
        override_dh_auto_build-indep:
                $(MAKE) -C docs
        # No tests needed for docs
        override_dh_auto_test-indep:
        override_dh_auto_install-indep:
                $(MAKE) -C docs install
</pre>
<p>Adding to the example above, suppose you need to chmod a file, but only when building the architecture dependent package, as it's not present when building only documentation.</p>

<pre>        # Example assumes debhelper/12.8 and compat 10+
        execute_after_dh_fixperms-arch:
                chmod 4755 debian/foo/usr/bin/foo
</pre> <h2>DEBHELPER PROVIDED DH ADDONS</h2>
<p>The primary purpose of <b>dh</b> addons is to provide easy integration with third-party provided features for debhelper. However, debhelper itself also provide a few sequences that can be useful in some cases. These are documented in this list:</p>
<dl> 
<dt>build-stamp</dt> 
<dd>A special addon for controlling whether <b>dh</b> (in compat 10 or later) will create stamp files to tell whether the build target has been run successfully. See &quot;INTERNALS&quot; for more details. <p>This addon is active by default but can disabled by using <b>dh $@ --without build-stamp</b></p> </dd> 
<dt>dwz</dt> 
<dd>Adds <b><a href="/docs/linux/man/1-dh_dwz/">dh_dwz</a></b>(1) to the sequence. <p>Note this is only relevant in compats below 11 or in compat 14+. It was on by default in compat 12 and 13.</p> </dd> 
<dt>elf-tools</dt> 
<dd>This addon adds tools related to ELF files to the sequence such as <b><a href="/docs/linux/man/1-dh_strip/">dh_strip</a></b>(1) and <b><a href="/docs/linux/man/1-dh_shlibdeps/">dh_shlibdeps</a></b>(1) <p>This addon is <i>conditionally</i> active by default for architecture specific packages - that is, it is skipped for arch:all packages. In the special case where you need these tools to work on arch:all packages, you can use <b>--with elf-tools</b> to activate it unconditionally.</p> </dd> 
<dt>installinitramfs (obsolete)</dt> 
<dd>Adds <b>dh_installinitramfs</b>(1) to the sequence in compat level 11 or below. Obsolete in compat 12 or later.</dd> 
<dt>root-sequence (internal)</dt> 
<dd>This is reserved for internal usage.</dd> 
<dt>single-binary</dt> 
<dd>A special-purpose addon that makes debhelper run in &quot;single binary&quot; mode. <p>When active, it will pass <b>--destdir=debian/</b><b><i>package</i></b><b>/</b> to <b><a href="/docs/linux/man/1-dh_auto_install/">dh_auto_install</a></b>(1). This makes every file &quot;installed&quot; by the upstream build system part of the (only) binary package by default without having to use other helpers such as <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1).</p> <p>The addon will refuse to activate when the source package lists 2 or more binary packages in <i>debian/control</i> as a precaution.</p> <p>Before compat 15. this behaviour was the default when there was only a single binary package listed in <i>debian/control</i>. In compat 15 and later, this addon must explicitly be activated for this feature to work.</p> <p>The rationale for requiring this as an explicit choice is that if it is implicit then debhelper will silently change behaviour on adding a new binary package. This has caused many RC bugs when maintainers renamed a binary and added transitional packages with the intention of supporting seamless upgrades. The result would often be two empty binary packages that were uploaded to archive with users frustrated as their &quot;upgrade&quot; removed their programs.</p> </dd> 
<dt>systemd (obsolete)</dt> 
<dd>Adds <b><a href="/docs/linux/man/1-dh_systemd_enable/">dh_systemd_enable</a></b>(1) and <b><a href="/docs/linux/man/1-dh_systemd_start/">dh_systemd_start</a></b>(1) to the sequence in compat level 10 or below. Obsolete in compat 11 or later.</dd>
</dl> <h2>INTERNALS</h2>
<p>If you're curious about <b>dh</b>'s internals, here's how it works under the hood.</p>
<p>In compat 10 (or later), <b>dh</b> creates a stamp file <i>debian/debhelper-build-stamp</i> after the build step(s) are complete to avoid re-running them. It is possible to avoid the stamp file by passing <b>--without=build-stamp</b> to <b>dh</b>. This makes &quot;no clean&quot; builds behave more like what some people expect at the expense of possibly running the build and test twice (the second time as root or under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1)).</p>
<p>Inside an override target, <b>dh_*</b> commands will create a log file <i>debian/package.debhelper.log</i> to keep track of which packages the command(s) have been run for. These log files are then removed once the override target is complete.</p>
<p>In compat 9 or earlier, each debhelper command will record when it's successfully run in <i>debian/package.debhelper.log</i>. (Which <b>dh_clean</b> deletes.) So <b>dh</b> can tell which commands have already been run, for which packages, and skip running those commands again.</p>
<p>Each time <b>dh</b> is run (in compat 9 or earlier), it examines the log, and finds the last logged command that is in the specified sequence. It then continues with the next command in the sequence.</p>
<p>A sequence can also run dependent targets in debian/rules. For example, the &quot;binary&quot; sequence runs the &quot;install&quot; target.</p>
<p><b>dh</b> uses the <b>DH_INTERNAL_OPTIONS</b> environment variable to pass information through to debhelper commands that are run inside override targets. The contents (and indeed, existence) of this environment variable, as the name might suggest, is subject to change at any time.</p>
<p>Commands in the <b>build-indep</b>, <b>install-indep</b> and <b>binary-indep</b> sequences are passed the <b>-i</b> option to ensure they only work on architecture independent packages, and commands in the <b>build-arch</b>, <b>install-arch</b> and <b>binary-arch</b> sequences are passed the <b>-a</b> option to ensure they only work on architecture dependent packages.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
