---
title: "Log::Log4perl::Appender::Buffer(3)"
name: "log-log4perl-appender-buffer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-buffer/"
description: "Log::Log4perl::Appender::Buffer – Buffering Appender"
---

<p>Log::Log4perl::Appender::Buffer – Buffering Appender</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl qw(:easy);
    my $conf = qq(
    log4perl.category                  = DEBUG, Buffer
        # Regular Screen Appender
    log4perl.appender.Screen           = Log::Log4perl::Appender::Screen
    log4perl.appender.Screen.stdout    = 1
    log4perl.appender.Screen.layout    = PatternLayout
    log4perl.appender.Screen.layout.ConversionPattern = %d %p %c %m %n
        # Buffering appender, using the appender above as outlet
    log4perl.appender.Buffer               = Log::Log4perl::Appender::Buffer
    log4perl.appender.Buffer.appender      = Screen
    log4perl.appender.Buffer.trigger_level = ERROR
    );
    Log::Log4perl-&gt;init(\$conf);
    DEBUG("This message gets buffered.");
    INFO("This message gets buffered also.");
    # Time passes. Nothing happens. But then ...
    print "It's GO time!!!\n";
    ERROR("This message triggers a buffer flush.");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Log4perl::Appender::Buffer&quot; takes these arguments:</p>
<dl> 
<dt>&quot;appender&quot;</dt> 
<dd>Specifies the name of the appender it buffers messages for. The appender specified must be defined somewhere in the configuration file, not necessarily before the definition of &quot;Log::Log4perl::Appender::Buffer&quot;.</dd> 
<dt>&quot;max_messages&quot;</dt> 
<dd>Specifies the maximum number of messages the appender will hold in its ring buffer. &quot;max_messages&quot; is optional. By default, &quot;Log::Log4perl::Appender::Buffer&quot; will <i>not</i> limit the number of messages buffered. This might be undesirable in long-running processes accumulating lots of messages before a flush happens. If &quot;max_messages&quot; is set to a numeric value, &quot;Log::Log4perl::Appender::Buffer&quot; will displace old messages in its buffer to make room if the buffer is full.</dd> 
<dt>&quot;trigger_level&quot;</dt> 
<dd>If trigger_level is set to one of Log4perl's levels (see Log::Log4perl::Level), a &quot;trigger&quot; function will be defined internally to flush the buffer if a message with a priority of $level or higher comes along. This is just a convenience function. Defining  <pre>    log4perl.appender.Buffer.trigger_level = ERROR
    </pre> <p>is equivalent to creating a trigger function like</p>  <pre>    log4perl.appender.Buffer.trigger = sub {   \
        my($self, $params) = @_;               \
        return $params-&gt;{log4p_level} &gt;=       \
               $Log::Log4perl::Level::ERROR; }
    </pre> <p>See the next section for defining generic trigger functions.</p> </dd> 
<dt>&quot;trigger&quot;</dt> 
<dd>&quot;trigger&quot; holds a reference to a subroutine, which &quot;Log::Log4perl::Appender::Buffer&quot; will call on every incoming message with the same parameters as the appender's &quot;log()&quot; method:  <pre>        my($self, $params) = @_;
    </pre> <p>$params references a hash containing the message priority (key &quot;l4p_level&quot;), the message category (key &quot;l4p_category&quot;) and the content of the message (key &quot;message&quot;).</p> <p>If the subroutine returns 1, it will trigger a flush of buffered messages.</p> <p>Shortcut</p> </dd>
</dl> <h2>DEVELOPMENT NOTES</h2>
<p>&quot;Log::Log4perl::Appender::Buffer&quot; is a <i>composite</i> appender. Unlike other appenders, it doesn't log any messages, it just passes them on to its attached sub-appender. For this reason, it doesn't need a layout (contrary to regular appenders). If it defines none, messages are passed on unaltered.</p>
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
