---
title: "Object::Remote::Logging::Logger(3)"
name: "object-remote-logging-logger"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-remote-logging-logger/"
description: "Object::Remote::Logging::Logger – Format and output a log message"
---

<p>Object::Remote::Logging::Logger – Format and output a log message</p> <h2>SYNOPSIS</h2>
<pre><code>  use Object::Remote::Logging::Logger;
  use Object::Remote::Logging qw( router arg_levels );
  my $app_output = Object::Remote::Logging::Logger-&gt;new(
    level_names =&gt; arg_levels, format =&gt; '%t %s',
    min_level =&gt; 'verbose', max_level =&gt; 'info',
  );
  #Selector method can return 0 or more logger
  #objects that will receive the messages
  my $selector = sub {
    my ($generating_package, $metadata) = @_;
    return unless $metadata-&gt;{exporter} eq 'App::Logging::Subclass';
    return $app_output;
  };
  #true value as second argument causes the selector
  #to be stored with a weak reference
  router-&gt;connect($selector, 1);
  #disconnect the selector from the router
  undef($selector);
  #router will hold this logger forever
  #and send it all log messages
  router-&gt;connect(Object::Remote::Logging::Logger-&gt;new(
    level_names =&gt; arg_levels, format =&gt; '%s at %f line %i, log level: %l'
    min_level =&gt; 'warn', max_level =&gt; 'error',
  ));</code></pre><h2>DESCRIPTION</h2>
<p>This class receives log messages from an instance of Object::Remote::Logging::Router, formats them according to configuration, and then outputs them to STDERR. In between the router and the logger is a selector method which inspects the log message metadata and can return 0 or more loggers that should receive the log message.</p> <h2>USAGE</h2>
<p>A logger object receives the log messages that are generated and converts them to formatted log entries then displays them to the end user. Each logger has a set of active log levels and will only output a log entry if the log message is at an active log level.</p>
<p>To gain access to the stream of log messages a connection is made to the log router. A logger can directly connect to the router and receive an unfiltered stream of log messages or a selector closure can be used instead. The selector will be executed for each log message with the message metadata and returns a list of 0 or more loggers that should receive the log message. When the selector is executed the first argument is the name of the package that generated the log message and the second argument is a hash reference containing the message metadata.</p> <h2>METADATA</h2>
<p>The message metadata is a hash reference with the following keys:</p>
<dl> 
<dt>message_level</dt> 
<dd>Name of the log level of the message.</dd> 
<dt>exporter</dt> 
<dd>Package name of the logging API that was used to generate the log message.</dd> 
<dt>caller_package</dt> 
<dd>Name of the package that generated the log message.</dd> 
<dt>method</dt> 
<dd>Name of the method the message was generated inside of.</dd> 
<dt>timestamp</dt> 
<dd>Unix time of the message generation.</dd> 
<dt>pid</dt> 
<dd>Process id of the Perl interpreter the message was generated in.</dd> 
<dt>hostname</dt> 
<dd>Hostname of the system where the message was generated.</dd> 
<dt>filename</dt> 
<dd>Name of the file the message was generated in.</dd> 
<dt>line</dt> 
<dd>Line of the source file the message was generated at.</dd> 
<dt>object_remote</dt> 
<dd>This is a reference to another hash that contains the Object::Remote specific information. The keys are</dd>
</dl> <dl> 
<dt>connection_id</dt> 
<dd>If the log message was generated on a remote Perl interpreter then the Object::Remote::Connection id of that interpreter will be available here.</dd>
</dl>  <h2>ATTRIBUTES</h2>
<dl> 
<dt>level_names</dt> 
<dd>This is a required attribute. Must be an array ref with the list of log level names in it. The list must be ordered with the lowest level as element 0 and the highest level as the last element. There is no default value.</dd> 
<dt>min_level</dt> 
<dd>The lowest log level that will be output by the logger. There is no default value.</dd> 
<dt>max_level</dt> 
<dd>The highest log level that will be output by the logger. The default value is the highest level present in level_names.</dd> 
<dt>format</dt> 
<dd>The printf style format string to use when rendering the log message. The following sequences are significant:</dd>
</dl> <dl> 
<dt>%l</dt> 
<dd>Level name that the log message was generated at.</dd> 
<dt>%s</dt> 
<dd>Log message rendered into a string with a leading space before any additional lines in a multiple line message.</dd> 
<dt>%t</dt> 
<dd>Time the log message was generated rendered into a string. The time value is taken from the Perl interpreter that generated the log message; it is not the time that the logger received the log message on the local interpreter if the log message was forwarded.</dd> 
<dt>%r</dt> 
<dd>Object::Remote connection information rendered into a string.</dd> 
<dt>%c</dt> 
<dd>Package name of the logging API that was used to generate the log message.</dd> 
<dt>%p</dt> 
<dd>Name of the package that generated the log message.</dd> 
<dt>%m</dt> 
<dd>Method name that generated the log message.</dd> 
<dt>%f</dt> 
<dd>Filename that the log message was generated in.</dd> 
<dt>%i</dt> 
<dd>Line number the log message was generated at.</dd> 
<dt>%h</dt> 
<dd>Hostname the log message was generated on.</dd> 
<dt>%P</dt> 
<dd>Process id of the Perl interpreter that generated the log message.</dd> 
<dt>%%</dt> 
<dd>A literal %.</dd> 
<dt>%n</dt> 
<dd>A newline.</dd>
</dl>
