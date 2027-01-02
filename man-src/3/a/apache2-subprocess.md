---
title: "Apache2::SubProcess(3)"
name: "apache2-subprocess"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-subprocess/"
description: "Apache2::SubProcess – Executing SubProcesses under mod_perl"
---

<p>Apache2::SubProcess -- Executing SubProcesses under mod_perl</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::SubProcess ();
  
  use Config;
  use constant PERLIO_IS_ENABLED =&gt; $Config{useperlio};
  
  # pass @ARGV / read from the process
  $command = "/tmp/argv.pl";
  @argv = qw(foo bar);
  $out_fh = $r-&gt;spawn_proc_prog($command, \@argv);
  $output = read_data($out_fh);
  
  # pass environment / read from the process
  $command = "/tmp/env.pl";
  $r-&gt;subprocess_env-&gt;set(foo =&gt; "bar");
  $out_fh = $r-&gt;spawn_proc_prog($command);
  $output = read_data($out_fh);
  
  # write to/read from the process
  $command = "/tmp/in_out_err.pl";
  ($in_fh, $out_fh, $err_fh) = $r-&gt;spawn_proc_prog($command);
  print $in_fh "hello\n";
  $output = read_data($out_fh);
  $error  = read_data($err_fh);
  
  # helper function to work w/ and w/o perlio-enabled Perl
  sub read_data {
      my ($fh) = @_;
      my $data;
      if (PERLIO_IS_ENABLED || IO::Select-&gt;new($fh)-&gt;can_read(10)) {
          $data = &lt;$fh&gt;;
      }
      return defined $data ? $data : '';
  }
  
  # pass @ARGV but don't ask for any communication channels
  $command = "/tmp/argv.pl";
  @argv = qw(foo bar);
  $r-&gt;spawn_proc_prog($command, \@argv);</code></pre><h2>Description</h2>
<p>&quot;Apache2::SubProcess&quot; provides the Perl API for running and communicating with processes spawned from mod_perl handlers.</p>
<p>At the moment it's possible to spawn only external program in a new process. It's possible to provide other interfaces, e.g. executing a sub-routine reference (via &quot;B::Deparse&quot;) and may be spawn a new program in a thread (since the APR api includes API for spawning threads, e.g. that's how it's running mod_cgi on win32).</p> <h2>API</h2> <h3>&quot;spawn_proc_prog&quot;</h3>
<p>Spawn a sub-process and return STD communication pipes:</p>

<pre>                               $r-&gt;spawn_proc_prog($command);
                               $r-&gt;spawn_proc_prog($command, \@argv);
  $out_fh                    = $r-&gt;spawn_proc_prog($command);
  $out_fh                    = $r-&gt;spawn_proc_prog($command, \@argv);
  ($in_fh, $out_fh, $err_fh) = $r-&gt;spawn_proc_prog($command);
  ($in_fh, $out_fh, $err_fh) = $r-&gt;spawn_proc_prog($command, \@argv);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $command ( string )</dt> 
<dd>The command to be $exec()'ed.</dd> 
<dt>opt arg2: &quot;\@argv&quot; ( ARRAY ref )</dt> 
<dd>A reference to an array of arguments to be passed to the process as the process' &quot;ARGV&quot;.</dd> 
<dt>ret: ...</dt> 
<dd>In VOID context returns no filehandles (all std streams to the spawned process are closed). <p>In SCALAR context returns the output filehandle of the spawned process (the in and err std streams to the spawned process are closed).</p> <p>In LIST context returns the input, outpur and error filehandles of the spawned process.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>It's possible to pass environment variables as well, by calling:</p>

<pre>  $r-&gt;subprocess_env-&gt;set($key =&gt; $value);
</pre>
<p>before spawning the subprocess.</p>
<p>There is an issue with reading from the read filehandle ($in_fh)):</p>
<p>A pipe filehandle returned under perlio-disabled Perl needs to call <b>select()</b> if the other end is not fast enough to send the data, since the read is non-blocking.</p>
<p>A pipe filehandle returned under perlio-enabled Perl on the other hand does the <b>select()</b> internally, because it's really a filehandle opened via &quot;:APR&quot; layer, which internally uses APR to communicate with the pipe. The way APR is implemented Perl's <b>select()</b> cannot be used with it (mainly because <b>select()</b> wants <b>fileno()</b> and APR is a crossplatform implementation which hides the internal datastructure).</p>
<p>Therefore to write a portable code, you want to use select for perlio-disabled Perl and do nothing for perlio-enabled Perl, hence you can use something similar to the read_data() wrapper shown in the Synopsis section.</p>
<p>Several examples appear in the Synopsis section.</p>
<p>spawn_proc_prog() is similar to fork(), but provides you a better framework to communicate with that process and handles the cleanups for you. But that means that just like fork() it gives you a different process, so you don't use the current Perl interpreter in that new process. If you try to use that method or fork to run a high-performance parallel processing you should look elsewhere. You could try Perl threads, but they are <b>very</b> expensive to start if you have a lot of things loaded into memory (since perl_clone() dups almost everything in the perl land, but the opcode tree). In the mod_perl &quot;paradigm&quot; this is much more expensive than fork, since normally most of the time we have lots of perl things loaded into memory. Most likely the best solution here is to offload the job to PPerl or some other daemon, with the only added complexity of communication.</p>
<p>To spawn a completely independent process, which will be able to run after Apache has been shutdown and which won't prevent Apache from restarting (releasing the ports Apache is listening to) call <b>spawn_proc_prog()</b> in a void context and make the script detach and close/reopen its communication streams. For example, spawn a process as:</p>

<pre>  use Apache2::SubProcess ();
  $r-&gt;spawn_proc_prog ('/path/to/detach_script.pl', $args);
</pre>
<p>and the <i>/path/to/detach_script.pl</i> contents are:</p>

<pre>  # file:detach_script.pl
  #!/usr/bin/perl -w
  use strict;
  use warnings;
  
  use POSIX 'setsid';
  
  chdir '/'                or die &quot;Can't chdir to /: $!&quot;;
  open STDIN, '/dev/null'  or die &quot;Can't read /dev/null: $!&quot;;
  open STDOUT, '+&gt;&gt;', '/path/to/apache/error_log'
      or die &quot;Can't write to /dev/null: $!&quot;;
  open STDERR, '&gt;&amp;STDOUT'  or die &quot;Can't dup stdout: $!&quot;;
  setsid or die &quot;Can't start a new session: $!&quot;;
  
  # run your code here or call exec to another program
</pre>
<p>reopening (or closing) the STD streams and called setsid() makes sure that the process is now fully detached from Apache and has a life of its own. chdir() ensures that no partition is tied, in case you need to remount it.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
