---
title: "perlimports(1)"
name: "perlimports"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlimports/"
description: "perlimports – A command line utility for cleaning up imports in your Perl code"
---

<p>perlimports – A command line utility for cleaning up imports in your Perl code</p> <h2>VERSION</h2>
<p>version 0.000060</p> <h2>SYNOPSIS</h2>
<p>Create a config file called "perlimports.toml" at the top level of your application or repository:</p><pre><code>    perlimports --create-config-file perlimports.toml</code></pre><p>You can also have a config file with a leading ".".</p><pre><code>    perlimports --create-config-file .perlimports.toml</code></pre><p>For system-wide defaults, you can create a file in $XDG_HOME. Something like:</p><pre><code>    perlimports --create-config-file ~/.config/perlimports/perlimports.toml</code></pre><p>After you have set up the config file to your liking, you can do away with most command line switches, other than "-i", "--lint" or "--read-stdin".</p><pre><code>Now, let's update a file in place. (Make sure you can revert the file if you need to, as "perlimports" will not make a backup.)
    perlimports -i foo.pl</code></pre><p>Lint a file:</p><pre><code>    perlimports --lint foo.pl</code></pre><p>In-place edits on directories:</p><pre><code>    perlimports -i lib t xt</code></pre><p>Lint directories:</p><pre><code>    perlimports --lint lib t xt</code></pre><p>In-place edits on files and directories</p><pre><code>    perlimports -i foo.pl lib t xt</code></pre><p>Run "perlimports" on a file and only print the results to STDOUT.</p><pre><code>    perlimports foo.pl</code></pre><p>If some of your imported modules are in local directories, you can give some hints as to where to find them:</p><pre><code>    perlimports -i --libs t/lib,/some/dir/lib foo.pl</code></pre><p>Redirect output to a new file:</p><pre><code>    perlimports foo.pl &gt; foo.new.pl</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides the &quot;perlimports&quot; command line interface (CLI), which automates the cleanup and maintenance of Perl &quot;use&quot; and &quot;require&quot; statements. Loosely inspired by goimports &lt;https://pkg.go.dev/golang.org/x/tools/cmd/goimports&gt;, this tool aims to be part of your linting and tidying workflow, in much the same way you might use perltidy or perlcritic.</p>
<p>For a detailed discussion of the problems this tool attempts to solve, see this &quot;Conference in the Cloud&quot; talk from June 2021: Where did that Symbol Come From? &lt;https://www.youtube.com/watch?v=fKqxdTbGxYY&gt;.</p>
<p>Slides for the above talk are also available:</p>

<pre>     curl -O https://raw.githubusercontent.com/oalders/presentations/main/slides/6-perlimports/remark.html &amp;&amp; open remark.html
</pre> <h2>MOTIVATION</h2>
<p>Many Perl modules helpfully export functions and variables by default. These provide handy shortcuts when you're writing a quick or small script, but they can quickly become a maintenance burden as code grows organically. When code increases in complexity, it leads to greater costs in terms of development time. Conversely, reducing code complexity can speed up development. This tool aims to reduce complexity to further this goal.</p>
<p>While importing symbols by default or using export tags provides a convenient shorthand for getting work done, this shorthand requires the developer to retain knowledge of these defaults and tags in order to understand the code. &quot;perlimports&quot; aims to allow you to develop your code as you see fit, while still giving you a viable option of tidying your imports automatically. In much the same way as you might use perltidy to format your code, you can now automate the process of making your imports easier to understand. Let's look at some examples.</p>
<dl> 
<dt>Where is this function defined?</dt> 
<dd>You may come across some code like this:  <pre>    use strict;
    use warnings;
    use HTTP::Request::Common;
    use LWP::UserAgent;
    my $ua = LWP::UserAgent-&gt;new;
    my $req = $ua-&gt;request( GET 'https://metacpan.org/' );
    print $req-&gt;content;
    </pre> <p>Where does &quot;GET&quot; come from? If you're not familiar with HTTP::Request::Common, you may not realize that the statement &quot;use HTTP::Request::Common&quot; has implicitly imported the functions &quot;GET&quot;, &quot;HEAD&quot;, &quot;PUT&quot;, &quot;PATCH&quot;, &quot;POST&quot; and &quot;OPTIONS&quot; into to this block of code.</p> <p>What would happen if we used &quot;perlimports&quot; to import all needed functions explicitly? It might look something like this:</p>  <pre>    use strict;
    use warnings;
    use HTTP::Request::Common qw( GET );
    use LWP::UserAgent ();
    my $ua = LWP::UserAgent-&gt;new;
    my $req = $ua-&gt;request( GET 'https://metacpan.org/' );
    print $req-&gt;content;
    </pre> <p>The code above makes it immediately obvious where &quot;GET&quot; originates, which in turn makes it easier for us to look up its documentation. It has the added bonus of also not importing &quot;HEAD&quot;, &quot;PUT&quot; or any of the other functions which HTTP::Request::Common exports by default. So, those functions cannot unwittingly be used later in the code. This makes for more understandable code for present day you, future you and any others tasked with reading your code at some future point.</p> <p>Keep in mind that this simple act can save much time for developers who are not intimately familiar with Perl and the default exports of many CPAN modules.</p> </dd> 
<dt>Are we even using all of these imports?</dt> 
<dd>Imagine the following import statement  <pre>    use HTTP::Status qw(
        is_cacheable_by_default
        is_client_error
        is_error
        is_info
        is_redirect
        is_server_error
        is_success
        status_message
    );
    </pre> <p>followed by 3,000 lines of code. How do you know if all of these functions are actually being used? Were they ever used? You can grep all of these function names manually or you can remove them by trial and error to see what breaks. This is a doable solution, but it does not scale well to scripts and modules with many imports or to large code bases with many imports. Having an unmaintained list of imports is preferable to implicit imports, but it would be helpful to automate maintaining this list.</p> <p>perlimports can, in many situations, clean up your import statements and automate this maintenance burden away. This makes it easier for you to write clean code, which is easier to understand.</p> </dd> 
<dt>Are we even using all of these modules?</dt> 
<dd>In cases where code is implicitly importing from modules or where explicit imports are not being curated, it can be hard to discover which modules are no longer being used in a script, module or even a code base. Removing unused modules from code can lead to gains in performance and decrease in consumption of resources. Removing entire modules from your code base can decrease the number of dependencies which you need to manage and decrease friction in your your deployment process. <p>&quot;perlimports&quot; can remove unused modules for you, making dependency management much easier.</p> </dd> 
<dt>Enforcing a consistent style</dt> 
<dd>Having a messy list of module imports makes your code harder to read. Imagine this:  <pre>    use Cpanel::JSON::XS;
    use Database::Migrator::Types qw( HashRef ArrayRef Object Str Bool Maybe CodeRef FileHandle RegexpRef );
    use List::AllUtils qw( uniq any );
    use LWP::UserAgent    q{};
    use Try::Tiny qw/ catch     try /;
    use WWW::Mechanize  q&lt;&gt;;
    </pre> <p>perlimports turns the above list into:</p>  <pre>    use Cpanel::JSON::XS ();
    use Database::Migrator::Types qw(
        ArrayRef
        Bool
        CodeRef
        FileHandle
        HashRef
        Maybe
        Object
        RegexpRef
        Str
    );
    use List::AllUtils qw( any uniq );
    use LWP::UserAgent ();
    use Try::Tiny qw( catch try);
    use WWW::Mechanize ();
    </pre> <p>Where possible, perlimports will enforce a consistent style of parentheses and will also sort your imports and break up long lines. As mentioned above, if some imports are no longer in use, &quot;perlimports&quot; will helpfully remove these for you.</p> </dd> 
<dt>Import tags</dt> 
<dd>Import tags may obscure where symbols are coming from. While import tags provide a useful shorthand, they can contribute to code complexity by obscuring the origin of imported symbols. Consider:  <pre>    use HTTP::Status qw(:constants :is status_message);
    </pre> <p>The above line imports the status_message() function as well *some other things* via &quot;:constants&quot; and &quot;:is&quot;. What exactly are these things? We'll need to read the documentation to know for sure.</p> <p>&quot;perlimports&quot; can audit your code and expand the line above to list the symbols which you are actually importing. So, the line above might now look something like:</p>  <pre>    use HTTP::Status qw(
        HTTP_ACCEPTED
        HTTP_BAD_REQUEST
        HTTP_CONTINUE
        HTTP_I_AM_A_TEAPOT
        HTTP_MOVED_PERMANENTLY
        HTTP_NO_CODE
        HTTP_NOT_FOUND
        HTTP_OK
        HTTP_PAYLOAD_TOO_LARGE
        HTTP_PERMANENT_REDIRECT
        HTTP_RANGE_NOT_SATISFIABLE
        HTTP_REQUEST_ENTITY_TOO_LARGE
        HTTP_REQUEST_RANGE_NOT_SATISFIABLE
        HTTP_REQUEST_URI_TOO_LARGE
        HTTP_TOO_EARLY
        HTTP_UNORDERED_COLLECTION
        HTTP_URI_TOO_LONG
        is_cacheable_by_default
        is_client_error
        is_error
        is_info
        is_redirect
        is_server_error
        is_success
        status_message
    );
    </pre> <p>This is more verbose, but grepping your code will now reveal to you where something like &quot;is_cacheable_by_default&quot; gets defined. You have increased the lines of code, but you have also reduced complexity.</p> </dd>
</dl> <h2>COMMAND LINE PARAMETERS</h2> <h3>--create-config-file</h3>
<p>Expects a path to a &quot;.toml&quot; file which does not yet exist.</p>

<pre>    --create-config-file perlimports.toml
    --create-config-file .perlimports.toml
</pre>
<p>For system-wide defaults, you can create a file in $XDG_HOME. Something like:</p>

<pre>    perlimports --create-config-file ~/.config/perlimports/perlimports.toml
</pre>
<p>All of the above are default file locations which perlimports will search, unless &quot;--config-file&quot; has been provided as an argument.</p> <h3>--config-file</h3>
<p>Path to a perlimports config file. If this parameter is not supplied, we will look for a file called &quot;perlimports.toml&quot; or &quot;.perlimports.toml&quot; in the current directory and then look for a perlimports.toml in XDG_CONFIG_HOME (usually something like &quot;$HOME/perlimports/perlimports.toml&quot;). This behaviour can be disabled via &quot;--no-config-file&quot; as described below.</p> <h3>--no-config-file</h3>
<p>Prevents perlimports from automatically using a config file which is in one of the standard locations. Use this option if you want to define all of your behaviours on the command line.</p> <h3>--filename|-f</h3>
<p>The absolute or relative path to a file (or directory) to process.</p>

<pre>    --filename path/to/file
    -f path/to/file
    -f path/to/dir
</pre>
<p>Note that if you do not provide a &quot;--filename&quot; we will fall back to checking @ARGV for any remaining args. So,</p>

<pre>    perlimports --filename path/to/file
</pre>
<p>is equivalent to</p>

<pre>    perlimports path/to/file
</pre>
<p>You may also pass multiple file and dir names.</p>

<pre>    perlimports path/to/file path/to/other/file lib t xt
</pre> <h3>--ignore-modules</h3>
<p>A comma-separated list of module names which should be ignored by this script. Any modules in this list should remain unchanged after processing.</p>

<pre>    --ignore-modules Foo,Foo::Bar
</pre> <h3>--ignore-modules-filename</h3>
<p>The absolute or relative path to a file which contains a lost of module names to ignore. (See above for behaviour). The pattern is one module name per line.</p>

<pre>    Foo
    Foo::Bar
</pre> <h3>--ignore-modules-pattern</h3>
<p>A regular expression to match module names which should be ignored by this script. Any modules matched by this regular expression remain unchanged after processing.</p>

<pre>    --ignore-modules-pattern '^(Foo|Foo::Bar)'
</pre> <h3>--ignore-modules-pattern-filename</h3>
<p>The absolute or relative path to a file which contains a list of regular expression that matches modules that should be ignored. (See above for behaviour). The pattern is one regular expression per line.</p>

<pre>    ^Foo
    ^Foo::Bar
</pre> <h3>--never-export-modules</h3>
<p>A comma-separated list of module names which should never export symbols. If these modules are found, we will ensure that they have an empty import list. So, &quot;use Foo;&quot; becomes &quot;use Foo ();&quot;.</p>

<pre>    --never-export-modules Foo,Foo::Bar
</pre> <h3>--never-export-modules-filename</h3>
<p>The absolute or relative path to a file which contains a lost of module names which should never export symbols. (See above for behaviour). The pattern is one module name per line.</p>

<pre>    Foo
    Foo::Bar
</pre> <h3>--inplace-edit|-i</h3>
<p>Edit the file in place rather than printing the result to STDOUT. Make sure you have a backup copy first.</p>

<pre>    --inplace--edit
    -i
</pre>
<p>Edit the file in place rather than printing the result to STDOUT. Make sure you have a backup copy first.</p> <h3>--json</h3>
<p>(Experimental). If enabled, linting errors will be emitted as JSON objects with one object per error. This is intended to make it easier for editors to parse line numbers and column numbers as well as the error message. This flag can only be used in tandem with &quot;--lint&quot;.</p> <h3>--lint</h3>
<p>If this argument is passed, &quot;perlimports&quot; will act as a linter, rather than a tidier. Failure (and success) messages will be reported on STDERR. Failures will also return a non-zero exit code.</p>
<p>This is still a bit experimental, so the output format and exit codes could change in a subsequent release.</p>
<p>This cannot be combined with tidying. So, passing &quot;--lint --inplace-edit&quot; will generate an error.</p> <h3>--indent</h3>
<p>Sets the indent width in spaces for qw() import lists that are split across multiple lines. Defaults to the value of perltidy's &quot;indent-columns&quot; setting (read from &quot;.perltidyrc&quot; if present), or 4 if unset.</p>

<pre>    # --indent 2
    use Foo qw(
      bar
      baz
    );
</pre> <h3>--[no-]pad-brackets</h3>
<p>When enabled, adds whitespace inside the square brackets of test builder import lists. Defaults to disabled.</p>

<pre>    # --pad-brackets
    use Test::More import =&gt; [ qw( ok ) ];
    # --no-pad-brackets
    use Test::More import =&gt; [qw( ok )];
</pre> <h3>--[no-]padding</h3>
<p>&quot;--padding&quot; is enabled by default, so you only need to pass this arg if you want to be explicit. This setting adds whitespace inside the parentheses.</p>

<pre>    # --padding
    use Foo qw( bar baz );
</pre>
<p>The &quot;--no-padding&quot; arg allows you to disable the additional padding inside parentheses.</p>

<pre>    # --no-padding
    use Foo qw(bar baz);
</pre> <h3>--[no-]tidy-whitespace</h3>
<p>&quot;--tidy-whitespace&quot; is enabled by default. This means that use statements will be updated even when the only change is in whitespace. Disabling this can help reduce the churn involved when running &quot;perlimports&quot;, especially if the codebase does not have automated tidying.</p>
<p>If you have changed from &quot;--padding&quot; to &quot;--no-padding&quot; or vice versa, you'll probably want to ensure that &quot;--tidy-whitespace&quot; has also been enabled so that you can see the whitespace changes.</p> <h3>--libs</h3>
<p>A comma separated list of module directories which are not in your @INC</p>

<pre>    --libs lib,t/lib
</pre> <h3>--[no-]preserve-duplicates</h3>
<p>When enabled, only one use statement per module will be preserved. Defaults to preserving duplicate statements.</p>
<p>For example, when enabled the following text</p>

<pre>    use Foo qw( bar );
    use Foo qw (baz );
</pre>
<p>will be converted to:</p>

<pre>    use Foo qw( bar baz );
</pre>
<p>If left disabled, the above will probably be converted to:</p>

<pre>    use Foo qw( bar baz );
    use Foo qw( bar baz );
</pre>
<p>This allows you to determine manually how you'd like to handle the imports in question. Use this setting with care.</p> <h3>--[no-]preserve-unused</h3>
<p>When enabled, unused modules will be removed. Defaults to preserving unused modules.</p>
<p>Enabling this may remove modules which are only present for the purposes of preloading or which aren't being detected for other reasons, so use this setting with care.</p> <h3>--range-begin</h3>
<p>Experimental. First line of a range to tidy or lint. The line ranges begin at 1 (not 0). This will select the appropriate range of lines from &quot;STDIN&quot;. Requires &quot;--read-stdin&quot;. Mostly useful for editors. Unless you're writing an editor plugin or extension, you can probably ignore this.</p> <h3>--range-end</h3>
<p>Experimental. Last line of a range to tidy or lint. The line ranges begin at 1 (not 0). This will select the appropriate range of lines from &quot;STDIN&quot;. Requires &quot;--read-stdin&quot;. Mostly useful for editors. Unless you're writing an editor plugin or extension, you can probably ignore this.</p> <h3>--read-stdin</h3>
<p>Read statements to process from STDIN rather than processing the entire file. This is intended for use by editors, like &quot;vim&quot;. See the &quot;INTEGRATIONS&quot; section below for more information on how to set up an integration with your editor.</p>
<p>If this option is enabled, then &quot;--inplace-edit|-i&quot; is not available.</p>

<pre>    --read-stdin
</pre> <h3>--log-level|-l</h3>
<p>Generally only useful for debugging. &quot;notice&quot; notifies about progress, like which file or snippet is currently being processed. &quot;info&quot; will generally log the errors which were swallowed as text was being processed. All levels are subject to change.</p>

<pre>    --log-level notice
    --log-level info
    -l notice
    -l info
</pre>
<p>See &lt;https://metacpan.org/pod/Log::Dispatch#LOG-LEVELS&gt; for a list of available log levels. Log output defaults to STDERR. See &quot;--log-filename&quot; if you'd rather log to a file.</p> <h3>--log-filename</h3>
<p>Name of a file to redirect logs to, rather than STDERR.</p> <h3>--help</h3>
<p>Output a concise help menu, with a summary of available parameters.</p>

<pre>    --help
</pre> <h3>--verbose-help</h3>
<p>Include the SYNOPSIS section from this page after printing the &quot;--help&quot; menu listed above.</p> <h2>ANNOTATIONS/IGNORING MODULES</h2>
<p>Aside from the documented command line switches for ignoring modules, you can add annotations in your code.</p>

<pre>    use Encode; ## no perlimports
</pre>
<p>The above will tell perlimports not to attempt a tidy of this line.</p>

<pre>    ## no perlimports
    use Encode;
    use Cpanel::JSON::XS;
    ## use perlimports
    use POSIX ();
</pre>
<p>The above will tell perlimports not to tidy the two modules contained inside of the annotations.</p>
<p>Please note that since perlimports needs to know as much as possible about what's going on in a file, the annotations don't prevent modules from being loaded. It's only a directive to leave the lines in the file unchanged after processing.</p> <h2>INTEGRATIONS</h2>
<p>You are encouraged to make this tool part of your automated tidying workflow. Some guidance on how to configure this follows.</p> <h3>VIM</h3>
<p>If you're a &quot;vim&quot; user, you can pipe your import statements to perlimports directly.</p>

<pre>    :vnoremap &lt;silent&gt; im :!perlimports --read-stdin --filename '%:p'&lt;CR&gt;
</pre>
<p>The above statement will allow you to visually select one or more lines of code and have them updated in place by &quot;perlimports&quot;. Once you have selected the code enter &quot;im&quot; to have your imports (re)formatted.</p> <h3>VIM and ALE</h3>
<p>If you use ALE with vim, you can add something like this to your &quot;vim&quot; configuration. Note that this function will save your buffer before running &quot;perlimports&quot;.</p>

<pre>    function! Perlimports(buffer) abort
      write
      return {
      \   'command': 'perlimports --read-stdin -f %s'
      \}
    endfunction
    let ale_fixers.perl = ['perlimports', 'perltidy']
    execute ale#fix#registry#Add('perlimports', 'Perlimports', ['perl'], 'Tidy Perl imports')
</pre> <h3>Emacs and Flycheck</h3>
<p>Flycheck &lt;https://www.flycheck.org/&gt; 35 and newer will suggest changes from &quot;perlimports&quot; automatically if it finds that it is installed.</p> <h3>precious</h3>
<p>If you're a &lt;https://github.com/houseabsolute/precious&gt; user, your configuration might look something like this:</p>

<pre>    exclude = [
        # Used by Dist::Zilla
        &quot;.build&quot;,
        &quot;App-perlimports-*&quot;,
        &quot;blib&quot;,
        &quot;inc&quot;,
        &quot;test-data&quot;,
        # All of these are generated by Dist::Zilla
        &quot;t/00-*&quot;,
        &quot;t/author-*&quot;,
        &quot;t/release-*&quot;,
        &quot;xt/author&quot;,
        &quot;xt/release&quot;,
    ]
    [commands.perlimports]
    type = &quot;both&quot;
    include = [ &quot;**/*.{pl,pm,t,psgi}&quot; ]
    cmd = [ &quot;perlimports&quot; ]
    lint_flags = [ &quot;--lint&quot;]
    tidy_flags = [ &quot;-i&quot;]
    ok_exit_codes = 0
    expect_stderr = true
    [commands.perltidy]
    type = &quot;both&quot;
    include = [ &quot;**/*.{pl,pm,t,psgi}&quot; ]
    cmd = [ &quot;perltidy&quot;, &quot;--profile=$PRECIOUS_ROOT/perltidyrc&quot; ]
    lint_flags = [ &quot;--assert-tidy&quot;, &quot;--no-standard-output&quot;, &quot;--outfile=/dev/null&quot; ]
    tidy_flags = [ &quot;--backup-and-modify-in-place&quot;, &quot;--backup-file-extension=/&quot; ]
    ok_exit_codes = 0
    lint_failure_exit_codes = 2
    expect_stderr = true
</pre>
<p>Note that &lt;https://github.com/houseabsolute/precious&gt; runs plugins in order, so we've placed a perltidy config after perlimports. This is handy because perlimports could introduce changes which will later be reverted by perltidy. By running them sequentially we can avoid false positives which might be generated by perlimports changing an include which perltidy might revert.</p>
<p>For an up to date example, see the config file which this repository uses: &lt;https://github.com/oalders/App-perlimports/blob/main/precious.toml&gt;</p> <h3>Code::TidyAll</h3>
<p>If you're a Code::TidyAll user, you can configure &quot;perlimports&quot; as a GenericTransformer. Your configuration might look something like this:</p>

<pre>    [GenericTransformer perlimports]
    select = **/*.{pl,pm,t,psgi}
    ignore = .build/**/*
    ignore = App-perlimports-*/**/*
    ignore = blib/**/*
    ignore = fatlib/**/*
    ignore = inc/**/*
    ignore = t/00-*
    ignore = t/author-*
    ignore = t/release-*
    ignore = t/zzz-*
    ignore = test-data/**/*
    ignore = xt/**/*
    ignore = xt/author/{pod-coverage,pod-spell,tidyall}.t
    argv = --libs lib,t/lib --no-preserve-duplicates --no-preserve-unused --log-filename /tmp/perlimports.txt --log-level debug
    cmd = perlimports
    file_flag = -f
    ok_exit_codes = 0
    weight = 1
</pre>
<p>Note that in this case we've set the lowest possible weight. This is because we want &quot;perlimports&quot; to run before any other plugin which may transform the file. For example, you'll want perltidy to run after &quot;perlimports&quot; to avoid having to re-tidy files after your use statements have been rewritten.</p>
<p>If you want to use &quot;tidyall&quot; to run just &quot;perlimports&quot; you'll need to do something like:</p>

<pre>    tidyall --plugin &quot;GenericTransformer perlimports&quot; -a
</pre>
<p>For an up to date example, see the config file which this repository uses: &lt;https://github.com/oalders/App-perlimports/blob/main/tidyall.ini&gt;</p> <h2>RECIPES</h2>
<p>Included are some examples to use if you want to employ your own file finding logic or prefer not to use config files. If this does not apply to you, you can safely skip this section.</p>
<p>Running perlimports on test files</p>

<pre>    find t -type f |              \
      grep .t$ |                  \
      xargs perlimports           \
      --libs lib,t/lib            \
      --ignore-modules Test::More \
      --no-preserve-unused        \
      --no-preserve-duplicates    \
      --log-level debug           \
      -i
</pre>
<p>The above command:</p>
<ul> <li>finds all test files in &quot;./t&quot;</li> <li>pipes them to &quot;perlimports&quot;</li> <li>adds &quot;lib&quot; and &quot;t/lib&quot; to @INC</li> <li>ignores the Test::More module</li> <li>removes unused modules</li> <li>removes duplicated use statements</li> <li>displays debugging info</li> <li>edits files in place (&quot;-i&quot;)</li>
</ul>
<p>Users of ack can make this a touch simpler:</p>

<pre>      ack -f --perltest           \
      xargs perlimports           \
      --libs lib,t/lib            \
      --ignore-modules Test::More \
      --no-preserve-unused        \
      --no-preserve-duplicates    \
      --log-level debug           \
      -i
</pre>
<p>Running perlimports on modules:</p>

<pre>    find lib -type f |         \
      grep .pm$ |              \
      xargs perlimports        \
      --libs lib               \
      --no-preserve-unused     \
      --no-preserve-duplicates \
      -i
</pre>
<p>The above command:</p>
<ul> <li>finds all .pm files in &quot;./lib&quot;</li> <li>pipes them to &quot;perlimports&quot;</li> <li>adds &quot;lib&quot; to @INC</li> <li>removes unused modules</li> <li>removes duplicated use statements</li> <li>edits files in place (&quot;-i&quot;)</li>
</ul>
<p>We can also make this slightly shorter by using ack:</p>

<pre>      ack -f --perl lib        \
      xargs perlimports        \
      --libs lib               \
      --no-preserve-unused     \
      --no-preserve-duplicates \
      -i
</pre> <h2>CAVEATS</h2>
<p>There are lots of shenanigans that Perl modules can get up to. This code will not find exports for all of those cases, but it should only attempt to rewrite imports which it knows how to handle. Please file a bug report in all other cases.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::TooMuchCode::ProhibitUnusedImport, Perl::Critic::Policy::TooMuchCode::ProhibitUnusedInclude and Perl::Critic::Policy::TooMuchCode::ProhibitUnusedConstant</p> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
