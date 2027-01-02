---
title: "System::Command(3)"
name: "system-command"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-command/"
description: "System::Command – Object for running system commands"
---

<p>System::Command – Object for running system commands</p> <h2>VERSION</h2>
<p>version 1.122</p> <h2>SYNOPSIS</h2>
<pre><code>    use System::Command;
    # invoke an external command, and return an object
    $cmd = System::Command-&gt;new( @cmd );
    # options can be passed as a hashref
    $cmd = System::Command-&gt;new( @cmd, \%option );
    # $cmd is basically a hash, with keys / accessors
    $cmd-&gt;stdin();     # filehandle to the process stdin (write)
    $cmd-&gt;stdout();    # filehandle to the process stdout (read)
    $cmd-&gt;stderr();    # filehandle to the process stdout (read)
    $cmd-&gt;pid();       # pid of the child process
    # find out if the child process died
    if ( $cmd-&gt;is_terminated() ) {
        # the handles are not closed yet
        # but $cmd-&gt;exit() et al. are available if it's dead
    }
    # done!
    $cmd-&gt;close();
    # exit information
    $cmd-&gt;exit();      # exit status
    $cmd-&gt;signal();    # signal
    $cmd-&gt;core();      # core dumped? (boolean)
    # cut to the chase
    my ( $pid, $in, $out, $err ) = System::Command-&gt;spawn(@cmd);</code></pre><h2>DESCRIPTION</h2>
<p>System::Command is a class that launches external system commands and return an object representing them, allowing to interact with them through their &quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot; handles.</p> <h2>METHODS</h2>
<p>System::Command supports the following methods:</p> <h3>new</h3>
<pre>    my $cmd = System::Command-&gt;new( @cmd )
</pre>
<p>Runs an external command using the list in @cmd.</p>
<p>If @cmd contains a hash reference, it is taken as an <i>option</i> hash.</p>
<p>If several option hashes are passed to &quot;new()&quot;, they will be merged together with individual values being overridden by those (with the same key) from hashes that appear later in the list.</p>
<p>To allow subclasses to support their own set of options, unrecognized options are silently ignored.</p>
<p>The recognized keys are:</p>
<dl> 
<dt>&quot;cwd&quot;</dt> 
<dd>The <i>current working directory</i> in which the command will be run.</dd> 
<dt>&quot;env&quot;</dt> 
<dd>A hashref containing key / values to add to the command environment. <p>If several option hashes define the &quot;env&quot; key, the hashes they point to will be merged into one (instead of the last one taking precedence).</p> <p>If a value is &quot;undef&quot;, the variable corresponding to the key will be <i>removed</i> from the environment.</p> </dd> 
<dt>&quot;input&quot;</dt> 
<dd>A string that is send to the command's standard input, which is then closed. <p>Using the empty string as &quot;input&quot; will close the command's standard input without writing to it.</p> <p>Using &quot;undef&quot; as &quot;input&quot; will not do anything. This behaviour provides a way to modify previous options populated by some other part of the program.</p> <p>On some systems, some commands may close standard input on startup, which will cause a SIGPIPE when trying to write to it. This will raise an exception.</p> </dd> 
<dt>&quot;interactive&quot;</dt> 
<dd>If true, the command will actually be run using the &quot;system&quot; in perlfunc builtin. If &quot;STDIN&quot; is not a terminal, the constructor will die. <p>Not reaper object will be created, and the &quot;stdin&quot;, &quot;stdout&quot; and &quot;stderr&quot; filehandles will point to dummy closed handles. The &quot;exit&quot;, &quot;signal&quot; and &quot;core&quot; attributes will be correctly set.</p> <p>(Added in version 1.114.)</p> </dd> 
<dt>&quot;setpgrp&quot;</dt> 
<dd>By default, the spawned process is made the leader of its own process group using &quot;setpgrp( 0, 0 )&quot; (if possible). This enables sending a signal to the command and all its child processes at once:  <pre>    # negative signal is sent to the process group
    kill -SIGKILL, $cmd-&gt;pid;
    </pre> <p>Setting the &quot;setpgrp&quot; option to a false value disables this behaviour.</p> <p>(Added in version 1.110.)</p> </dd> 
<dt>&quot;trace&quot;</dt> 
<dd>The &quot;trace&quot; option defines the trace settings for System::Command. The &quot;SYSTEM_COMMAND_TRACE&quot; environment variable can be used to specify a global trace setting at startup. The environment variable overrides individual &quot;trace&quot; options. <p>If &quot;trace&quot; or &quot;SYSTEM_COMMAND_TRACE&quot; contains an &quot;=&quot; character then what follows it is used as the name of the file to append the trace to. When using the &quot;trace&quot; option, it is recommended to use an absolute path for the trace file, in case the main program &quot;chdir()&quot; before calling System::Command.</p> <p>At trace level 1, only the command line is shown:</p>  <pre>    System::Command cmd[12834]: /usr/bin/git commit -m &quot;Test option hash in new()&quot;
    </pre> <p>Note: Command-line parameters containing whitespace will be properly quoted.</p> <p>At trace level 2, the options values are shown:</p>  <pre>    System::Command opt[12834]: cwd =&gt; &quot;/tmp/kHkPUBIVWd&quot;
    System::Command opt[12834]: fatal =&gt; {128 =&gt; 1,129 =&gt; 1}
    System::Command opt[12834]: git =&gt; &quot;/usr/bin/git&quot;
    </pre> <p>Note: The &quot;fatal&quot; and &quot;git&quot; options in the example above are actually used by Git::Repository to determine the command to be run, and ignored by System::Command. References are dumped using Data::Dumper.</p> <p>At trace level 3, the content of the &quot;env&quot; option is also listed:</p>  <pre>    System::Command env[12834]: GIT_AUTHOR_EMAIL =&gt; &quot;author\@example.com&quot;
    System::Command env[12834]: GIT_AUTHOR_NAME =&gt; &quot;Example author&quot;
    </pre> <p>If the command cannot be spawned, the trace will show &quot;!&quot; instead of the pid:</p>  <pre>    System::Command cmd[!]: does-not-exist
    </pre> <p>(Added in version 1.108.)</p> </dd> 
<dt>exit</dt> 
 
<dt>core</dt> 
 
<dt>signal</dt> 
<dd>The above three options can be set to point to a reference to a scalar, which will be automatically updated when the command is terminated. See the &quot;Accessors&quot; section for details about what the attributes of the same name mean. <p>(Added in version 1.114.)</p> </dd>
</dl>
<p>The System::Command object returned by &quot;new()&quot; has a number of attributes defined (see below).</p> <h3>close</h3>
<pre>    $cmd-&gt;close;
</pre>
<p>Close all pipes to the child process, collects exit status, etc. and defines a number of attributes (see below).</p>
<p>Returns the invocant, so one can do things like:</p>

<pre>    my $exit = $cmd-&gt;close-&gt;exit;
</pre> <h3>is_terminated</h3>
<pre>    if ( $cmd-&gt;is_terminated ) {...}
</pre>
<p>Returns a true value if the underlying process was terminated.</p>
<p>If the process was indeed terminated, collects exit status, etc. and defines the same attributes as &quot;close()&quot;, but does <b>not</b> close all pipes to the child process.</p> <h3>spawn</h3>
<pre>    my ( $pid, $in, $out, $err ) = System::Command-&gt;spawn(@cmd);
</pre>
<p>This shortcut method calls &quot;new()&quot; (and so accepts options in the same manner) and directly returns the &quot;pid&quot;, &quot;stdin&quot;, &quot;stdout&quot; and &quot;stderr&quot; attributes, in that order.</p>
<p>(Added in version 1.01.)</p> <h3>loop_on</h3>
<pre>    $cmd-&gt;loop_on(
        stdout =&gt; sub { ... },
        stderr =&gt; sub { ... },
    );
</pre>
<p>This method calls the corresponding code references with each line produced on the standard output and errput of the command.</p>
<p>If the &quot;stdout&quot; or &quot;stderr&quot; argument is not given, the default is to silently drop the data for &quot;stdout&quot;, and to pass through (to STDERR) the data for &quot;stderr&quot;. To prevent any processing, pass a false value to the parameter.</p>
<p>For example, the following line will silently run the command to completion:</p>

<pre>    $cmd-&gt;loop_on( stderr =&gt; '' );
</pre>
<p>The method blocks until the command is completed (or rather, until its output and errput handles have been closed), or until one of the callbacks returns a false value.</p>
<p>Data is read using readline, which depends on $/ for its definition of a &quot;line&quot;. To that effect, the method takes a third optional argument, &quot;input_record_separator&quot;, which sets the value for $/ for the duration of the call.</p>
<p><i>Caveat Emptor</i>: since &quot;loop_on&quot; is line-based, it may <b>block</b> if either output or errput sends incomplete lines (e.g. if the command is some sort of interactive shell with a prompt).</p>
<p>The return value is true if the command exited with status 0, and false otherwise (i.e. the Unix traditional definition of success).</p>
<p>(Added in version 1.117.)</p> <h3>Accessors</h3>
<p>The attributes of a System::Command object are also accessible through a number of accessors.</p>
<p>The object returned by &quot;new()&quot; will have the following attributes defined:</p>
<dl> 
<dt>cmdline</dt> 
<dd>Return the command-line actually executed, as a list of strings.</dd> 
<dt>options</dt> 
<dd>The merged list of options used to run the command.</dd> 
<dt>pid</dt> 
<dd>The PID of the underlying command.</dd> 
<dt>stdin</dt> 
<dd>A filehandle opened in write mode to the child process' standard input.</dd> 
<dt>stdout</dt> 
<dd>A filehandle opened in read mode to the child process' standard output.</dd> 
<dt>stderr</dt> 
<dd>A filehandle opened in read mode to the child process' standard error output.</dd>
</dl>
<p>Regarding the handles to the child process, note that in the following code:</p>

<pre>    my $fh = System::Command-&gt;new( @cmd )-&gt;stdout;
</pre>
<p>$fh is opened and points to the output handle of the child process, while the anonymous System::Command object has been destroyed. Once $fh is destroyed, the subprocess will be reaped, thus avoiding zombies. (System::Command::Reaper undertakes this process.)</p>
<p>After the call to &quot;close()&quot; or after &quot;is_terminated()&quot; returns true, the following attributes will be defined (note that the accessors always run &quot;is_terminated()&quot;, to improve their chance of getting a value if the process just finished):</p>
<dl> 
<dt>exit</dt> 
<dd>The exit status of the underlying command.</dd> 
<dt>signal</dt> 
<dd>The signal, if any, that killed the command.</dd> 
<dt>core</dt> 
<dd>A boolean value indicating if the command dumped core.</dd>
</dl>
<p>Even when not having a reference to the System::Command object any more, it's still possible to get the &quot;exit&quot;, &quot;core&quot; or &quot;signal&quot; values, using the options of the same name:</p>

<pre>    my $fh = System::Command-&gt;new( @cmd, { exit =&gt; \my $exit } )-&gt;stdout;
</pre>
<p>Once the command is terminated, the $exit variable will contain the value that would have been returned by the &quot;exit()&quot; method.</p> <h2>CAVEAT EMPTOR</h2>
<p>Note that System::Command uses &quot;waitpid()&quot; to catch the status information of the child processes it starts. This means that if your code (or any module you &quot;use&quot;) does something like the following:</p>

<pre>    local $SIG{CHLD} = 'IGNORE';    # reap child processes
</pre>
<p>System::Command will not be able to capture the &quot;exit&quot;, &quot;signal&quot; and &quot;core&quot; attributes. It will instead set all of them to the impossible value &quot;-1&quot;, and display the warning &quot;Child process already reaped, check for a SIGCHLD handler&quot;.</p>
<p>To silence this warning (and accept the impossible status information), load System::Command with:</p>

<pre>    use System::Command -quiet;
</pre>
<p>It is also possible to more finely control the warning by setting the $System::Command::QUIET variable (the warning is not emitted if the variable is set to a true value).</p>
<p>If the subprocess started by System::Command has a short life expectancy, and no other child process is expected to die during that time, you could even disable the handler locally (use at your own risks):</p>

<pre>    {
        local $SIG{CHLD};
        my $cmd = System::Command-&gt;new(@cmd);
        ...
    }
</pre> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Alexis Sukrieh (SUKRIA) who, when he saw the description of Git::Repository::Command during my talk at OSDC.fr 2010, asked why it was not an independent module. This module was started by taking out of Git::Repository::Command 1.08 the parts that weren't related to Git.</p>
<p>Thanks to Christian Walde (MITHALDU) for his help in making this module work better under Win32.</p>
<p>The System::Command::Reaper class was added after the addition of Git::Repository::Command::Reaper in Git::Repository::Command 1.11. It was later removed from System::Command version 1.03, and brought back from the dead to deal with the zombie apocalypse in version 1.106. The idea of a reaper class comes from Vincent Pit.</p>
<p>Thanks to Tim Bunce for using Git::Repository and making many suggestions based on his use and needs. Most of them turned into improvement for System::Command instead, once we figured out that the more general feature idea really belonged there.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-system-command at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=System-Command&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc System::Command
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=System-Command&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/System-Command&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/System-Command&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/System-Command/&gt;</p> </li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK).</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
