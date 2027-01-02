---
title: "Minilla(3)"
name: "minilla"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minilla/"
description: "Minilla – CPAN module authoring tool"
---

<p>Minilla – CPAN module authoring tool</p> <h2>SYNOPSIS</h2>
<pre><code>    minil new     - Create a new dist
    minil test    - Run test cases
    minil dist    - Make your dist tarball
    minil install - Install your dist
    minil release - Release your dist to CPAN
    minil run     - Run arbitrary commands against build dir</code></pre><h2>DESCRIPTION</h2>
<p>Minilla is a CPAN module authoring tool. Minilla provides minil command for authorizing a CPAN distribution.</p>

<pre>    (M::I - inc) + shipit + (dzil - plugins)
</pre> <h2>CONVENTION</h2>
<p>As stated above, Minilla is opinionated. Minilla has a bold assumption and convention like the followings, which are almost compatible to the sister project Dist::Milla.</p>
<dl> 
<dt>Your modules are written in Pure Perl and are located in <i>lib/</i>.</dt> 
 
<dt>Your executable files are in <i>script/</i> directory, if any</dt> 
 
<dt>Your module is maintained with <b>Git</b>, &quot;git ls-files&quot; matches with what you will release and your remote is named <i>origin</i></dt> 
 
<dt>Your module has a static list of prerequisites that can be described in cpanfile</dt> 
 
<dt>Your module has a Changes file</dt> 
 
<dt>Your module requires at least perl 5.6.</dt> 

</dl> <h2>GETTING STARTED</h2>
<pre>    # First time only
    % cpanm --with-recommends Minilla
    # Minilla has only a few deps. It should be very quick
    # Make a new distribution
    % minil new Dist-Name
    % cd Dist-Name/
    # Git commit
    % git commit -m &quot;initial commit&quot;
    # Hack your code!
    % $EDITOR lib/Dist/Name.pm t/dist-name.t cpanfile
    # Done? Test and release it!
    % minil release
</pre>
<p>It's that easy.</p>
<p>You already have distributions with Module::Install, Module::Build, Dist::Zilla or ShipIt? Migrating is also trivial. See &quot;MIGRATING&quot; in Minilla::Tutorial for more details.</p> <h2>WHY MINILLA?</h2> <h3>Repository managed by Minilla is git install ready.</h3>
<p>The repository created and managed by Minilla is git install ready. You can install the library by &quot;cpanm git://...&quot;.</p>
<p>Of course, you can install Minilla from &quot;cpanm git://github.com/tokuhirom/Minilla.git&quot;.</p> <h3>Minilla is built on small libraries.</h3>
<p>Minilla is built on only few small libraries. You can install Minilla without a huge list of dependencies to heavy modules.</p> <h3>And, what is Minilla?</h3>
<pre>    Minilla is a Kaiju (Japanese giant monster) from the Godzilla series of films and is the first of several young Godzillas.
    https://en.wikipedia.org/wiki/Minilla
</pre> <h2>Minilla's release process</h2>
<p>Minilla's release process is the following.</p> <h3>CheckUntrackedFiles</h3>
<p>Checking git's untracked files. If there's untracked files, minilla will abort.</p> <h3>CheckOrigin</h3>
<p>This step will run the `git remote`. If there's no remote, minilla will abort.</p> <h3>CheckReleaseBranch</h3>
<p>Checking git's current branch is `release.branch` key in minil.toml. If no match, minilla will abort.</p> <h3>BumpVersion</h3>
<p>Minilla will show 'Next Release?' prompt. You can input next version number.</p>
<p>After that, minilla rewrites version numbers in **/*.pm, **/*.pl, and a script file contains perl-ish shebang.</p> <h3>CheckChanges</h3>
<p>You need to write Changes file. Your module's users need to know the difference between versions.</p>
<p>Minilla's Changes file includes `{{$NEXT}}` next version indicator. You should put update informations after that.</p> <h3>RegenerateFiles</h3>
<p>In this step, minilla will regenerate META.json, README.md and (Makefile.PL|Build.PL).</p> <h3>RunHooks</h3>
<p>This step runs commands listed on `release.hooks` key in minil.toml.</p> <h3>DistTest</h3>
<p>This script runs test cases in clean working directory with &quot;$ENV{RELEASE_TESTING} = 1&quot;.</p> <h3>MakeDist</h3>
<p>Make distribution tar ball.</p> <h3>UploadToCPAN</h3>
<p>Upload your module to CPAN.</p> <h3>RewriteChanges</h3>
<p>Rewrite Changes file. Minilla replaces &quot;{{$NEXT}}&quot; with released version number and current date &amp; time. And put &quot;{{$NEXT}}&quot; on the first line.</p> <h3>Commit</h3>
<p>Commit current directory with automatically generated commit message from Changes file. And push it to origin.</p> <h3>Tag</h3>
<p>Create new git tag and push it to origin.</p> <h2>CONFIGURATION</h2>
<p>Minilla uses <b>Convention over Configuration</b>.</p>
<p>But, you can write configurations to <i>minil.toml</i> file in TOML &lt;https://github.com/toml-lang/toml&gt; format. Minilla reads the <i>minil.toml</i> file in the root directory of your project.</p>
<dl> 
<dt>name</dt> 
<dd>You can write 'name' instead of automatically detecting project name out of the directory name.</dd> 
<dt>module_maker</dt> 
<dd>Minilla supports three module building mechanisms. Module::Build::Tiny is the default one and Module::Build or ExtUtils::MakeMaker are the alternatives. See also FAQ section in this document.  <pre>    module_maker=&quot;ModuleBuild&quot;
    </pre> </dd> 
<dt>readme_from</dt> 
<dd> <pre>    readme_from=&quot;lib/My/Foo.pod&quot;
    </pre> <p>You can specify the file to generate the README.md. This is a main module path by default.</p> </dd> 
<dt>tag_format</dt> 
<dd> <pre>    tag_format=&quot;perl/%v&quot;
    </pre> <p>format of the tag to apply. Defaults to %v. %v will replace with the distribution version.</p> </dd> 
<dt>abstract_from</dt> 
<dd> <pre>    abstract_from=&quot;lib/My/Foo.pod&quot;
    </pre> <p>Grab abstract information from the file contains pod.</p> </dd> 
<dt>authors_from</dt> 
<dd> <pre>    authors_from=&quot;lib/My/Foo.pod&quot;
    </pre> <p>Grab authors information from the file contains pod.</p> </dd> 
<dt>authority</dt> 
<dd> <pre>    authority = &quot;cpan:TOKUHIROM&quot;
    </pre> <p>Set x_authority attribute to META. See &lt;https://jawnsy.wordpress.com/2011/02/20/what-is-x_authority/&gt; for more details. Note that now PAUSE itself copies the permissions from the &quot;main module&quot; to any new modules entering the index for the first time, so you don't need to set this attribute anymore.</p> </dd> 
<dt>allow_pureperl</dt> 
<dd> <pre>    allow_pureperl=1
    </pre> <p>A boolean indicating the module is still functional without its XS parts. When an XS module is build with &quot;--pureperl_only&quot;, it will otherwise fail.</p> <p>It affects to Module::Build 0.4005+ only.</p> </dd> 
<dt>no_github_issues</dt> 
<dd> <pre>    no_github_issues=true
    </pre> <p>Minilla sets bugtracker to github/GitLab's issue tracker by default. But if you want to use RT, you can set this variable.</p> </dd> 
<dt>no_index</dt> 
<dd> <pre>    [no_index]
    directory=['t', 'xt', 'tools']
    </pre> <p>Minilla sets META.json's no_index as &quot;directory =&gt; ['t', 'xt', 'inc', 'share', 'eg', 'examples', 'author', 'builder']&quot; by default. But if you want to change them, you can set this section variable. If this section is set, specified variables are only used, in fact default settings are not merged.</p> </dd> 
<dt>c_source</dt> 
<dd> <pre>    c_source = ['src']
    </pre> <p>A directory which contains C source files that the rest of the build may depend on. Any &quot;.c&quot; files in the directory will be compiled to object files. The directory will be added to the search path during the compilation and linking phases of any C or XS files.</p> </dd> 
<dt>script_files</dt> 
<dd> <pre>    script_files = ['bin/foo', 'script/*']
    </pre> <p>Minilla sets install script files as &quot;['script/*', 'bin/*']&quot; by default.</p> <p>(Note. This option doesn't affect anything if you are using ModuleBuildTiny or ExtUtilsMakeMaker, for now. If you are using ModuleBuildTiny, you MUST put scripts in script/ directory.)</p> </dd> 
<dt>tap_harness_args(EXPERIMENTAL)</dt> 
<dd> <pre>    [tap_harness_args]
    jobs=19
    </pre> <p>This parameters pass to TAP::Harness when running tests. See the TAP::Harness documentation for details.</p> </dd> 
<dt>license</dt> 
<dd> <pre>    license=&quot;artistic_2&quot;
    </pre> <p>You can specify your favorite license on minil.toml. The license key is same as CPAN Meta spec 2.0. See CPAN::Meta::Spec.</p> </dd> 
<dt>badges</dt> 
<dd> <pre>    badges = ['travis-ci.com', 'travis-ci.org', 'circleci', 'appveyor', 'coveralls', 'codecov', 'gitter', 'metacpan', 'kritika', 'github-actions/$workflow_file', 'gitlab-pipeline', 'gitlab-coverage']
    </pre> <p>Embed badges image (e.g. Travis-CI) to README.md. It ought to be array and each elements must be service name. Now, supported services are 'travis-ci.com', 'travis-ci.org', 'circleci', 'appveyor', 'coveralls', 'codecov', 'gitter', 'metacpan', 'kritika' 'github-actions', 'gitlab-pipeline' and 'gitlab-coverage'.</p> <p>You can send additional parameters as required by your CI provider by including a query string along with your service name: e.g. &quot;travis?token=[YOUR_TOKEN_GOES_HERE]&amp;branch=dev&quot;</p> </dd> 
<dt>PL_files</dt> 
<dd>Specify the PL files.  <pre>    [PL_files]
    lib/Foo/Bar.pm.PL=&quot;lib/Foo/Bar.pm&quot;
    </pre> <p>This option is not supported by Minilla::ModuleMaker::ModuleBuildTiny.</p> <p>Note. MBTiny executes *.PL files by default.</p> </dd> 
<dt>build.build_class</dt> 
<dd>Specify a custom Module::Build subclass.  <pre>    [build]
    build_class = &quot;builder::MyBuilder&quot;
    </pre> </dd> 
<dt>XSUtil.needs_compiler_c99</dt> 
<dd> <pre>    [XSUtil]
    needs_compiler_c99 = 1
    </pre> <p>You can specify &quot;needs_compiler_c99&quot; parameter of Module::Build::XSUtil.</p> </dd> 
<dt>XSUtil.needs_compiler_cpp</dt> 
<dd> <pre>    [XSUtil]
    needs_compiler_cpp = 1
    </pre> <p>You can specify &quot;needs_compiler_cpp&quot; parameter of Module::Build::XSUtil.</p> </dd> 
<dt>XSUtil.generate_ppport_h</dt> 
<dd> <pre>    [XSUtil]
    generate_ppport_h = 1
    </pre> <p>You can specify &quot;generate_ppport_h&quot; parameter of Module::Build::XSUtil.</p> </dd> 
<dt>XSUtil.generate_xshelper_h</dt> 
<dd> <pre>    [XSUtil]
    generate_xshelper_h = 1
    </pre> <p>You can specify &quot;generate_xshelper_h&quot; parameter of Module::Build::XSUtil.</p> </dd> 
<dt>XSUtil.cc_warnings</dt> 
<dd> <pre>    [XSUtil]
    cc_warnings = 1
    </pre> <p>You can specify &quot;cc_warnings&quot; parameter of Module::Build::XSUtil.</p> </dd> 
<dt>FileGatherer.exclude_match</dt> 
<dd> <pre>    [FileGatherer]
    exclude_match = ['^author_tools/.*']
    </pre> <p>Nothing by default. To exclude certain files from being gathered into dist, use the &quot;exclude_match&quot; option. Files matching the patterns are not gathered.</p> </dd> 
<dt>FileGatherer.include_dotfiles</dt> 
<dd> <pre>    [FileGatherer]
    include_dotfiles = false
    </pre> <p>By default, files will not be included in dist if they begin with a dot. This goes both for files and for directories.</p> <p>In almost all cases, the default value (false) is correct.</p> </dd> 
<dt>release.pause_config</dt> 
<dd> <pre>    [release]
    pause_config = &quot;/path/to/some/.pause&quot;
    </pre> <p>By setting this value to another PAUSE configuration file (see &quot;CONFIGURATION&quot; in cpan-upload for the details), it is possible to use another PAUSE server (or anything good enough to mimick its upload process) for the release step.</p> <p>To do so, simply add a &quot;upload_uri&quot; entry in your file to the alternate PAUSE server, i.e :</p>  <pre>    upload_uri http://127.0.0.1:5000/pause/authenquery
    </pre> <p>If you instantly launch your origin upload server as DarkPAN, See OrePAN2::Server.</p> </dd> 
<dt>release.do_not_upload_to_cpan</dt> 
<dd> <pre>    [release]
    do_not_upload_to_cpan=true
    </pre> <p>This variable disables CPAN upload feature.</p> </dd> 
<dt>release.hooks</dt> 
<dd> <pre>    [release]
    hooks = [
        &quot;COMMAND1&quot;,
        &quot;COMMAND2&quot;
    ]
    </pre> <p>Commands that are specified by this option will be executed when releasing. If result of commands is not successful, it will abort.</p> </dd> 
<dt>release.branch</dt> 
<dd> <pre>    [release]
    branch = &quot;main&quot;
    </pre> <p>If this value does not match the current branch, it will abort.</p> </dd> 
<dt>unsupported.os</dt> 
<dd> <pre>    [unsupported]
    os = [
        &quot;MSWin32&quot;,
        &quot;darwin&quot;
    ]
    </pre> <p>By setting this value to add unsupported OS checks for (Build.PL|Makefile.PL).</p> </dd> 
<dt>ReleaseTest.MinimumVersion</dt> 
<dd> <pre>    [ReleaseTest]
    MinimumVersion = false
    </pre> <p>If you set this key false, Minilla will not generate 'xt/minilla/minimum_version.t'.</p> </dd> 
<dt>requires_external_bin</dt> 
<dd> <pre>    requires_external_bin=['tar']
    </pre> <p>The &quot;requires_external_bin&quot; command takes the name of a system command or program. Build fail if the command does not exist.</p> </dd> 
<dt>markdown_maker</dt> 
<dd> <pre>    markdown_maker = &quot;Pod::Markdown::Github&quot;
    </pre> <p>Use a different module to generate &quot;README.md&quot; from your pod. This module must subclass Pod::Markdown.</p> </dd> 
<dt>markdown_maker_opts</dt> 
<dd> <pre>    [markdown_maker_opts]
    local_module_re = &quot;^MyApp::&quot;
    local_module_url_prefix = &quot;https://example.org/perl/pod/&quot;
    </pre> <p>Specify arguments to pass to &quot;markdown_maker&quot;'s new() constructor.</p> </dd> 
<dt>Metadata</dt> 
<dd> <pre>    [Metadata]
    x_deprecated = 1
    </pre> <p>Add arbitrary keys to &quot;META.json&quot;/&quot;META.yml&quot;.</p> </dd> 
<dt>static_install</dt> 
<dd> <pre>    static_install = &quot;auto&quot;
    </pre> <p>If &quot;static_install = &quot;auto&quot;&quot; (or nothing is specified at all), then minil tries to detect whether distributions are ready for static install or not, and set &quot;x_static_install&quot; in META files accordingly. You can also set &quot;static_install = 0/1&quot; explicitly; then minil will respect it.</p> <p>For static install itself, please refer to &lt;https://github.com/Perl-Toolchain-Gang/cpan-static&gt;.</p> </dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>How can I manage <b>contributors</b> section?</dt> 
<dd>Minilla aggregates contributors list from &quot;git log --format=&quot;%aN &lt;%aE&gt;&quot; | sort | uniq&quot;. <p>You can merge accounts by .mailmap file. See &lt;https://www.kernel.org/pub/software/scm/git/docs/git-shortlog.html&gt;</p> </dd> 
<dt>Why don't you provide plug-in support?</dt> 
<dd>If you want a pluggable tool, it already exists: It's called Dist::Zilla :P If you like Minilla's behavior but you really want something pluggable, you can use Dist::Milla, Minilla's sister project. Dist::Milla's behavior is almost identical to that of Minilla.</dd> 
<dt>Why does minil only support git?</dt> 
<dd>I think git is a best VC for CPAN modules, for now. <p>If you want to use another version control system, you can probably use Dist::Milla.</p> </dd> 
<dt>And why...</dt> 
<dd>Yes. You can use Dist::Milla.</dd> 
<dt>Should I add (META.json|Build.PL) to repository?</dt> 
<dd>Yes. You need to add it to make your git repo installable via cpanm.</dd> 
<dt>How do I manage ppport.h?</dt> 
<dd>Is there a reason to remove ppport.h from repo?</dd> 
<dt>How can I install script files?</dt> 
<dd>Your executables must be in <i>script/</i> directory.</dd> 
<dt>How to switch from Module::Install/Module::Build/Dist::Zilla?</dt> 
<dd>You can use experimental `minil migrate` sub-command. See Minilla::CLI::Migrate for more details.</dd> 
<dt>How should I manage the files you do not want to upload to CPAN?</dt> 
<dd>Please use FileGatherer.exclude_match for ignoring files to upload tar ball. <p>You can use MANIFEST.SKIP file for ignoring files. ref. ExtUtils::Manifest.</p> </dd> 
<dt>How do I use Module::Build::Tiny with Minilla?</dt> 
<dd>Minilla supports Module::Build::Tiny and uses it as a default installer since v1.0.0. <p>If you want to migrate an existing project created before Minilla v1.0, you need to rewrite &quot;minil.toml&quot; file. You need to add the following line:</p>  <pre>    module_maker=&quot;ModuleBuildTiny&quot;
    </pre> </dd> 
<dt>How do I use Module::Build with Minilla?</dt> 
<dd>If you want to create new project with Module::Build, run the command as following.  <pre>    % minil new -p ModuleBuild My::Awesome::Module
    </pre> </dd> 
<dt>How do I use ExtUtils::MakeMaker with Minilla?</dt> 
<dd>Minilla v2.1.0+ supports EUMM(EXPERIMENTAL). <p>You need to rewrite minil.toml file and add the following line:</p>  <pre>    module_maker=&quot;ExtUtilsMakeMaker&quot;
    </pre> <p>(There is no profile, yet. Patches welcome.)</p> <p>I don't suggest to use this module... But you can use this option for maintaining primitive modules like Test::TCP.</p> </dd> 
<dt>Ho do I support Perl 5.6?</dt> 
<dd>EUMM can run on Perl 5.6. Write following statement in your minil.toml file.  <pre>    module_maker=&quot;ExtUtilsMakeMaker&quot;
    </pre> </dd>
</dl> <h2>bash/zsh completion</h2>
<p>Minilla provides bash and zsh completion files under &quot;contrib/&quot; directory.</p> <h2>AUTHORS</h2>
<p>Tokuhiro Matsuno &lt; tokuhirom@gmail.com &gt;</p>
<p>Tatsuhiko Miyagawa</p> <h2>THANKS TO</h2>
<p>RJBS, the author of Dist::Zilla. Dist::Zilla points CPAN authorizing tool.</p>  <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
