---
title: "tidyall(1)"
name: "tidyall"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tidyall/"
description: "tidyall – Your all-in-one code tidier and validator"
---

<p>tidyall – Your all-in-one code tidier and validator</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a tidyall.ini or .tidyallrc at the top of your project
    #
    [PerlTidy]
    select = **/*.{pl,pm,t}
    argv = -noll -it=2
    [PerlCritic]
    select = lib/**/*.pm
    ignore = lib/UtterHack.pm
    argv = -severity 3
    # Process all files in the current project,
    # look upwards from cwd for conf file
    #
    % tidyall -a
    # Process one or more specific files,
    # look upwards from the first file for conf file
    #
    % tidyall file [file...]
    # Process a directory recursively
    #
    % tidyall -r dir</code></pre><h2>DESCRIPTION</h2>
<p>There are a lot of great code tidiers and validators out there. &quot;tidyall&quot; makes them available from a single unified interface.</p>
<p>You can run &quot;tidyall&quot; on a single file or on an entire project hierarchy, and configure which tidiers/validators are applied to which files. &quot;tidyall&quot; will back up files beforehand, and for efficiency will only consider files that have changed since they were last processed.</p> <h3>What's a tidier? What's a validator?</h3>
<p>A <i>tidier</i> transforms a file so as to improve its appearance without changing its semantics. Examples include perltidy, podtidy and js-beautify &lt;https://npmjs.org/package/js-beautify&gt;.</p>
<p>A <i>validator</i> analyzes a file for some definition of correctness. Examples include perlcritic, podchecker and jshint &lt;http://www.jshint.com/&gt;.</p>
<p>Many tidiers are also validators, e.g. &quot;perltidy&quot; will throw an error on badly formed Perl.</p>
<p>To use a tidier or validator with &quot;tidyall&quot; it must have a corresponding plugin class, usually under the prefix &quot;Code::TidyAll::Plugin::&quot;. This distribution comes with plugins for:</p>
<ul> <li>Perl: perlcritic, perltidy, perltidy-sweet</li> <li>Pod: podchecker, podspell, podtidy</li> <li>Mason: masontidy</li> <li>JavaScript: js-beautify, jshint, jslint</li> <li>JSON: JSON</li> <li>CSS: cssunminifier</li> <li>PHP: phpcs</li> <li>Misc: Code::TidyAll::Plugin::SortLines</li>
</ul>
<p>See Code::TidyAll::Plugin for information about creating your own plugin.</p> <h2>USING TIDYALL</h2>
<p>&quot;tidyall&quot; works on a project basis, where a project is just a directory hierarchy of files. svn or git working directories are typical examples of projects.</p>
<p>The top of the project is called the <i>root directory</i>. In the root directory you'll need a config file named &quot;tidyall.ini&quot; or &quot;.tidyallrc&quot;; it defines how various tidiers and validators will be applied to the files in your project.</p>
<p>&quot;tidyall&quot; will find your root directory and config file automatically depending on how you call it:</p>
<dl> 
<dt>&quot;tidyall file [file...]&quot;</dt> 
<dd>&quot;tidyall&quot; will search upwards from the first file for the conf file.</dd> 
<dt>&quot;tidyall -p/--pipe file&quot;</dt> 
<dd>&quot;tidyall&quot; will search upwards from the specified file for the conf file.</dd> 
<dt>&quot;tidyall -a/--all&quot; or &quot;tidyall -s/--svn&quot; or &quot;tidyall -g/--git&quot;</dt> 
<dd>&quot;tidyall&quot; will search upwards from the current working directory for the conf file.</dd> 
<dt>&quot;tidyall -a --root-dir dir&quot;</dt> 
<dd>&quot;tidyall&quot; will expect to find the conf file in the specified root directory.</dd>
</dl>
<p>You can also pass --conf-name to change the name that is searched for, or --conf-file to specify an explicit path.</p> <h2>CONFIGURATION</h2>
<p>The config file (&quot;tidyall.ini&quot; or &quot;.tidyallrc&quot;) is in Config::INI format. Here's a sample:</p>

<pre>    ignore = **/*.bak
    [PerlTidy]
    select = **/*.{pl,pm,t}
    argv = -noll -it=2
    [PerlCritic]
    select = lib/**/*.pm
    ignore = lib/UtterHack.pm lib/OneTime/*.pm
    argv = -severity 3
    [PodTidy]
    select = lib/**/*.{pm,pod}
</pre>
<p>In order, the four sections declare:</p>
<ul> <li>Always ignore &quot;*.bak&quot; files.</li> <li>Apply &quot;PerlTidy&quot; with settings &quot;-noll -it=2&quot; to all *.pl, *.pm, and *.t files.</li> <li>Apply &quot;PerlCritic&quot; with severity 3 to all Perl modules somewhere underneath &quot;lib/&quot;, except for &quot;lib/UtterHack.pm&quot;.</li> <li>Apply &quot;PodTidy&quot; with default settings to all *.pm and *.pod files underneath &quot;lib/&quot;.</li>
</ul> <h3>Standard configuration elements</h3>
<dl> 
<dt>[class] or [class description]</dt> 
<dd>The header of each section refers to a tidyall <i>plugin</i>. The name is automatically prefixed with &quot;Code::TidyAll::Plugin::&quot; unless it begins with a '+', e.g.  <pre>    ; Uses plugin Code::TidyAll::Plugin::PerlTidy
    ;
    [PerlTidy]
    ; Uses plugin My::TidyAll::Plugin
    ;
    [+My::TidyAll::Plugin]
    </pre> <p>You can also include an optional description after the class. The description will be ignored and only the first word will be used for the plugin. This allows you to a list a plugin more than once, with different configuration each time. For example, two different &quot;PerlCritic&quot; configurations:</p>  <pre>    ; Be brutal on libraries
    ;
    [PerlCritic strict]
    select = lib/**/*.pm
    argv = --brutal
    ; but gentle on scripts
    ;
    [PerlCritic lenient]
    select = bin/**/*.pl
    argv = --gentle
    </pre> <p>Warning: If you simply list the same plugin twice with no description (or the same description), one of them will be silently ignored.</p> </dd> 
<dt>select</dt> 
<dd>One or more File::Zglob patterns, separated by whitespace or on multiple lines, indicating which files to select. At least one is required. e.g.  <pre>    ; All .t and .pl somewhere under bin and t;
    ; plus all .pm files directly under lib/Foo and lib/Bar
    ;
    select = {bin,t}/**/*.p[lm]
    select = lib/{Foo,Bar}/*.pm
    ; All .txt files anywhere in the project
    ;
    select = **/*.txt
    </pre> <p>The pattern is relative to the root directory and should have no leading slash. All standard glob characters (&quot;*&quot;, &quot;?&quot;, &quot;[]&quot;, &quot;{}&quot;) will work; in addition, &quot;**&quot; can be used to represent zero or more directories. See File::Zglob documentation for more details.</p> </dd> 
<dt>ignore</dt> 
<dd>One or more File::Zglob patterns, separated by whitespace or on multiple lines, indicating which files to ignore. This is optional and overrides &quot;select&quot;. e.g.  <pre>    ; All .pl files anywhere under bin, except bin/awful.pl or anywhere
    ; under bin/tmp
    ;
    select = bin/**/*.pl
    ignore = bin/awful.pl bin/tmp/**/*.pl
    </pre> <p>Ignore patterns can also specified at the beginning of the file before any plugin section was started, thus making them global. These ignores will be applied for all plugins.</p> </dd> 
<dt>shebang</dt> 
<dd>One or more words on multiple lines, indicating which shebang lines to accept. This is optional and further filters &quot;select&quot;. e.g.  <pre>    ; All files with no extension anywhere under bin that include a &quot;perl&quot; or
    ; &quot;perl5&quot; shebang line.
    select = bin/**/*
    ignore = bin/**/*.*
    shebang = perl
    shebang = perl5
    </pre> </dd> 
<dt>only_modes</dt> 
<dd>A list of modes, separated by whitespace. e.g.  <pre>    only_modes = test cli
    </pre> <p>The plugin will <i>only</i> run if one of these modes is passed to &quot;tidyall&quot; via &quot;-m&quot; or &quot;--mode&quot;.</p> </dd> 
<dt>except_modes</dt> 
<dd>A list of modes, separated by whitespace. e.g.  <pre>    except_modes = commit editor
    </pre> <p>The plugin will <i>not</i> run if one of these modes is passed to &quot;tidyall&quot; via &quot;-m&quot; or &quot;--mode&quot;.</p> </dd> 
<dt>argv</dt> 
<dd>Many plugins (such as perltidy, perlcritic and podtidy) take this option, which specifies arguments to pass to the underlying command-line utility.</dd> 
<dt>weight</dt> 
<dd>This is an integer that is used to sort plugins. By default, tidier plugins run first, then validator plugins, with each group sorted alphabetically.</dd>
</dl> <h2>PLUGIN ORDER AND ATOMICITY</h2>
<p>If multiple plugins match a file, tidiers are applied before validators so that validators are checking the final result. Within those two groups, the plugins are applied in alphabetical order by plugin name/description.</p>
<p>You can also explicitly set the weight of each plugin. By default, tidiers have a weight of 50 and validators have a weight of 60. You can set the weight to any integer to influence when the plugin runs.</p>
<p>The application of multiple plugins is all-or-nothing. If an error occurs during the application of any plugin, the file is not modified at all.</p> <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt>-a, --all</dt> 
<dd>Process all files. Does a recursive search for all files in the project hierarchy, starting at the root, and processes any file that matches at least one plugin in the configuration.</dd> 
<dt>-i, --ignore</dt> 
<dd>Ignore matching files. This uses zglob syntax. You can pass this option more than once.</dd> 
<dt>-g, --git</dt> 
<dd>Process all added or modified files in the current git working directory.</dd> 
<dt>-l, --list</dt> 
<dd>List each file along with the list of plugins it matches (files without any matches are skipped). Does not actually process any files and does not care whether files are cached. Generally used with -a, -g, or -s. e.g.  <pre>    % tidyall -a -l
    lib/CHI.pm (PerlCritic, PerlTidy, PodTidy)
    lib/CHI/Benchmarks.pod (PodTidy)
    lib/CHI/CacheObject.pm (PerlCritic, PerlTidy, PodTidy)
    </pre> </dd> 
<dt>-m, --mode</dt> 
<dd>Optional mode that can affect which plugins run. Defaults to &quot;cli&quot;. See &quot;MODES&quot;.</dd> 
<dt>-p path, --pipe path</dt> 
<dd>Read content from STDIN and write the resulting content to STDOUT. If successful, tidyall exits with status 0. If an error occurs, tidyall outputs the error message to STDERR, <i>mirrors the input content</i> to STDOUT with no changes, and exits with status 1. The mirroring means that you can safely pipe to your destination regardless of whether an error occurs. <p>When specifying this option you must specify exactly one filename, relative or absolute, which will be used to determine which plugins to apply and also where the root directory and configuration file are. The file will not actually be read and does need even need to exist.</p> <p>This option implies --no-backups and --no-cache (since there's no actual file) and --quiet (since we don't want to mix extraneous output with the tidied result).</p>  <pre>    # Read from STDIN and write to STDOUT, with appropriate plugins
    # for some/path.pl (which need not exist)
    #
    % tidyall --pipe some/path.pl
    </pre> </dd> 
<dt>-r, --recursive</dt> 
<dd>Recursively enter any directories listed on the command-line and process all the files within. By default, directories encountered on the command-line will generate a warning.</dd> 
<dt>-j, --jobs</dt> 
<dd>Specify how many jobs should run in parallel. By default, we only run 1, but if you have multiple cores this should cause tidyall to run faster, especially on larger code bases.</dd> 
<dt>-s, --svn</dt> 
<dd>Process all added or modified files in the current svn working directory.</dd> 
<dt>-q, --quiet</dt> 
<dd>Suppress output except for errors.</dd> 
<dt>-v, --verbose</dt> 
<dd>Show extra output.</dd> 
<dt>-I <i>path1,path2,...</i></dt> 
<dd>Add one or more library paths to @INC, like Perl's -I. Useful if --tidyall-class or plugins are in an alternate lib directory.</dd> 
<dt>--backup-ttl <i>duration</i></dt> 
<dd>Amount of time before backup files can be purged. Can be a number of seconds or any string recognized by Time::Duration::Parse, e.g. &quot;4h&quot; or &quot;1day&quot;. Defaults to &quot;1h&quot;.</dd> 
<dt>--check-only</dt> 
<dd>Instead of actually tidying files, check if each file is tidied (i.e. if its tidied version is equal to its current version) and consider it an error if not. This is used by Test::Code::TidyAll and the svn and git pre-commit hooks, for example, to enforce that you've tidied your files.</dd> 
<dt>--plugins <i>name</i></dt> 
<dd>Only run the specified plugins. The name should match the name given in the config file exactly, including a leading &quot;+&quot; if one exists. <p>This overrides the &quot;--mode&quot; option.</p> <p>Note that plugins will still only run on files which match their &quot;select&quot; and &quot;ignore&quot; configuration.</p> </dd> 
<dt>--conf-file <i>path</i></dt> 
<dd>Specify relative or absolute path to conf file, instead of searching for it in the usual way.</dd> 
<dt>--conf-name <i>name</i></dt> 
<dd>Specify a conf file name to search for instead of the defaults (&quot;tidyall.ini&quot; / &quot;.tidyallrc&quot;).</dd> 
<dt>--data-dir <i>path</i></dt> 
<dd>Contains data like backups and cache. Defaults to root_dir/.tidyall.d</dd> 
<dt>--iterations <i>count</i></dt> 
<dd>Run each tidier transform <i>count</i> times. Default is 1. <p>In some cases (hopefully rare) the output from a tidier can be different if it is applied multiple times. You may want to perform multiple iterations to make sure the content &quot;settles&quot; into its final tidied form -- especially if the tidiness is being enforced with a version-control hook or a test. Of course, performance will suffer a little. You should rarely need to set this higher than 2.</p> <p>This only affects tidiers, not validators; e.g. perlcritic and jshint would still only be run once.</p> </dd> 
<dt>--no-backups</dt> 
<dd>Don't backup files before processing.</dd> 
<dt>--no-cache</dt> 
<dd>Don't cache last processed times; process all files every time. See also &quot;--refresh-cache&quot;.</dd> 
<dt>--no-cleanup</dt> 
<dd>Don't clean up temporary files.</dd> 
<dt>--output-suffix <i>suffix</i></dt> 
<dd>Suffix to add to a filename before outputting the modified version, e.g. &quot;.tdy&quot;. Default is none, which means overwrite the file.</dd> 
<dt>--refresh-cache</dt> 
<dd>Erase any existing cache info before processing each file, then write new cache info. See also &quot;--no-cache&quot;.</dd> 
<dt>--root-dir</dt> 
<dd>Specify root directory explicitly. Usually this is inferred from the specified files or the current working directory.</dd> 
<dt>--tidyall-class <i>class</i></dt> 
<dd>Subclass to use instead of &quot;Code::TidyAll&quot;.</dd> 
<dt>--version</dt> 
<dd>Show the version of Code::TidyAll that this script invokes.</dd> 
<dt>-h, --help</dt> 
<dd>Print help message</dd>
</dl> <h3>Specifying options in configuration</h3>
<p>Almost any command-line option can be specified at the top of the config file, above the plugin sections. Replace dashes with underscores. e.g.</p>

<pre>    backup_ttl = 4h
    iterations = 2
    tidyall_class = My::Code::TidyAll
    [PerlTidy]
    select = **/*.{pl,pm,t}
    argv = -noll -it=2
    ...
</pre>
<p>If an option is passed in both places, the command-line takes precedence.</p>
<p><i>inc</i></p>
<p>You can specify &quot;inc&quot; as a global configuration option outside of any plugin's section. You can specify this more than once to include multiple directories. Any directories you list here will be <i>prepended</i> to @INC before loading plugins or a &quot;tidyall_class&quot;</p> <h2>EXIT STATUS</h2>
<p>&quot;tidyall&quot; will exit with status 1 if any errors occurred while processing files, and 0 otherwise.</p> <h2>MODES</h2>
<p>You can use tidyall in a number of different contexts, and you may not want to run all plugins in all of them.</p>
<p>You can pass a mode to tidyall via &quot;-m&quot; or &quot;--mode&quot;, and then specify that certain plugins should only be run in certain modes (via &quot;only_modes&quot;) or should be run in all but certain modes (via &quot;except_modes&quot;).</p>
<p>Examples of modes:</p>
<ul> <li>&quot;cli&quot; - when invoking tidyall explicitly from the command-line with no mode specified</li> <li>&quot;editor&quot; - when invoking from an editor</li> <li>&quot;commit&quot; - when using a commit hook like Code::TidyAll::SVN::Precommit or Code::TidyAll::Git::Precommit</li> <li>&quot;test&quot; - when using Test::Code::TidyAll</li>
</ul>
<p>Now since perlcritic is a bit time-consuming, you might only want to run it during tests and explicit command-line invocation:</p>

<pre>    [PerlCritic]
    select = lib/**/*.pm
    only_modes = test cli
    ...
</pre>
<p>Or you could specify that it be run in all modes <i>except</i> the editor:</p>

<pre>    [PerlCritic]
    select = lib/**/*.pm
    except_modes = editor
    ...
</pre>
<p>If you specify neither &quot;only_modes&quot; nor &quot;except_modes&quot; for a plugin, then it will always run.</p> <h2>LAST-PROCESSED CACHE</h2>
<p>&quot;tidyall&quot; keeps track of each file's signature after it was last processed. On subsequent runs, it will only process a file if its signature has changed. The cache is kept in files under the data dir.</p>
<p>You can force a refresh of the cache with &quot;--refresh-cache&quot;, or turn off the behavior entirely with &quot;--no-cache&quot;.</p> <h2>BACKUPS</h2>
<p>&quot;tidyall&quot; will backup each file before modifying it. The timestamped backups are kept in a separate directory hierarchy under the data dir.</p>
<p>Old backup files will be purged automatically as part of occasional &quot;tidyall&quot; runs. The duration specified in &quot;--backup-ttl&quot; indicates both the minimum amount of time backups should be kept, and the frequency that purges should be run. It may be specified as &quot;30m&quot; or &quot;4 hours&quot; or any string acceptable to Time::Duration::Parse. It defaults to &quot;1h&quot; (1 hour).</p>
<p>You can turn off backups with &quot;--no-backups&quot;.</p> <h2>&quot;MISSING&quot; PREREQS</h2>
<p>The &quot;Code::TidyAll&quot; distribution intentionally does not depend on the prereqs needed for each plugin. This means that if you want to use the perltidy, you must install the Perl::Tidy module manually.</p> <h2>RELATED TOOLS</h2>
<ul> <li>etc/editors/tidyall.el &lt;https://raw.github.com/autarch-code/perl-code-tidyall/master/etc/editors/tidyall.el&gt; and etc/editors/tidyall.vim &lt;https://raw.github.com/autarch-code/perl-code-tidyall/master/etc/editors/tidyall.vim&gt; in this distribution contains Emacs and Vim commands for running &quot;tidyall&quot; on the current buffer. You can assign this to the keystroke of your choice (e.g. ctrl-t or ,t).</li> <li>Code::TidyAll::SVN::Precommit implements a subversion pre-commit hook that checks if all files are tidied and valid according to &quot;tidyall&quot;, and rejects the commit if not.</li> <li>Code::TidyAll::Git::Precommit and Code::TidyAll::Git::Prereceive implement git pre-commit and pre-receive hooks, respectively, that check if all files are tidied and valid according to &quot;tidyall&quot;.</li> <li>Test::Code::TidyAll is a testing library to check that all the files in your project are in a tidied and valid state.</li>
</ul> <h2>KNOWN BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Does not yet work on Windows</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonathan Swartz</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Jeff Thalhammer for helping me refine this API. Thanks to Jeff for perlcritic, Steve Hancock for perltidy, and all the other authors of great open source tidiers and validators.</p>
