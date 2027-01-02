---
title: "Term::Filter(3)"
name: "term-filter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-filter/"
description: "Term::Filter – Run an interactive terminal session, filtering the input and output"
---

<p>Term::Filter – Run an interactive terminal session, filtering the input and output</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Term::Filter;
  use Moose;
  with 'Term::Filter';
  sub munge_input {
      my $self = shift;
      my ($got) = @_;
      $got =~ s/\ce/E-  Elbereth\n/g;
      $got;
  }
  sub munge_output {
      my $self = shift;
      my ($got) = @_;
      $got =~ s/(Elbereth)/\e[35m$1\e[m/g;
      $got;
  }
  My::Term::Filter-&gt;new-&gt;run('nethack');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a Moose role which implements running a program in a pty while being able to filter the data that goes into and out of it. This can be used to alter the inputs and outputs of a terminal based program (as in the &quot;SYNOPSIS&quot;), or to intercept the data going in or out to record it or rebroadcast it (App::Ttyrec or App::Termcast, for instance).</p>
<p>This role is intended to be consumed by a class which implements its callbacks as methods; for a simpler callback-based API, you may want to use Term::Filter::Callback instead.</p> <h2>ATTRIBUTES</h2> <h3>input</h3>
<p>The input filehandle to attach to the pty's input. Defaults to STDIN.</p> <h3>output</h3>
<p>The output filehandle to attach the pty's output to. Defaults to STDOUT.</p> <h3>pty</h3>
<p>The IO::Pty::Easy object that the subprocess will be run under. Defaults to a newly created instance.</p> <h2>METHODS</h2> <h3>input_handles</h3>
<p>Returns the filehandles which will be monitored for reading. This list defaults to &quot;input&quot; and &quot;pty&quot;.</p> <h3>add_input_handle($fh)</h3>
<p>Add an input handle to monitor for reading. After calling this method, the &quot;read&quot; callback will be called with $fh as an argument whenever data is available to be read from $fh.</p> <h3>remove_input_handle($fh)</h3>
<p>Remove $fh from the list of input handles being watched for reading.</p> <h3>run(@cmd)</h3>
<p>Run the command specified by @cmd, as though via &quot;system&quot;. The callbacks that have been defined will be called at the appropriate times, to allow for manipulating the data that is sent or received.</p> <h2>CALLBACKS</h2>
<p>The following methods may be defined to interact with the subprocess:</p>
<dl> 
<dt>setup</dt> 
<dd>Called when the process has just been started. The parameters to &quot;run&quot; are passed to this callback.</dd> 
<dt>cleanup</dt> 
<dd>Called when the process terminates. Will not be called if &quot;setup&quot; is never run (for instance, if the process fails to start).</dd> 
<dt>munge_input</dt> 
<dd>Called whenever there is new data coming from the &quot;input&quot; handle, before it is passed to the pty. Must return the data to send to the pty (and the default implementation does this), but can do other things with the data as well.</dd> 
<dt>munge_output</dt> 
<dd>Called whenever the process running on the pty has produced new data, before it is passed to the &quot;output&quot; handle. Must return the data to send to the &quot;output&quot; handle (and the default implementation does this), but can do other things with the data as well.</dd> 
<dt>read</dt> 
<dd>Called when a filehandle other than &quot;input&quot; or &quot;pty&quot; has data available (so will never be called unless you call &quot;add_input_handle&quot; to register your handle with the event loop). Receives the handle with data available as its only argument.</dd> 
<dt>read_error</dt> 
<dd>Called when an exception state is detected in any handle in &quot;input_handles&quot; (including the default ones). Receives the handle with the exception state as its only argument.</dd> 
<dt>winch</dt> 
<dd>Called whenever the parent process receives a &quot;SIGWINCH&quot; signal, after it propagates that signal to the subprocess. &quot;SIGWINCH&quot; is sent to a process running on a terminal whenever the dimensions of that terminal change. This callback can be used to update any other handles watching the subprocess about the new terminal size.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs through RT: email &quot;bug-term-filter at rt.cpan.org&quot;, or browse to &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Term-Filter&gt;.</p> <h2>SEE ALSO</h2>
<p>IO::Pty::Easy</p>
<p>App::Termcast</p>
<p>App::Ttyrec</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc Term::Filter
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Term-Filter&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Term-Filter&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Term-Filter&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Term-Filter&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy at tozt dot net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
