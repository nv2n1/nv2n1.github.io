---
title: "Log::Log4perl::Appender::Limit(3)"
name: "log-log4perl-appender-limit"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-limit/"
description: "Log::Log4perl::Appender::Limit – Limit message delivery via block period"
---

<p>Log::Log4perl::Appender::Limit – Limit message delivery via block period</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl qw(:easy);
    my $conf = qq(
      log4perl.category = WARN, Limiter
    
          # Email appender
      log4perl.appender.Mailer          = Log::Dispatch::Email::MailSend
      log4perl.appender.Mailer.to       = drone\@pageme.com
      log4perl.appender.Mailer.subject  = Something's broken!
      log4perl.appender.Mailer.buffered = 0
      log4perl.appender.Mailer.layout   = PatternLayout
      log4perl.appender.Mailer.layout.ConversionPattern=%d %m %n
          # Limiting appender, using the email appender above
      log4perl.appender.Limiter              = Log::Log4perl::Appender::Limit
      log4perl.appender.Limiter.appender     = Mailer
      log4perl.appender.Limiter.block_period = 3600
    );
    Log::Log4perl-&gt;init(\$conf);
    WARN("This message will be sent immediately.");
    WARN("This message will be delayed by one hour.");
    sleep(3601);
    WARN("This message plus the last one will be sent now, separately.");</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>&quot;appender&quot;</dt> 
<dd>Specifies the name of the appender used by the limiter. The appender specified must be defined somewhere in the configuration file, not necessarily before the definition of &quot;Log::Log4perl::Appender::Limit&quot;.</dd> 
<dt>&quot;block_period&quot;</dt> 
<dd>Period in seconds between delivery of messages. If messages arrive in between, they will be either saved (if &quot;accumulate&quot; is set to a true value) or discarded (if &quot;accumulate&quot; isn't set).</dd> 
<dt>&quot;persistent&quot;</dt> 
<dd>File name in which &quot;Log::Log4perl::Appender::Limit&quot; persistently stores delivery times. If omitted, the appender will have no recollection of what happened when the program restarts.</dd> 
<dt>&quot;max_until_flushed&quot;</dt> 
<dd>Maximum number of accumulated messages. If exceeded, the appender flushes all messages, regardless if the interval set in &quot;block_period&quot; has passed or not. Don't mix with &quot;max_until_discarded&quot;.</dd> 
<dt>&quot;max_until_discarded&quot;</dt> 
<dd>Maximum number of accumulated messages. If exceeded, the appender will simply discard additional messages, waiting for &quot;block_period&quot; to expire to flush all accumulated messages. Don't mix with &quot;max_until_flushed&quot;.</dd> 
<dt>&quot;appender_method_on_flush&quot;</dt> 
<dd>Optional method name to be called on the appender attached to the limiter when messages are flushed. For example, to have the sample code in the SYNOPSIS section bundle buffered emails into one, change the mailer's &quot;buffered&quot; parameter to 1 and set the limiters &quot;appender_method_on_flush&quot; value to the string &quot;flush&quot;:  <pre>      log4perl.category = WARN, Limiter
    
          # Email appender
      log4perl.appender.Mailer          = Log::Dispatch::Email::MailSend
      log4perl.appender.Mailer.to       = drone\@pageme.com
      log4perl.appender.Mailer.subject  = Something's broken!
      log4perl.appender.Mailer.buffered = 1
      log4perl.appender.Mailer.layout   = PatternLayout
      log4perl.appender.Mailer.layout.ConversionPattern=%d %m %n
          # Limiting appender, using the email appender above
      log4perl.appender.Limiter              = Log::Log4perl::Appender::Limit
      log4perl.appender.Limiter.appender     = Mailer
      log4perl.appender.Limiter.block_period = 3600
      log4perl.appender.Limiter.appender_method_on_flush = flush
    </pre> <p>This will cause the mailer to buffer messages and wait for &quot;flush()&quot; to send out the whole batch. The limiter will then call the appender's &quot;flush()&quot; method when it's own buffer gets flushed out.</p> </dd>
</dl>
<p>If the appender attached to &quot;Limit&quot; uses &quot;PatternLayout&quot; with a timestamp specifier, you will notice that the message timestamps are reflecting the original log event, not the time of the message rendering in the attached appender. Major trickery has been applied to accomplish this (Cough!).</p> <h2>DEVELOPMENT NOTES</h2>
<p>&quot;Log::Log4perl::Appender::Limit&quot; is a <i>composite</i> appender. Unlike other appenders, it doesn't log any messages, it just passes them on to its attached sub-appender. For this reason, it doesn't need a layout (contrary to regular appenders). If it defines none, messages are passed on unaltered.</p>
<p>Custom filters are also applied to the composite appender only. They are <i>not</i> applied to the sub-appender. Same applies to appender thresholds. This behaviour might change in the future.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
