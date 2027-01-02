---
title: "System::Sub(3)"
name: "system-sub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-sub/"
description: "System::Sub – Wrap external command with a DWIM sub"
---

<p>System::Sub – Wrap external command with a DWIM sub</p> <h2>VERSION</h2>
<p>version 0.162800</p> <h2>SYNOPSIS</h2>
<pre><code>    use System::Sub 'hostname';  # Just an example (use Sys::Hostname instead)
    # Scalar context : returns the first line of the output, without the
    # line separator
    my $hostname = hostname;
    # List context : returns a list of lines without their line separator
    use System::Sub 'ls';
    my @files = ls '-a';
    # Process line by line
    ls -a =&gt; sub {
        push @files, $_[0];
    };
    use System::Sub 'df' =&gt; [ '@ARGV' =&gt; [ '-P' ] ]; # -P for POSIX
    df =&gt; sub {
        return if $. == 1; # Skip the header line
        # Show the 6th and 5th columns
        printf "%s: %s\n", (split / +/, $_[0])[5, 4];
    };
    # Import with options
    use System::Sub ssh =&gt; [ '$0' =&gt; '/usr/bin/ssh',
                             '@ARGV' =&gt; [ qw&lt; -o RequestTTY=no &gt; ] ];
    # Handle exit codes
    use System::Sub 'zenity'; # a GTK+ dialog display
    eval {
        zenity --question
            =&gt; --text =&gt; 'How are you today?'
            =&gt; --ok-label =&gt; 'Fine!'
            =&gt; --cancel-label =&gt; 'Tired.'
    };
    given ($? &gt;&gt; 8) {
        when (0) {
        }
        when (1) {
        }
    }
    # Import with a prototype (see perlsub)
    use System::Sub 'hostname()';  # Empty prototype: no args allowed
    use System::Sub hostname =&gt; [ '()' =&gt; '' ];  # Alternate syntax
    use strict;
    # This will fail at compile time with "Too many arguments"
    hostname("xx");</code></pre><h2>DESCRIPTION</h2>
<p>See also &quot;System::Sub::AutoLoad&quot; for even simpler usage.</p>
<p>&quot;System::Sub&quot; provides in your package a sub that wraps the call to an external program. The return value is line(s) dependending on context (&quot;wantarray&quot;).</p>
<p>This may be what you need if you want to run external commands as easily as from a Unix shell script but with a perl-ish feel (contextual output). So this is not a universal module for running external programs (like IPC::Run) but instead a simpler interface for a common style of external programs.</p>
<p>&quot;System::Sub&quot; may be useful if:</p>
<ul> <li>you want to run the command synchronously (like &quot;system&quot; or backquotes)</li> <li>the command</li>
</ul> <dl> 
<dt>- is non-interactive (all the input is fed at start)</dt> 
 
<dt>- input is @ARGV and &quot;STDIN&quot;</dt> 
 
<dt>- output is &quot;STDOUT&quot;</dt> 
 
<dt>- the exit code is what matters for errors</dt> 
 
<dt>- &quot;STDERR&quot; will not be captured, and will go to &quot;STDERR&quot; of your program.</dt> 

</dl> 
<p>The underlying implementation is currently IPC::Run, but there is no garantee that this will stay that way. IPC::Run works well enough on both Unix and Win32, but it has its own bugs and is very slow.</p> <h2>IMPORT OPTIONS</h2>
<p>Options can be set for the sub by passing an ARRAY just after the sub name on the &quot;use System::Sub&quot; line.</p>
<p>The sigil (&quot;$&quot;, &quot;@&quot;, &quot;%&quot;) is optional.</p>
<ul> <li>&quot;()&quot;: prototype of the sub. See &quot;Prototypes&quot; in perlsub.</li> <li>$0: the path to the executable file. It will be expanded from PATH if it doesn't contain a directory separator.</li> <li>@ARGV: command arguments that will be inserted before the arguments given to the sub. This is useful if the command always require a basic set of arguments.</li> <li>%ENV: environment variables to set for the command.</li> <li>&quot;&gt;&quot;: I/O layers for the data fed to the command.</li> <li>&quot;&lt;&quot;: I/O layers for the data read from the command output.</li> <li>&quot;&amp;?&quot;: sub that will be called if ($? &gt;&gt; 8) != 0.  <pre>    sub {
        my $name = shift; # name of the sub
        my $code = shift; # exit code ($?)
        my $cmd = shift;  # array ref to the executed command
        # Default implementation:
        require Carp;
        Carp::croak(&quot;$name error &quot;.($code &gt;&gt; 8));
    }
    </pre> <p>Mnemonic: &quot;&amp;&quot; is the sigil for subs and $? is the exit code of the last command.</p> </li>
</ul> <h2>SUB USAGE</h2> <h3>Arguments</h3>
<p>The scalar arguments of the sub are directly passed as arguments of the command.</p>
<p>The queue of the arguments may contain values of the following type (see &quot;ref&quot; in perlfunc):</p>
<ul> <li>&quot;CODE&quot; <p>A sub that will be called for each line of the output. The argument is the &quot;chomp&quot;-ed line.</p>  <pre>    sub {
        my ($line) = @_;
    }
    </pre> <p>This argument must always be the last one.</p> </li> <li>&quot;REF&quot; <p>A reference to a scalar containing the full input of the command.</p> </li> <li>&quot;ARRAY&quot; <p>A reference to an array containing the lines of the input of the command. &quot;\n&quot; will be appended at the end of each line.</p> </li>
</ul> <h3>Return value(s)</h3>
<ul> <li>Scalar context <p>Returns just the first line (based on $/), chomped or undef if no output.</p> </li> <li>List context <p>Returns a list of the lines of the output, based $/. The end-of-line chars ($/ are not in the output.</p> </li> <li>Void context <p>If you do not specify a callback, the behavior is currently unspecified (suggestions welcome).</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Shell, distributed with Perl 5 to 5.14. Removed from core in 5.16.</li> <li>perlipc, perlfaq8</li> <li>IPC::Run</li> <li>AnyEvent::Util::run</li> <li>System::Command</li> <li>Sys::Cmd</li> <li>Proc::Lite</li> <li>IPC::Open3</li> <li>Sys::Cmd</li> <li>System</li> <li>System2</li> <li>IPC::Cmd</li> <li>Capture::Tiny</li>
</ul> <h2>TRIVIA</h2>
<p>I dreamed about such a facility for a long time. I even worked for two years on a ksh framework that I created from scratch just because at the start of the project I didn't dare to bet on Perl because of the lack of readability of the code when most of the work is running other programs.</p>
<p>After that project I never really had the need to run the same command in many places of the code, and in many different ways. Until I had the need to wrap Git &lt;http://git-scm.org/&gt; in the release &lt;https://github.com/github-keygen/&gt; script of my github-keygen &lt;https://github.com/github-keygen&gt; project. I wrote the first version of the wrapper there, and quickly extracted it as this module. So, here is it!</p>
<p>Last but not least, the pun &lt;https://en.wiktionary.org/wiki/sub-system#English&gt; in the package name is intended.</p> <h2>AUTHOR</h2>
<p>Olivier Mengué, &quot;dolmen@cpan.org&quot;.</p> <h2>CONTRIBUTORS</h2>
<p>Philippe Bruhat (BOOK &lt;https://metacpan.org/author/BOOK&gt;).</p>
<p>See the Git log &lt;https://github.com/dolmen/p5-System-Sub/commits/master&gt; for details.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright © 2012 Olivier Mengué.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
