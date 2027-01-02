---
title: "Event::ExecFlow(3)"
name: "event-execflow"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-execflow/"
description: "Event::ExecFlow – High level API for event-based execution flow control"
---

<p>Event::ExecFlow – High level API for event-based execution flow control</p> <h2>NOTE</h2>
<p>This is release has nearly no documentation yet. If you're interested in the details please contact the author.</p> <h2>ABSTRACT</h2>
<p>Event::ExecFlow provides a ligh level API for defining complex flow controls with asynchronous execution of external programs.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Event::ExecFlow;
  my $job = Event::ExecFlow::Job::Group-&gt;new (
    jobs =&gt; [
      Event::ExecFlow::Job::Command-&gt;new (
        name            =&gt; "transcode",
        title           =&gt; "Transcoding DVD title to OGG",
        command         =&gt; "transcode -i /dev/dvd ...",
        fetch_output    =&gt; 1,
        progress_max    =&gt; 4711, # number of frames
        progress_parser =&gt; sub {
          my ($job, $buffer) = @_;
          $job-&gt;set_progress_cnt($1) if $buffer =~ /\[\d+-(\d+)\]/;
          #-- or simply write this:
          #--   progress_parser =&gt; qr/\[\d+-(\d+)\]/,
        },
      ),
      Event::ExecFlow::Job::Code-&gt;new (
        name          =&gt; "checks",
        title         =&gt; "Do some checks",
        depends_on    =&gt; [ "transcode" ],
        code          =&gt; sub {
          my ($job) = @_;
          my $transcode = $job-&gt;get_group-&gt;get_job_by_name("transcode");
          if ( $transcode-&gt;get_output !~ /.../ ) {
            $job-&gt;set_error_message("XY check failed");
          }
          #-- this could be done easier as a post_callback added to
          #-- the "transcode" job above, but it's nevertheless a good
          #-- example for the 'Code' job type and shows how jobs can
          #-- interfere with each other.
        },
      ),
      Event::ExecFlow::Job::Command-&gt;new (
        title         =&gt; "Muxing OGG file",
        depends_on    =&gt; [ "checks" ],
        command       =&gt; "ogmmerge ...",
        no_progress   =&gt; 1,
      ),
    ],
  );
  #-- this inherits from Event::ExecFlow::Frontend
  my $frontend = Video::DVDRip::GUI::ExecFlow-&gt;new(...);
  $frontend-&gt;start_job($job);</code></pre><h2>DESCRIPTION</h2>
<p>Event::ExecFlow offers a high level API to declare jobs, which mainly execute external commands, parse their output to get progress or other status information, triggers actions when the command has been finished etc. Such jobs can be chained together in a recursive fashion to fulfill rather complex tasks which consist of many jobs.</p>
<p>Additionally it defines an extensible API for communication with the frontend application, which may be a written using Gtk2, Tk or Qt or is a simple text console program.</p>
<p>In case of Gtk2 a custom widget for displaying an Event::ExecFlow job plan, including progress updates, is shipped with the Gtk2::Ex::FormFactory package.</p> <h2>REQUIREMENTS</h2>
<p>Event::ExecFlow requires the follwing Perl modules:</p>

<pre>  AnyEvent           &gt;= 0.04
  Locale::TextDomain
  Test::More
</pre> <h2>INSTALLATION</h2>
<p>You get the latest installation tarballs and online documentation at this location:</p>

<pre>  http://www.exit1.org/Event-ExecFlow/
</pre>
<p>If your system meets the requirements mentioned above, installation is just:</p>

<pre>  perl Makefile.PL
  make test
  make install
</pre> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern at zyn dot de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2006 by Jörn Reder.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 122:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Jörn'. Assuming CP1252</dd>
</dl>
