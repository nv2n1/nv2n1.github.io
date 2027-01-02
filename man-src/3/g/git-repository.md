---
title: "Git::Repository(3)"
name: "git-repository"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository/"
description: "Git::Repository – Perl interface to Git repositories"
---

<p>Git::Repository – Perl interface to Git repositories</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Repository;
    # start from an existing repository
    $r = Git::Repository-&gt;new( git_dir =&gt; $gitdir );
    # start from an existing working copy
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
    # start from a repository reachable from the current directory
    $r = Git::Repository-&gt;new();
    # or init our own repository first
    Git::Repository-&gt;run( init =&gt; $dir, ... );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
    # or clone from a URL first
    Git::Repository-&gt;run( clone =&gt; $url, $dir, ... );
    $r = Git::Repository-&gt;new( work_tree =&gt; $dir );
    # provide an option hash for Git::Repository::Command
    # (see Git::Repository::Command for all available options)
    $r = Git::Repository-&gt;new( ..., \%options );
    # run commands
    # - get the full output (no errput) passing options for this command only
    $output = $r-&gt;run( @cmd, \%options );
    # - get the full output as a list of lines (no errput), with options
    @output = $r-&gt;run( @cmd, \%options );
    # - process the output with callbacks
    $output = $r-&gt;run( @cmd, sub {...} );
    @output = $r-&gt;run( @cmd, sub {...} );
    # - obtain a Git::Repository::Command object
    #   (see Git::Repository::Command for details)
    $cmd = $r-&gt;command( @cmd, \%options );
    # obtain version information
    my $version = $r-&gt;version();
    # compare current git version
    if ( $r-&gt;version_gt('1.6.5') ) {
        ...;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Git::Repository is a Perl interface to Git, for scripted interactions with repositories. It's a low-level interface that allows calling any Git command, whether <i>porcelain</i> or <i>plumbing</i>, including bidirectional commands such as &quot;git commit-tree&quot;.</p>
<p>A Git::Repository object simply provides context to the git commands being run. It is possible to call the command() and run() methods against the class itself, and the context (typically <i>current working</i> <i>directory</i>) will be obtained from the options and environment.</p>
<p>As a low-level interface, it provides no sugar for particular Git commands. Specifically, it will not prepare environment variables that individual Git commands may need or use.</p>
<p>However, the &quot;GIT_DIR&quot; and &quot;GIT_WORK_TREE&quot; environment variables are special: if the command is run in the context of a Git::Repository object, they will be overridden by the object's &quot;git_dir&quot; and &quot;work_tree&quot; attributes, respectively. It is still possible to override them if necessary, using the &quot;env&quot; option.</p>
<p>Git::Repository requires at least Git 1.5.0, and is expected to support any later version.</p>
<p>See Git::Repository::Tutorial for more code examples.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    Git::Repository-&gt;new( %args, $options );
</pre>
<p>Create a new Git::Repository object, based on an existing Git repository.</p>
<p>Parameters are:</p>
<dl> 
<dt>git_dir =&gt; $gitdir</dt> 
<dd>The location of the git repository (<i>.git</i> directory or equivalent). <p>For backward compatibility with versions 1.06 and before, &quot;repository&quot; is accepted in place of &quot;git_dir&quot; (but the newer name takes precedence).</p> </dd> 
<dt>work_tree =&gt; $dir</dt> 
<dd>The location of the git working copy (for a non-bare repository). <p>If &quot;work_tree&quot; actually points to a subdirectory of the work tree, Git::Repository will automatically recompute the proper value.</p> <p>For backward compatibility with versions 1.06 and before, &quot;working_copy&quot; is accepted in place of &quot;work_tree&quot; (but the newer name takes precedence).</p> </dd>
</dl>
<p>If none of the parameter is given, Git::Repository will find the appropriate repository just like Git itself does. Otherwise, one of the parameters is usually enough, as Git::Repository can work out where the other directory (if any) is.</p>
<p>new() also accepts a reference to an option hash which will be used as the default by Git::Repository::Command when working with the corresponding Git::Repository instance.</p>
<p>So this:</p>

<pre>    my $r = Git::Repository-&gt;new(
        # parameters
        work_tree =&gt; $dir,
        # options
        {   git =&gt; '/path/to/some/other/git',
            env =&gt; {
                GIT_COMMITTER_EMAIL =&gt; 'book@cpan.org',
                GIT_COMMITTER_NAME  =&gt; 'Philippe Bruhat (BooK)',
            },
        }
    );
</pre>
<p>is equivalent to explicitly passing the option hash to each run() or command() call. The documentation for Git::Repository::Command lists all available options.</p>
<p>Note that Git::Repository and Git::Repository::Command take great care in finding the option hash wherever it may be in @_, and to merge multiple option hashes if more than one is provided.</p>
<p>It probably makes no sense to set the &quot;input&quot; option in new(), but Git::Repository won't stop you. Note that on some systems, some git commands may close standard input on startup, which will cause a &quot;SIGPIPE&quot;. Git::Repository::Command will raise an exception.</p>
<p>To create a Git repository and obtain a Git::Repository object pointing to it, simply do it in two steps:</p>

<pre>    # run a clone or init command without an instance,
    # using options like cwd
    Git::Repository-&gt;run( ... );
    # obtain a Git::Repository instance
    # on the resulting repository
    $r = Git::Repository-&gt;new( ... );
</pre> <h2>METHODS</h2>
<p>Git::Repository supports the following methods:</p> <h3>command</h3>
<pre>    Git::Repository-&gt;command( @cmd );
    $r-&gt;command( @cmd );
</pre>
<p>Runs the git sub-command and options, and returns a Git::Repository::Command object pointing to the sub-process running the command.</p>
<p>As described in the Git::Repository::Command documentation, @cmd may also contain a hashref containing options for the command.</p> <h3>run</h3>
<pre>    Git::Repository-&gt;run( @cmd );
    $r-&gt;run( @cmd );
</pre>
<p>Runs the command and returns the output as a string in scalar context, or as a list of lines in list context. Also accepts a hashref of options.</p>
<p>Lines are automatically &quot;chomp&quot;ed.</p>
<p>In addition to the options hashref supported by Git::Repository::Command, the parameter list can also contain code references, that will be applied successively to each line of output. The line being processed is in $_, but the coderef must still return the result string (like &quot;map&quot;).</p>
<p>If the git command printed anything on stderr, it will be printed as warnings. For convenience, if the git sub-process exited with status 128 (fatal error), or 129 (usage message), run() will die(). The exit status values for which run() dies can be modified using the &quot;fatal&quot; option (see Git::Repository::Command for details).</p>
<p>The exit status of the command that was just run is accessible as usual using &quot;$? &gt;&gt; 8&quot;. See perlvar for details about $?.</p> <h3>git_dir</h3>
<p>Returns the repository path.</p> <h3>work_tree</h3>
<p>Returns the working copy path. Used as current working directory by Git::Repository::Command.</p> <h3>options</h3>
<p>Return the option hash that was passed to &quot;Git::Repository-&gt;new()&quot;.</p> <h3>version</h3>
<p>Return the version of git, as given by &quot;git --version&quot;.</p> <h3>Version-comparison &quot;operators&quot;</h3>
<p>Git evolves very fast, and new features are constantly added. To facilitate the creation of programs that can properly handle the wide variety of Git versions seen in the wild, a number of version comparison &quot;operators&quot; are available.</p>
<p>They are named &quot;version_<i>op</i>&quot; where <i>op</i> is the equivalent of the Perl operators &quot;lt&quot;, &quot;gt&quot;, &quot;le&quot;, &quot;ge&quot;, &quot;eq&quot;, &quot;ne&quot;. They return a boolean value, obtained by comparing the version of the git binary and the version string passed as parameter.</p>
<p>The methods are:</p>
<dl> 
<dt>version_lt( $version )</dt> 
 
<dt>version_gt( $version )</dt> 
 
<dt>version_le( $version )</dt> 
 
<dt>version_ge( $version )</dt> 
 
<dt>version_eq( $version )</dt> 
 
<dt>version_ne( $version )</dt> 

</dl>
<p>All those methods also accept an option hash, just like the others.</p>
<p>The actual version-comparison logic is managed by Git::Version::Compare. Check its documentation for details.</p> <h2>PLUGIN SUPPORT</h2>
<p>Git::Repository intentionally has only few methods. The idea is to provide a lightweight wrapper around git, to be used to create interesting tools based on Git.</p>
<p>However, people will want to add extra functionality to Git::Repository, the obvious example being a log() method that returns simple objects with useful attributes.</p>
<p>Taking the hypothetical &quot;Git::Repository::Plugin::Hello&quot; module which source code is listed in the previous reference, the methods it provides would be loaded and used as follows:</p>

<pre>    use Git::Repository qw( Hello );
    my $r = Git::Repository-&gt;new();
    print $r-&gt;hello();
    print $r-&gt;hello_gitdir();
</pre>
<p>It's possible to load only a selection of methods from the plugin:</p>

<pre>    use Git::Repository [ Hello =&gt; 'hello' ];
    my $r = Git::Repository-&gt;new();
    print $r-&gt;hello();
    # dies: Can't locate object method &quot;hello_gitdir&quot;
    print $r-&gt;hello_gitdir();
</pre>
<p>If your plugin lives in another namespace than &quot;Git::Repository::Plugin::&quot;, just prefix the fully qualified class name with a &quot;+&quot;. For example:</p>

<pre>    use Git::Repository qw( +MyGit::Hello );
</pre>
<p>See Git::Repository::Plugin about how to create a new plugin.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Todd Rinaldo, who wanted to add more methods to Git::Repository, which made me look for a solution that would preserve the minimalism of Git::Repository. The &quot;::Plugin&quot; interface is what I came up with.</p> <h2>OTHER PERL GIT WRAPPERS (a.k.a. SEE ALSO)</h2>
<p>(This section was written in June 2010. The other Git wrappers have probably evolved since that time.)</p>
<p>A number of Perl git wrappers already exist. Why create a new one?</p>
<p>I have a lot of ideas of nice things to do with Git as a tool to manipulate blobs, trees, and tags, that may or may not represent revision history of a project. A lot of those commands can output huge amounts of data, which I need to be able to process in chunks. Some of these commands also expect to receive input.</p>
<p>What follows is a short list of &quot;missing features&quot; that I was looking for when I looked at the existing Git wrappers on CPAN. They are the &quot;rational&quot; reason for writing my own (the real reason being of course &quot;I thought it would be fun, and I enjoyed doing it&quot;).</p>
<p>Even though it works well for me and others, Git::Repository has its own shortcomings: it <i>is</i> a <i>low-level interface to Git commands</i>, anything complex requires you to deal with input/output handles, it provides no high-level interface to generate actual Git commands or process the output of commands (but have a look at the plugins), etc. One the following modules may therefore be better suited for your needs, depending on what you're trying to achieve.</p> <h3>Git.pm</h3>
<p>Git.pm was not on CPAN in 2010. It is packaged with Git, and installed with the system Perl libraries. Not being on CPAN made it harder to install in any Perl. It made it harder for a CPAN library to depend on it.</p>
<p>It doesn't allow calling &quot;git init&quot; or &quot;git clone&quot;.</p>
<p>The &quot;command_bidi_pipe&quot; function especially has problems: &lt;http://kerneltrap.org/mailarchive/git/2008/10/24/3789584&gt;</p>
<p>The Git module from git.git was packaged as a CPAN distribution by MSOUTH in June 2013.</p> <h3>Git::Class</h3>
<p>Git::Class depends on Moose, which seems an unnecessary dependency for a simple wrapper around Git. The startup penalty could become significant for command-line tools.</p>
<p>Although it supports &quot;git init&quot; and &quot;git clone&quot; (and has methods to call any Git command), it is mostly aimed at porcelain commands, and provides no way to control bidirectional commands (such as &quot;git commit-tree&quot;).</p> <h3>Git::Wrapper</h3>
<p>Git::Wrapper doesn't support streams or bidirectional commands.</p> <h3>Git::Sub</h3>
<p>(This description was added for completeness in May 2013.)</p>
<p>Git::Sub appeared in 2013, as a set of Git-specific System::Sub functions. It provide a nice set of &quot;git::&quot; functions, and has some limitations (due to the way System::Sub itself works) which don't impact most Git commands.</p>
<p>Git::Sub doesn't support working with streams.</p> <h3>Git::Raw</h3>
<p>(This description was added for completeness in September 2014, upon request of the author of Git::Raw.)</p>
<p>Git::Raw provides bindings to libgit2 &lt;https://libgit2.github.io/&gt;, a pure C implementation of the Git core methods. Most of the functions provided by libgit2 are available. If you have complex workflows, or even if speed is of the essence, this may be a more attractive solution than shelling out to git.</p> <h2>BUGS</h2>
<p>Since version 1.17, Git::Repository delegates the actual command execution to System::Command, which has better support for Win32 since version 1.100.</p>
<p>Please report any bugs or feature requests to &quot;bug-git-repository at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Git-Repository&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Git::Repository
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Git-Repository&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Git-Repository&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Git-Repository&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Git-Repository&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
