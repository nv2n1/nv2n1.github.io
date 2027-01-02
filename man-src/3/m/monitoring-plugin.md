---
title: "Monitoring::Plugin(3)"
name: "monitoring-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin/"
description: "Monitoring::Plugin – A family of perl modules to streamline writing Naemon, Nagios, Icinga or Shinken (and compatible) plugins."
---

<p>Monitoring::Plugin – A family of perl modules to streamline writing Naemon, Nagios, Icinga or Shinken (and compatible) plugins.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Constants OK, WARNING, CRITICAL, and UNKNOWN are exported by default
   # See also Monitoring::Plugin::Functions for a functional interface
   use Monitoring::Plugin;
   # Constructor
   $np = Monitoring::Plugin-&gt;new;                               # OR
   $np = Monitoring::Plugin-&gt;new( shortname =&gt; "PAGESIZE" );    # OR
   # use Monitoring::Plugin::Getopt to process the @ARGV command line options:
   #   --verbose, --help, --usage, --timeout and --host are defined automatically.
   $np = Monitoring::Plugin-&gt;new(
     usage =&gt; "Usage: %s [ -v|--verbose ]  [-H &lt;host&gt;] [-t &lt;timeout&gt;] "
       . "[ -c|--critical=&lt;threshold&gt; ] [ -w|--warning=&lt;threshold&gt; ]",
   );
   # add valid command line options and build them into your usage/help documentation.
   $np-&gt;add_arg(
     spec =&gt; 'warning|w=s',
     help =&gt; '-w, --warning=INTEGER:INTEGER .  See '
       . 'https://www.monitoring-plugins.org/doc/guidelines.html#THRESHOLDFORMAT '
       . 'for the threshold format. ',
   );
   # Parse @ARGV and process standard arguments (e.g. usage, help, version)
   $np-&gt;getopts;
   # Exit/return value methods - plugin_exit( CODE, MESSAGE ),
   #                             plugin_die( MESSAGE, [CODE])
   $page = retrieve_page($page1)
       or $np-&gt;plugin_exit( UNKNOWN, "Could not retrieve page" );
       # Return code: 3;
       #   output: PAGESIZE UNKNOWN - Could not retrieve page
   test_page($page)
       or $np-&gt;plugin_exit( CRITICAL, "Bad page found" );
   # plugin_die() is just like plugin_exit(), but return code defaults
   #   to UNKNOWN
   $page = retrieve_page($page2)
     or $np-&gt;plugin_die( "Could not retrieve page" );
     # Return code: 3;
     #   output: PAGESIZE UNKNOWN - Could not retrieve page
   # Threshold methods
   $code = $np-&gt;check_threshold(
     check =&gt; $value,
     warning =&gt; $warning_threshold,
     critical =&gt; $critical_threshold,
   );
   $np-&gt;plugin_exit( $code, "Threshold check failed" ) if $code != OK;
   # Message methods
   #   add_message( CODE, $message ); check_messages()
   for (@collection) {
     if (m/Error/) {
       $np-&gt;add_message( CRITICAL, $_ );
     } else {
       $np-&gt;add_message( OK, $_ );
     }
   }
   ($code, $message) = $np-&gt;check_messages();
   plugin_exit( $code, $message );
   # If any items in collection matched m/Error/, returns CRITICAL and
   #   the joined set of Error messages; otherwise returns OK and the
   #   joined set of ok messages
   # Perfdata methods
   $np-&gt;add_perfdata(
     label =&gt; "size",
     value =&gt; $value,
     uom =&gt; "kB",
     threshold =&gt; $threshold,
   );
   $np-&gt;add_perfdata( label =&gt; "time", ... );
   $np-&gt;plugin_exit( OK, "page size at http://... was ${value}kB" );
   # Return code: 0;
   #   output: PAGESIZE OK - page size at http://... was 36kB \
   #   | size=36kB;10:25;25: time=...</code></pre><h2>DESCRIPTION</h2>
<p>Monitoring::Plugin and its associated Monitoring::Plugin::* modules are a family of perl modules to streamline writing Monitoring plugins. The main end user modules are Monitoring::Plugin, providing an object-oriented interface to the entire Monitoring::Plugin::* collection, and Monitoring::Plugin::Functions, providing a simpler functional interface to a useful subset of the available functionality.</p>
<p>The purpose of the collection is to make it as simple as possible for developers to create plugins that conform the Monitoring Plugin guidelines (https://www.monitoring-plugins.org/doc/guidelines.html).</p> <h3>EXPORTS</h3>
<p>Nagios status code constants are exported by default:</p>

<pre>    OK
    WARNING
    CRITICAL
    UNKNOWN
    DEPENDENT
</pre>
<p>The following variables are also exported on request:</p>
<dl> 
<dt>%ERRORS</dt> 
<dd>A hash mapping error strings (&quot;CRITICAL&quot;, &quot;UNKNOWN&quot;, etc.) to the corresponding status code.</dd> 
<dt>%STATUS_TEXT</dt> 
<dd>A hash mapping status code constants (OK, WARNING, CRITICAL, etc.) to the corresponding error string (&quot;OK&quot;, &quot;WARNING, &quot;CRITICAL&quot;, etc.) i.e. the reverse of %ERRORS.</dd>
</dl> <h3>CONSTRUCTOR</h3>
<pre>        Monitoring::Plugin-&gt;new;
        Monitoring::Plugin-&gt;new( shortname =&gt; 'PAGESIZE' );
        Monitoring::Plugin-&gt;new(
                usage =&gt; &quot;Usage: %s [ -v|--verbose ]  [-H &lt;host&gt;] [-t &lt;timeout&gt;]
                     [ -c|--critical=&lt;critical threshold&gt; ] [ -w|--warning=&lt;warning threshold&gt; ]  &quot;,
                version =&gt; $VERSION,
                blurb   =&gt; $blurb,
                extra   =&gt; $extra,
                url     =&gt; $url,
                license =&gt; $license,
                plugin  =&gt; basename $0,
                timeout =&gt; 15,
        );
</pre>
<p>Instantiates a new Monitoring::Plugin object. Accepts the following named arguments:</p>
<dl> 
<dt>shortname</dt> 
<dd>The 'shortname' for this plugin, used as the first token in the plugin output by the various exit methods. Default: uc basename $0.</dd> 
<dt>usage (&quot;Usage: %s --foo --bar&quot;)</dt> 
<dd>Passing a value for the <b>usage()</b> argument makes Monitoring::Plugin instantiate its own &quot;Monitoring::Plugin::Getopt&quot; object so you can start doing command line argument processing. See &quot;CONSTRUCTOR&quot; in Monitoring::Plugin::Getopt for more about &quot;usage&quot; and the following options:</dd> 
<dt>version</dt> 
 
<dt>url</dt> 
 
<dt>blurb</dt> 
 
<dt>license</dt> 
 
<dt>extra</dt> 
 
<dt>plugin</dt> 
 
<dt>timeout</dt> 

</dl> <h3>GETTER/SETTER</h3>
<p>The following internal variables can be retrieved or set by calling a method with the respective name. Expect for &quot;shortname&quot;, don't change values unless you know what you're doing.</p>
<p>Examples:</p>

<pre>  use Data::Dumper;
  print Dumper($plugin-&gt;perfdata);
  $plugin-&gt;shortname('DifferentName');
</pre>
<dl> 
<dt>shortname</dt> 
 
<dt>perfdata</dt> 
 
<dt>messages</dt> 
 
<dt>opts</dt> 
 
<dt>threshold</dt> 

</dl> <h3>OPTION HANDLING METHODS</h3>
<p>&quot;Monitoring::Plugin&quot; provides these methods for accessing the functionality in &quot;Monitoring::Plugin::Getopt&quot;.</p>
<dl> 
<dt>add_arg</dt> 
<dd>Examples:  <pre>  # Define --hello argument (named parameters)
  $plugin-&gt;add_arg(
    spec =&gt; 'hello=s',
    help =&gt; &quot;--hello\n   Hello string&quot;,
    required =&gt; 1,
  );
  # Define --hello argument (positional parameters)
  #   Parameter order is 'spec', 'help', 'default', 'required?'
  $plugin-&gt;add_arg('hello=s', &quot;--hello\n   Hello string&quot;, undef, 1);
    </pre> <p>See &quot;ARGUMENTS&quot; in Monitoring::Plugin::Getopt for more details.</p> </dd> 
<dt><b>getopts()</b></dt> 
<dd>Parses and processes the command line options you've defined, automatically doing the right thing with help/usage/version arguments. <p>See &quot;GETOPTS&quot; in Monitoring::Plugin::Getopt for more details.</p> </dd> 
<dt><b>opts()</b></dt> 
<dd>Assuming you've instantiated it by passing 'usage' to <b>new()</b>, <b>opts()</b> returns the Monitoring::Plugin object's &quot;Monitoring::Plugin::Getopt&quot; object, with which you can do lots of great things. <p>E.g.</p>  <pre>  if ( $plugin-&gt;opts-&gt;verbose ) {
          print &quot;yah yah YAH YAH YAH!!!&quot;;
  }
  # start counting down to timeout
  alarm $plugin-&gt;opts-&gt;timeout;
  your_long_check_step_that_might_time_out();
  # access any of your custom command line options,
  # assuming you've done these steps above:
  #   $plugin-&gt;add_arg('my_argument=s', '--my_argument [STRING]');
  #   $plugin-&gt;getopts;
  print $plugin-&gt;opts-&gt;my_argument;
    </pre> <p>Again, see Monitoring::Plugin::Getopt.</p> </dd>
</dl> <h3>EXIT METHODS</h3>
<dl> 
<dt>plugin_exit( &lt;CODE&gt;, $message )</dt> 
<dd>Exit with return code CODE, and a standard nagios message of the form &quot;SHORTNAME CODE - $message&quot;.</dd> 
<dt>nagios_exit( &lt;CODE&gt;, $message )</dt> 
<dd>Alias for <b>plugin_exit()</b>. Deprecated.</dd> 
<dt>plugin_die( $message, [&lt;CODE&gt;] )</dt> 
<dd>Same as <b>plugin_exit()</b>, except that CODE is optional, defaulting to UNKNOWN. NOTE: exceptions are not raised by default to calling code. Set $_use_die flag if this functionality is required (see test code).</dd> 
<dt>nagios_die( $message, [&lt;CODE&gt;] )</dt> 
<dd>Alias for <b>plugin_die()</b>. Deprecated.</dd> 
<dt>die( $message, [&lt;CODE&gt;] )</dt> 
<dd>Alias for <b>plugin_die()</b>. Deprecated.</dd> 
<dt>max_state, max_state_alt</dt> 
<dd>These are wrapper function for Monitoring::Plugin::Functions::max_state and Monitoring::Plugin::Functions::max_state_alt.</dd>
</dl> <h3>THRESHOLD METHODS</h3>
<p>These provide a top level interface to the &quot;Monitoring::Plugin::Threshold&quot; module; for more details, see Monitoring::Plugin::Threshold and Monitoring::Plugin::Range.</p>
<dl> 
<dt>check_threshold( $value )</dt> 
 
<dt>check_threshold( check =&gt; $value, warning =&gt; $warn, critical =&gt; $crit )</dt> 
<dd>Evaluates $value against the thresholds and returns OK, CRITICAL, or WARNING constant. The thresholds may be: <p>1. explicitly set by passing 'warning' and/or 'critical' parameters to <br/> check_threshold(), or,</p> <p>2. explicitly set by calling set_thresholds() before check_threshold(), or,</p> <p>3. implicitly set by command-line parameters -w, -c, --critical or <br/> --warning, if you have run &quot;$plugin-&gt;getopts()&quot;.</p> <p>You can specify $value as an array of values and each will be checked against the thresholds.</p> <p>The return value is ready to pass to C &lt;plugin_exit&gt;, e . g .,</p>  <pre>  $p-&gt;plugin_exit(
        return_code =&gt; $p-&gt;check_threshold($result),
        message     =&gt; &quot; sample result was $result&quot;
  );
    </pre> </dd> 
<dt>set_thresholds(warning =&gt; &quot;10:25&quot;, critical =&gt; &quot;~:25&quot;)</dt> 
<dd>Sets the acceptable ranges and creates the plugin's Monitoring::Plugins::Threshold object. See https://www.monitoring-plugins.org/doc/guidelines.html#THRESHOLDFORMAT for details and examples of the threshold format.</dd> 
<dt><b>threshold()</b></dt> 
<dd>Returns the object's &quot;Monitoring::Plugin::Threshold&quot; object, if it has been defined by calling <b>set_thresholds()</b>. You can pass a new Threshold object to it to replace the old one too, but you shouldn't need to do that from a plugin script.</dd>
</dl> <h3>MESSAGE METHODS</h3>
<p>add_messages and check_messages are higher-level convenience methods to add and then check a set of messages, returning an appropriate return code and/or result message. They are equivalent to maintaining a set of @critical, @warning, and and @ok message arrays (add_message), and then doing a final if test (check_messages) like this:</p>

<pre>  if (@critical) {
    plugin_exit( CRITICAL, join(' ', @critical) );
  }
  elsif (@warning) {
    plugin_exit( WARNING, join(' ', @warning) );
  }
  else {
    plugin_exit( OK, join(' ', @ok) );
  }
</pre>
<dl> 
<dt>add_message( &lt;CODE&gt;, $message )</dt> 
<dd>Add a message with CODE status to the object. May be called multiple times. The messages added are checked by check_messages, following. <p>Only CRITICAL, WARNING, and OK are accepted as valid codes.</p> </dd> 
<dt><b>check_messages()</b></dt> 
<dd>Check the current set of messages and return an appropriate nagios return code and/or a result message. In scalar context, returns only a return code; in list context returns both a return code and an output message, suitable for passing directly to <b>plugin_exit()</b> e.g.  <pre>    $code = $np-&gt;check_messages;
    ($code, $message) = $np-&gt;check_messages;
    </pre> <p>check_messages returns CRITICAL if any critical messages are found, WARNING if any warning messages are found, and OK otherwise. The message returned in list context defaults to the joined set of error messages; this may be customised using the arguments below.</p> <p>check_messages accepts the following named arguments (none are required):</p> </dd>
</dl> <dl> 
<dt>join =&gt; SCALAR</dt> 
<dd>A string used to join the relevant array to generate the message string returned in list context i.e. if the 'critical' array @crit is non-empty, check_messages would return:  <pre>    join( $join, @crit )
    </pre> <p>as the result message. Default: ' ' (space).</p> </dd> 
<dt>join_all =&gt; SCALAR</dt> 
<dd>By default, only one set of messages are joined and returned in the result message i.e. if the result is CRITICAL, only the 'critical' messages are included in the result; if WARNING, only the 'warning' messages are included; if OK, the 'ok' messages are included (if supplied) i.e. the default is to return an 'errors-only' type message. <p>If join_all is supplied, however, it will be used as a string to join the resultant critical, warning, and ok messages together i.e. all messages are joined and returned.</p> </dd> 
<dt>critical =&gt; ARRAYREF</dt> 
<dd>Additional critical messages to supplement any passed in via <b>add_message()</b>.</dd> 
<dt>warning =&gt; ARRAYREF</dt> 
<dd>Additional warning messages to supplement any passed in via <b>add_message()</b>.</dd> 
<dt>ok =&gt; ARRAYREF | SCALAR</dt> 
<dd>Additional ok messages to supplement any passed in via <b>add_message()</b>.</dd>
</dl>  <h3>PERFORMANCE DATA METHODS</h3>
<dl> 
<dt>add_perfdata( label =&gt; &quot;size&quot;, value =&gt; $value, uom =&gt; &quot;kB&quot;, threshold =&gt; $threshold )</dt> 
<dd>Add a set of performance data to the object. May be called multiple times. The performance data is included in the standard plugin output messages by the various exit methods. <p>See the Monitoring::Plugin::Performance documentation for more information on performance data and the various field definitions, as well as the relevant section of the Monitoring Plugin guidelines (https://www.monitoring-plugins.org/doc/guidelines.html#AEN202).</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>&quot;Enough talk! Show me some examples!&quot;</p>
<p>See the file 'check_stuff.pl' in the 't' directory included with the Monitoring::Plugin distribution for a complete working example of a plugin script.</p> <h2>VERSIONING</h2>
<p>The Monitoring::Plugin::* modules are currently experimental and so the interfaces may change up until Monitoring::Plugin hits version 1.0, although every attempt will be made to keep them as backwards compatible as possible.</p> <h2>SEE ALSO</h2>
<p>See Monitoring::Plugin::Functions for a simple functional interface to a subset of the available Monitoring::Plugin functionality.</p>
<p>See also Monitoring::Plugin::Getopt, Monitoring::Plugin::Range, Monitoring::Plugin::Performance, Monitoring::Plugin::Range, and Monitoring::Plugin::Threshold.</p>
<p>The Monitoring Plugin project page is at http://monitoring-plugins.org.</p> <h2>BUGS</h2>
<p>Please report bugs in these modules to the Monitoring Plugin development team: devel@monitoring-plugins.org.</p> <h2>AUTHOR</h2>
<p>Maintained by the Monitoring Plugin development team - https://www.monitoring-plugins.org.</p>
<p>Originally by Ton Voon, &lt;ton.voon@altinity.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
