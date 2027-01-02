---
title: "Git::Repository::Tutorial(3)"
name: "git-repository-tutorial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-tutorial/"
description: "Git::Repository::Tutorial – Control git from Perl using Git::Repository"
---

<p>Git::Repository::Tutorial – Control git from Perl using Git::Repository</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Repository;
    # do cool stuff with Git, using the following advice</code></pre><h2>HOW-TO</h2>
<p>A Git::Repository object represents an actual Git repository, against which you can <i>run</i> commands.</p> <h3>Obtain a Git::Repository object from an existing repository</h3>
<p>If your script is expected to run against a repository in the current directory (like most Git commands), let Git::Repository handle the magic:</p>

<pre>    $r = Git::Repository-&gt;new();
</pre>
<p>If the repository has a working copy (work tree):</p>

<pre>    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
</pre>
<p>In this case, the git dir is computed as the output of &quot;git rev-parse --git-dir&quot;, and the the work tree is normalized using &quot;git rev-parse --show-cdup&quot;. To force the use of a different work tree, set the &quot;GIT_WORK_TREE&quot; environment variable in the option hash.</p>
<p>If the repository is a bare repository, or you prefer to provide the location of the <i>.git</i> directory:</p>

<pre>    $r = Git::Repository-&gt;new( git_dir =&gt; $gitdir );
</pre>
<p>If the work tree and the git directory are in unrelated locations, you can also provide both:</p>

<pre>    $r = Git::Repository-&gt;new( work_tree =&gt; $dir, git_dir =&gt; $gitdir );
</pre>
<p>The constructor also accepts an option hash. The various options are detailed in the manual page for Git::Repository::Command.</p> <h3>Run any git command</h3>
<p>Git commands can be run against an existing Git::Repository object, or against the class itself (in which case, git will try to deduce its context from the current directory and the environment).</p>
<p>The pattern for running commands is always the same:</p>

<pre>    $r-&gt;run( $command =&gt; @arguments, \%options );
</pre>
<p>The $command and @arguments are identical to those you'd pass to the &quot;git&quot; command-line tool. The options hash contains options, as described in the manual page for Git::Repository::Command.</p> <h3>Create a new repository</h3>
<p>Sometime, you'll need to create the Git repository from scratch:</p>

<pre>    # git version 1.6.5 and above
    Git::Repository-&gt;run( init =&gt; $dir );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
</pre>
<p>Any git older than 1.6.5 requires the command to be run in the work tree, so we use the &quot;cwd&quot; option:</p>

<pre>    # git version 1.5.0.rc1 and above
    Git::Repository-&gt;run( init =&gt; { cwd =&gt; $dir } );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
    # older git versions
    Git::Repository-&gt;run( 'init-db' =&gt; { cwd =&gt; $dir } );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
</pre>
<p>Note that the old create() method is obsolete (as of Git::Repository 1.18, from April 16, 2011) and has been removed (as of Git::Repository 1.301, January 21, 2013).</p> <h3>Clone a repository</h3>
<p>Cloning works the same way:</p>

<pre>    Git::Repository-&gt;run( clone =&gt; $url =&gt; $dir );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
</pre> <h3>Run a simple command</h3>
<p>When you don't really care about the output of the command, just call it:</p>

<pre>    $r-&gt;run( add =&gt; '.' );
    $r-&gt;run( commit =&gt; '-m', 'my commit message' );
</pre>
<p>In case of an error or warning, Git::Repository will croak() or carp() appropriately.</p> <h3>Properly quote options</h3>
<p>It's common to work out the proper string of Git commands needed to achieve your goal in the shell, before actually turning them into calls to &quot;Git::Repository-&gt;run&quot;.</p>
<p>Some options might require quoting, to properly get the arguments to Git through the shell:</p>

<pre>    # shell
    $ git log --since='Fri Jul 26 19:34:15 2013 +0200' --grep='report ticket'
</pre>
<p>Such quoting is of course not needed with Git::Repository:</p>

<pre>    $since = 'Fri Jul 26 19:34:15 2013 +0200';
    $grep  = 'report ticket';
    my $cmd = $r-&gt;command( log =&gt; &quot;--since=$since&quot;, &quot;--grep=$grep&quot; );
</pre> <h3>Be careful with spaces in options</h3>
<p>For the same reasons as above (individual arguments to &quot;run&quot; or &quot;command&quot; are turned into individual &quot;argv&quot; elements for <b>git</b>, whitespace included), some command-line usages of <b>git</b> need to be slightly reformatted to make them suitable for run().</p>
<p>For example, these two commands have the same effect when run from the shell:</p>

<pre>        shell&gt; git checkout -b sometopic
        shell&gt; git checkout -bsometopic
</pre>
<p>In the first case, <b>git</b> receives three arguments in &quot;argv&quot;: &quot;checkout&quot;, &quot;-b&quot; and &quot;sometopic&quot;. In the second case, it receives two arguments: &quot;checkout&quot; and &quot;-bsometopic&quot;, and then <b>git</b> recognizes the beginning of the <i>-b</i> option and splits &quot;sometopic&quot; out of the second argument.</p>
<p>So, in a call such as:</p>

<pre>    $command = $repo-&gt;run( checkout =&gt; &quot;-b$branch_name&quot;, { quiet =&gt; 0 } );
</pre>
<p>If $branch_name contains an initial space character, the call will be equivalent the following shell command:</p>

<pre>        shell&gt; git checkout -b\ sometopic
</pre>
<p>and <b>git</b> will receive two arguments: &quot;checkout&quot; and &quot;-b sometopic&quot;, from which it will split out &quot; sometopic&quot; (note the initial space).</p>
<p>The space after <i>-b</i> must be removed, as otherwise the code attempts to create a branch called &quot; sometopic&quot;, which git rejects.</p> <h3>Silence warnings for some Git commands</h3>
<p>Some Git porcelain commands provide additional information on &quot;STDERR&quot;. One typical example is &quot;git checkout&quot;:</p>

<pre>    $ git checkout mybranch
    Switched to branch 'mybranch'
</pre>
<p>The run() method of Git::Repository treats all output on &quot;STDERR&quot; as a warning. Therefore, the following code:</p>

<pre>    $r-&gt;run( checkout =&gt; 'mybranch' );
</pre>
<p>will output a warning like this one:</p>

<pre>    Switched to branch 'mybranch' at myscript.pl line 10.
</pre>
<p>In such a case, you can use the &quot;quiet&quot; option to silence the warning for a single command:</p>

<pre>    $r-&gt;run( checkout =&gt; 'mybranch', { quiet =&gt; 1 } );
</pre>
<p>To silence <i>all</i> warnings, you can pass the &quot;quiet&quot; option during the creation of the original repository object:</p>

<pre>    my $r = Git::Repository-&gt;new( { quiet =&gt; 1 } );
</pre>
<p>This is not recommended, as it might hide important information from you.</p> <h3>Process normal and error output</h3>
<p>The run() command doesn't capture &quot;STDERR&quot;: it only warns (or dies) if something was printed on it. To be able to actually capture error output, command() must be used.</p>

<pre>    my $cmd = $r-&gt;command( @cmd );
    my @errput = $cmd-&gt;stderr-&gt;getlines();
    $cmd-&gt;close;
</pre>
<p>run() also captures all output at once, which can lead to unnecessary memory consumption when capturing the output of some really verbose commands.</p>

<pre>    my $cmd = $r-&gt;command( log =&gt; '--pretty=oneline', '--all' );
    my $log = $cmd-&gt;stdout;
    while (&lt;$log&gt;) {
        ...;
    }
    $cmd-&gt;close;
</pre>
<p>Of course, as soon as one starts reading and writing to an external process' communication handles, a risk of blocking exists. <i>Caveat emptor</i>.</p> <h3>Provide input on standard input</h3>
<p>Use the &quot;input&quot; option:</p>

<pre>    my $commit = $r-&gt;run( 'commit-tree', $tree, '-p', $parent,
        { input =&gt; $message } );
</pre> <h3>Change the environment of a command</h3>
<p>Use the &quot;env&quot; option:</p>

<pre>    $r-&gt;run(
        'commit', '-m', 'log message',
        {   env =&gt; {
                GIT_COMMITTER_NAME  =&gt; 'Git::Repository',
                GIT_COMMITTER_EMAIL =&gt; 'book@cpan.org',
            },
        },
    );
</pre>
<p>Note that Git::Repository::Command does small changes to the environment a command before running it. Specifically, it:</p>
<ul> <li>deletes &quot;GIT_DIR&quot; and &quot;GIT_WORK_TREE&quot;, and sets them to the corresponding values from the current Git::Repository object</li> <li>deletes &quot;TERM&quot;</li> <li>replaces &quot;PATH&quot; with the value of the &quot;env-&gt;{PATH}&quot; option</li>
</ul>
<p>The easiest way to preserve en environment variable is to pass it with the &quot;env&quot; option, for example:</p>

<pre>    $r-&gt;run( qw( config --get-colorbool githooks.color true ),
        { env =&gt; { TERM =&gt; $ENV{TERM} } } );
</pre>
<p>See Git::Repository::Command and System::Command for other available options.</p> <h3>Ignore the system and global configuration files</h3>
<p>Git has three levels of configuration files that can change the output of porcelain commands: system (<i>$(prefix)/etc/gitconfig</i>), global (<i>$HOME</i><i>/.gitconfig</i> and <i></i><i>$XDG_CONFIG_HOME</i><i>/git/config</i>) and local (<i>.git/config</i> inside the repository).</p>
<p>To ensure the system and global configuration files will be ignored and won't interfere with the expected output of your Git commands, you can add the following keys to the &quot;env&quot; option:</p>

<pre>    GIT_CONFIG_NOSYSTEM =&gt; 1,
    XDG_CONFIG_HOME     =&gt; undef,
    HOME                =&gt; undef,
</pre> <h3>Ensure the output from Git commands is not localized</h3>
<p>Since version 1.7.9, Git translates its most common interface messages into the user's language if translations are available and the locale is appropriately set.</p>
<p>This means that naively parsing the output &quot;porcelain&quot; commands might fail if the program is unexpectedly run under an unexpected locale.</p>
<p>The easiest way to ensure your Git commands will be run in a &quot;locale-safe&quot; environment, is to set the &quot;LC_ALL&quot; environment variable to &quot;C&quot;.</p>
<p>The brutal way:</p>

<pre>    $ENV{LC_ALL} = 'C';
</pre>
<p>The temporary way:</p>

<pre>    local $ENV{LC_ALL} = 'C';
</pre>
<p>The subtle way (restricted to the commands run on a given Git::Repository instance):</p>

<pre>    my $r = Git::Repository-&gt;new( { env =&gt; { LC_ALL =&gt; 'C' } } );
</pre>
<p>The stealthiest way (restricted to a single command):</p>

<pre>    $r-&gt;run( ..., { env =&gt; { LC_ALL =&gt; 'C' } } );
</pre> <h3>Ensure the Git commands are run from the current working directory</h3>
<p>By default, Git::Repository::Command will chdir() to the root of the work tree before launching the requested Git command.</p>
<p>This means that no matter where your program chdir() to, commands on the Git::Repository instance will by default be run from the root of the work tree. So, commands such as &quot;add&quot; need to use the &quot;full&quot; path (relative to &quot;GIT_WORK_TREE&quot;) of the files to be added.</p>
<p>The &quot;cwd&quot; option can be used to define where Git::Repository::Command will chdir() to. To instruct Git::Repository::Command to <b>not</b> chdir() (and therefore run the Git command from the <i>current working directory</i>), set the option to &quot;undef&quot;:</p>

<pre>    # run from cwd for this command only
    $r-&gt;run( ..., { cwd =&gt; undef } );
    # always run git from cwd
    my $r = Git::Repository-&gt;new( { cwd =&gt; undef } );
</pre> <h3>Finely control when run() dies</h3>
<p>By default, &quot;Git::Repository-&gt;run( ... )&quot; dies if the Git command exited with a status code of 128 (fatal error) or 129 (usage message).</p>
<p>Some commands will throw an error and exit with a status different from the previous two:</p>

<pre>    $r-&gt;run( checkout =&gt; 'does-not-exist' );    # exit status: 1
</pre>
<p>The above run() call does not die, and output the following warning:</p>

<pre>    error: pathspec 'does-not-exist' did not match any file(s) known to git.
</pre>
<p>The exit status (as given by &quot;$? &gt;&gt; 8&quot;) is 1.</p>
<p>To force run() to die when the Git command exits with status 1, use the &quot;fatal&quot; option (added in version 1.304, May 25, 2013):</p>

<pre>    $r-&gt;run( checkout =&gt; 'does-not-exist', { fatal =&gt; 1 } );
</pre>
<p>By default, 128 and 129 remain in the list of fatal codes.</p>
<p>Here are a few examples:</p>

<pre>    # set the fatal codes for all call to run() on this object
    $r = Git::Repository-&gt;new( { fatal =&gt; [ 1 .. 255 ] } );
</pre>
<p>As usual, setting the option to the Git::Repository object will set it for all commands run for it:</p>

<pre>    # &quot;!0&quot; is a shortcut for 1 .. 255
    $r = Git::Repository-&gt;new( { fatal =&gt; [ &quot;!0&quot; ] } );
</pre>
<p>Using negative codes will make these values non-fatal:</p>

<pre>    # the above call to new() makes all exit codes fatal
    # but 3 and 7 won't be fatal for this specific run
    $r-&gt;run( ..., { fatal =&gt; [ -3, -7 ] } );
</pre>
<p>When the list contains a single item, there is no need to use an array reference:</p>

<pre>    # same as [ &quot;!0&quot; ]
    $r = Git::Repository-&gt;new( { fatal =&gt; &quot;!0&quot; } );
    # remove 17 from the list of fatal exit codes for this run only
    $r-&gt;run( ..., { fatal =&gt; -17 } );
</pre>
<p>See Git::Repository::Command for other available options.</p> <h3>Process the output of <b>git log</b></h3>
<p>When creating a tool that needs to process the output of <b>git log</b>, you should always define precisely the expected format using the <i>--pretty</i> option, and choose a format that is easy to parse.</p>
<p>Assuming <b>git log</b> will output the default format will eventually lead to problems, for example when the user's git configuration defines &quot;format.pretty&quot; to be something else than the default of &quot;medium&quot;.</p>
<p>See also Git::Repository::Plugin::Log for adding to your Git::Repository objects a log() method that will parse the log output for you.</p>
<p>Understanding the various options for <b>git log</b> can make it very simple to obtain a lot of information.</p>
<p>For example:</p>

<pre>    # all tags reachable from $committish
    my @tags = map {
        s/^ \((.*)\)/$1/;
        ( map +( split /: / )[1], grep /^tag: /, split /, / )
      }
      $_-&gt;run( qw( log --simplify-by-decoration --pretty=%d ), $committish );
</pre> <h3>Process the output of <b>git shortlog</b></h3>
<p><b>git shortlog</b> behaves differently when it detects it's not attached to a terminal. In that case, it just tries to read some <b>git log</b> output from its standard input.</p>
<p>So this oneliner will hang, because <b>git shortlog</b> is waiting for some data from the program connected to its standard input (the oneliner):</p>

<pre>    perl -MGit::Repository -le 'print scalar Git::Repository-&gt;run( shortlog =&gt; -5 )'
</pre>
<p>Whereas this one will &quot;work&quot; (as in &quot;immediately return with no output&quot;):</p>

<pre>    perl -MGit::Repository -le 'print scalar Git::Repository-&gt;run( shortlog =&gt; -5, { input =&gt; &quot;&quot; } )'
</pre>
<p>So, you need to give <b>git shortlog</b> <i>some</i> input (from <b>git log</b>):</p>

<pre>    perl -MGit::Repository -le 'print scalar Git::Repository-&gt;run( shortlog =&gt; { input =&gt; scalar Git::Repository-&gt;run( log =&gt; -5 ) } )'
</pre>
<p>If the log output is large, you'll probably be better off with something like the following:</p>

<pre>    use Git::Repository;
    # start both git commands
    my $log = Git::Repository-&gt;command('log')-&gt;stdout;
    my $cmd = Git::Repository-&gt;command( shortlog =&gt; -ens );
    # feed one with the output of the other
    my $in = $cmd-&gt;stdin;
    print {$in} $_ while &lt;$log&gt;;
    close $in;
    # and do something with the output
    print $cmd-&gt;stdout-&gt;getlines;
</pre> <h3>Wrap git in a sudo call</h3>
<p>If for a given repository you want to wrap all calls to git in a &quot;sudo&quot; call, you can use the &quot;git&quot; option with an array ref:</p>

<pre>    my $r = Git::Repository-&gt;new( { git =&gt; [qw( sudo -u nobody git )] } );
</pre>
<p>In this case, every call to git from $r will actually call &quot;sudo -u nobody git&quot;.</p> <h3>Use submodules</h3>
<p>Because Git::Repository automatically sets the &quot;GIT_DIR&quot; and &quot;GIT_WORK_TREE&quot; environment variables, some &quot;submodule&quot; sub-commands may fail. For example:</p>

<pre>    $r-&gt;run( submodule =&gt; add =&gt; $repository =&gt; 'sub' );
</pre>
<p>will give the following error:</p>

<pre>    error: pathspec 'sub' did not match any file(s) known to git.
</pre>
<p>To avoid this error, you should enforce the removal of the &quot;GIT_WORK_TREE&quot; variable from the environment in which the command is run:</p>

<pre>    $r-&gt;run(
        submodule =&gt; add =&gt; $repository =&gt; 'sub',
        { env =&gt; { GIT_WORK_TREE =&gt; undef } }
    );
</pre>
<p>Note that System::Command version 1.04 is required to be able to remove variables from the environment.</p> <h3>Sort git versions</h3>
<p>Since version 1.318, Git::Repository lets Git::Version::Compare handle all version comparisons.</p>
<p>Sorting version numbers is therefore as simple as:</p>

<pre>    use Git::Version::Compare qw( cmp_git );
    @sort_verson = sort cmp_git @versions;
</pre> <h3>Add specialized methods to your Git::Repository objects</h3>
<p>Have a look at Git::Repository::Plugin and Git::Repository::Plugin::Log, to learn how to add your own methods to Git::Repository.</p> <h3>Run code on the output of a git command through callback</h3>
<p>Sometimes you need to process the output of a command by running a callback on each line of the output.</p>

<pre>    # code inspiration:
    # https://github.com/dolmen/github-keygen/blob/24c501072ba7d890810de3008434c1fe1f757286/release.pl#L178
    my %tree;
    $r-&gt;run( 'ls-tree' =&gt; $commit, sub {
        my ($mode, $type, $object, $file) = split;
        $tree{$file} = [ $mode, $type, $object ];
    } );
</pre>
<p>Note that the value returned by the callback will be returned as part of the run() output, instead of the original line.</p> <h3>Initialize a test repository with a bundle</h3>
<p>Instead of creating a test repository using a series of file editions and commits, one can simply import data into the test repository using a bundle. Bundles are created with the &quot;git bundle create&quot; command (see the Git documentation for details).</p>
<p>First create a temporary repository with the help of Test::Git:</p>

<pre>    use Test::Git;
    my $r = test_repository();
</pre>
<p>then import the bundle data in your repository, and collect the references:</p>

<pre>    my @refs = $r-&gt;run( bundle =&gt; 'unbundle', $bundle_file );
</pre>
<p>and finally update the references:</p>

<pre>    for my $line (@refs) {
        my ( $sha1, $ref ) = split / /, $line;
        $r-&gt;run( 'update-ref', $ref =&gt; $sha1 );
    }
</pre>
<p>Since Git version 1.6.5, it's also possible to clone directly from a bundle (this creates an &quot;origin&quot; remote pointing to the bundle file):</p>

<pre>    my $r = test_repository( clone =&gt; [ $bundle_file ] );
</pre>
<p>A bundle from a recipient repository's point of view is just like a regular remote repository. See the documentation of <b>git bundle</b> for details of what's possible (e.g. incremental bundles).</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
