---
title: "Git::Repository::Command(3)"
name: "git-repository-command"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-command/"
description: "Git::Repository::Command – Command objects for running git"
---

<p>Git::Repository::Command – Command objects for running git</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Repository::Command;
    # invoke an external git command, and return an object
    $cmd = Git::Repository::Command-&gt;new(@cmd);
    # a Git::Repository object can provide more context
    $cmd = Git::Repository::Command-&gt;new( $r, @cmd );
    # options can be passed as a hashref
    $cmd = Git::Repository::Command-&gt;new( $r, @cmd, \%option );
    # $cmd is basically a hash, with keys / accessors
    $cmd-&gt;stdin();     # filehandle to the process' stdin (write)
    $cmd-&gt;stdout();    # filehandle to the process' stdout (read)
    $cmd-&gt;stderr();    # filehandle to the process' stdout (read)
    $cmd-&gt;pid();       # pid of the child process
    # done!
    $cmd-&gt;close();
    # exit information
    $cmd-&gt;exit();      # exit status
    $cmd-&gt;signal();    # signal
    $cmd-&gt;core();      # core dumped? (boolean)
    # cut to the chase
    my ( $pid, $in, $out, $err ) = Git::Repository::Command-&gt;spawn(@cmd);</code></pre><h2>DESCRIPTION</h2>
<p>Git::Repository::Command is a class that actually launches a <b>git</b> commands, allowing to interact with it through its &quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot;.</p>
<p>This class is a subclass of System::Command, meant to be invoked through Git::Repository.</p> <h2>METHODS</h2>
<p>As a subclass of System::Command, Git::Repository::Command supports the following methods:</p> <h3>new</h3>
<pre>    Git::Repository::Command-&gt;new( @cmd );
</pre>
<p>Runs a <b>git</b> command with the parameters in @cmd.</p>
<p>If @cmd contains a Git::Repository object, it is used to provide context to the <b>git</b> command.</p>
<p>If @cmd contains one or more hash reference, they are taken as <i>option</i> hashes. The recognized keys are:</p>
<dl> 
<dt>&quot;git&quot;</dt> 
<dd>The actual git binary to run. By default, it is just &quot;git&quot;. <p>In case the &quot;git&quot; to be run is actually a command with parameters (e.g. when using <b>sudo</b> or another command executer), the option value should be an array reference with the command and parameters, like this:</p>  <pre>    { git =&gt; [qw( sudo -u nobody git )] }
    </pre> </dd> 
<dt>&quot;cwd&quot;</dt> 
<dd>The <i>current working directory</i> in which the git command will be run. (chdir() will be called just before launching the command.) <p>If not provided, it will default to the root of the Git repository work tree (if the repository is bare, then no chdir() will be performed).</p> </dd> 
<dt>&quot;env&quot;</dt> 
<dd>A hashref containing key / values to add to the git command environment.</dd> 
<dt>&quot;fatal&quot;</dt> 
<dd>An arrayref containing a list of exit codes that will be considered fatal by final_output(). <p>Prepending the value with &quot;-&quot; will make it non-fatal, which can be useful to override a default. The string &quot;!0&quot; can be used as a shortcut for &quot;[ 1 .. 255 ]&quot;.</p> <p>If several option hashes have the &quot;fatal&quot; key, the lists of exit codes will be combined, with the values provided last taking precedence (when using a combination of positive / negative values).</p> <p>The generated list always contains 128 and 129; to make them non-fatal, just add -128 and -129 to the list provided to the &quot;fatal&quot; option.</p> </dd> 
<dt>&quot;input&quot;</dt> 
<dd>A string that is send to the git command standard input, which is then closed. <p>Using the empty string as &quot;input&quot; will close the git command standard input without writing to it.</p> <p>Using &quot;undef&quot; as &quot;input&quot; will not do anything. This behaviour provides a way to modify options inherited from new() or a hash populated by some other part of the program.</p> <p>On some systems, some git commands may close standard input on startup, which will cause a &quot;SIGPIPE&quot; when trying to write to it. This will raise an exception.</p> </dd> 
<dt>&quot;quiet&quot;</dt> 
<dd>Boolean option to control the output of warnings. <p>If true, methods such as final_output() will not warn when Git outputs messages on &quot;STDERR&quot;.</p> </dd> 
<dt>&quot;input_record_separator&quot;</dt> 
<dd>A string which the $/ special variable is set to during the command execution. <p>This is mostly useful when passing the &quot;-z&quot; option to a Git command so that it output lines separated by the NUL character and you want to get it line by line, like this:</p>  <pre>    my @files = $git-&gt;run(
        qw/ls-tree -r --name-only -z HEAD/,
        { input_record_separator =&gt; &quot;\0&quot; },
    );
    </pre> </dd>
</dl>
<p>If the Git::Repository object has its own option hash, it will be used to provide default values that can be overridden by the actual option hash passed to new().</p>
<p>If several option hashes are passed to new(), they will all be merged, keys in later hashes taking precedence over keys in earlier hashes.</p>
<p>The Git::Repository::Command object returned by new() has a number of attributes defined (see below).</p> <h3>close</h3>
<pre>    $cmd-&gt;close();
</pre>
<p>Close all pipes to the child process, and collects exit status, etc. and defines a number of attributes (see below).</p> <h3>final_output</h3>
<pre>    $cmd-&gt;final_output( @callbacks );
</pre>
<p>Collect all the output, and terminate the command.</p>
<p>Returns the output as a string in scalar context, or as a list of lines in list context. Also accepts a hashref of options.</p>
<p>Lines are automatically &quot;chomp&quot;ed.</p>
<p>If @callbacks is provided, the code references will be applied successively to each line of output. The line being processed is in $_, but the coderef must still return the result string.</p>
<p>If the Git command printed anything on stderr, it will be printed as warnings. If the git sub-process exited with a status code listed in the &quot;fatal&quot; option, it will die(). The defaults fatal exit codes are 128 (fatal error), and 129 (usage message).</p> <h3>Accessors</h3>
<p>The attributes of a Git::Repository::Command object are also accessible through a number of accessors.</p>
<p>The object returned by new() will have the following attributes defined:</p>
<dl> 
<dt>cmdline</dt> 
<dd>Return the command-line actually executed, as a list of strings.</dd> 
<dt>pid</dt> 
<dd>The PID of the underlying <b>git</b> command.</dd> 
<dt>stdin</dt> 
<dd>A filehandle opened in write mode to the child process' standard input.</dd> 
<dt>stdout</dt> 
<dd>A filehandle opened in read mode to the child process' standard output.</dd> 
<dt>stderr</dt> 
<dd>A filehandle opened in read mode to the child process' standard error output.</dd>
</dl>
<p>Regarding the handles to the child git process, note that in the following code:</p>

<pre>    my $fh = Git::Repository::Command-&gt;new( @cmd )-&gt;stdout;
</pre>
<p>$fh is opened and points to the output of the git subcommand, while the anonymous Git::Repository::Command object has been destroyed.</p>
<p>After the call to close(), the following attributes will be defined:</p>
<dl> 
<dt>exit</dt> 
<dd>The exit status of the underlying <b>git</b> command.</dd> 
<dt>core</dt> 
<dd>A boolean value indicating if the command dumped core.</dd> 
<dt>signal</dt> 
<dd>The signal, if any, that killed the command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The core of Git::Repository::Command has been moved into its own distribution: System::Command. Proper Win32 support is now delegated to that module.</p>
<p>Before that, the Win32 implementation owed a lot to two people. First, Olivier Raginel (BABAR), who provided me with a test platform with Git and Strawberry Perl installed, which I could use at any time. Many thanks go also to Chris Williams (BINGOS) for pointing me towards perlmonks posts by ikegami that contained crucial elements to a working MSWin32 implementation.</p>
<p>In the end, it was Christian Walder (MITHALDU) who helped me finalize Win32 support for System::Command through a quick round of edit (on my Linux box) and testing (on his Windows box) during the Perl QA Hackathon 2013 in Lancaster.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
