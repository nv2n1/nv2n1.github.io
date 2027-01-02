---
title: "Monitoring::Plugin::Getopt(3)"
name: "monitoring-plugin-getopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-getopt/"
description: "Monitoring::Plugin::Getopt – OO perl module providing standardised argument processing for Nagios plugins"
---

<p>Monitoring::Plugin::Getopt – OO perl module providing standardised argument processing for Nagios plugins</p> <h2>SYNOPSIS</h2>
<pre><code>  use Monitoring::Plugin::Getopt;
  # Instantiate object (usage is mandatory)
  $ng = Monitoring::Plugin::Getopt-&gt;new(
    usage =&gt; "Usage: %s -H &lt;host&gt; -w &lt;warning&gt; -c &lt;critical&gt;",
    version =&gt; '0.1',
    url =&gt; 'http://www.openfusion.com.au/labs/nagios/',
    blurb =&gt; 'This plugin tests various stuff.',
  );
  # Add argument - named parameters (spec and help are mandatory)
  $ng-&gt;arg(
    spec =&gt; 'critical|c=i',
    help =&gt; q(Exit with CRITICAL status if fewer than INTEGER foobars are free),
    required =&gt; 1,
    default =&gt; 10,
  );
  # Add argument - positional parameters - arg spec, help text,
  #   default value, required? (first two mandatory)
  $ng-&gt;arg(
    'warning|w=i',
    q(Exit with WARNING status if fewer than INTEGER foobars are free),
    5,
    1);
  # Parse arguments and process standard ones (e.g. usage, help, version)
  $ng-&gt;getopts;
  # Access arguments using named accessors or or via the generic get()
  print $ng-&gt;opts-&gt;warning;
  print $ng-&gt;opts-&gt;get('critical');</code></pre><h2>DESCRIPTION</h2>
<p>Monitoring::Plugin::Getopt is an OO perl module providing standardised and simplified argument processing for Nagios plugins. It implements a number of standard arguments itself (--help, --version, --usage, --timeout, --verbose, and their short form counterparts), produces standardised nagios plugin help output, and allows additional arguments to be easily defined.</p> <h3>CONSTRUCTOR</h3>
<pre>  # Instantiate object (usage is mandatory)
  $ng = Monitoring::Plugin::Getopt-&gt;new(
    usage =&gt; 'Usage: %s --hello',
    version =&gt; '0.01',
  );
</pre>
<p>The Monitoring::Plugin::Getopt constructor accepts the following named arguments:</p>
<dl> 
<dt>usage (required)</dt> 
<dd>Short usage message used with --usage/-? and with missing required arguments, and included in the longer --help output. Can include a '%s' sprintf placeholder which will be replaced with the plugin name e.g.  <pre>  usage =&gt; qq(Usage: %s -H &lt;hostname&gt; -p &lt;ports&gt; [-v]),
    </pre> <p>might be displayed as:</p>  <pre>  $ ./check_tcp_range --usage
  Usage: check_tcp_range -H &lt;hostname&gt; -p &lt;ports&gt; [-v]
    </pre> </dd> 
<dt>version (required)</dt> 
<dd>Plugin version number, included in the --version/-V output, and in the longer --help output. e.g.  <pre>  $ ./check_tcp_range --version
  check_tcp_range 0.2 [http://www.openfusion.com.au/labs/nagios/]
    </pre> </dd> 
<dt>url</dt> 
<dd>URL for info about this plugin, included in the --version/-V output, and in the longer --help output (see preceding 'version' example).</dd> 
<dt>blurb</dt> 
<dd>Short plugin description, included in the longer --help output (see below for an example).</dd> 
<dt>license</dt> 
<dd>License text, included in the longer --help output (see below for an example). By default, this is set to the standard nagios plugins GPL license text:  <pre>  This nagios plugin is free software, and comes with ABSOLUTELY
  NO WARRANTY. It may be used, redistributed and/or modified under
  the terms of the GNU General Public Licence (see
  http://www.fsf.org/licensing/licenses/gpl.txt).
    </pre> <p>Provide your own to replace this text in the help output.</p> </dd> 
<dt>extra</dt> 
<dd>Extra text to be appended at the end of the longer --help output.</dd> 
<dt>plugin</dt> 
<dd>Plugin name. This defaults to the basename of your plugin, which is usually correct, but you can set it explicitly if not.</dd> 
<dt>timeout</dt> 
<dd>Timeout period in seconds, overriding the standard timeout default (15 seconds).</dd>
</dl>
<p>The full --help output has the following form:</p>

<pre>  version string
  license string
  blurb
  usage string
  options list
  extra text
</pre>
<p>The 'blurb' and 'extra text' sections are omitted if not supplied. For example:</p>

<pre>  $ ./check_tcp_range -h
  check_tcp_range 0.2 [http://www.openfusion.com.au/labs/nagios/]
  This nagios plugin is free software, and comes with ABSOLUTELY NO WARRANTY.
  It may be used, redistributed and/or modified under the terms of the GNU
  General Public Licence (see http://www.fsf.org/licensing/licenses/gpl.txt).
  This plugin tests arbitrary ranges/sets of tcp ports for a host.
  Usage: check_tcp_range -H &lt;hostname&gt; -p &lt;ports&gt; [-v]
  Options:
   -h, --help
     Print detailed help screen
   -V, --version
     Print version information
   -H, --hostname=ADDRESS
     Host name or IP address
   -p, --ports=STRING
     Port numbers to check. Format: comma-separated, colons for ranges,
     no spaces e.g. 8700:8705,8710:8715,8760
   -t, --timeout=INTEGER
     Seconds before plugin times out (default: 15)
   -v, --verbose
     Show details for command-line debugging (can repeat up to 3 times)
</pre> <h3>ARGUMENTS</h3>
<p>You can define arguments for your plugin using the <b>arg()</b> method, which supports both named and positional arguments. In both cases the &quot;spec&quot; and &quot;help&quot; arguments are required, while the &quot;label&quot;, &quot;default&quot;, and &quot;required&quot; arguments are optional:</p>

<pre>  # Define --hello argument (named parameters)
  $ng-&gt;arg(
    spec =&gt; 'hello|h=s',
    help =&gt; &quot;Hello string&quot;,
    required =&gt; 1,
  );
  # Define --hello argument (positional parameters)
  #   Parameter order is 'spec', 'help', 'default', 'required?', 'label'
  $ng-&gt;arg('hello|h=s', &quot;Hello parameter (default %s)&quot;, 5, 1);
</pre>
<dl> 
<dt>spec</dt> 
<dd>The &quot;spec&quot; argument (the first argument in the positional variant) is a Getopt::Long argument specification. See Getopt::Long for the details, but basically it is a series of one or more argument names for this argument (separated by '|'), suffixed with an '=&lt;type&gt;' indicator if the argument takes a value. '=s' indicates a string argument; '=i' indicates an integer argument; appending an '@' indicates multiple such arguments are accepted; appending an '!' indicates negation using '--no'-prefix is possible; and so on. The following are some examples:</dd>
</dl> <dl> 
<dt>hello=s</dt> 
 
<dt>hello|h=s</dt> 
 
<dt>ports|port|p=i</dt> 
 
<dt>exclude|X=s@</dt> 
 
<dt>perfdata!</dt> 
 
<dt>verbose|v+</dt> 

</dl> 
<dl> 
<dt>help</dt> 
<dd>The &quot;help&quot; argument is a string displayed in the --help option list output, or it can be a list (an arrayref) of such strings, for multi-line help (see below). <p>The help string is munged in two ways:</p> </dd>
</dl> <ul> <li>First, if the help string does NOT begins with a '-' sign, it is prefixed by an expanded form of the &quot;spec&quot; argument. For instance, the following hello argument:  <pre>  $ng-&gt;arg(
    spec =&gt; 'hello|h=s',
    help =&gt; &quot;Hello string&quot;,
  );
    </pre> <p>would be displayed in the help output as:</p>  <pre>  -h, --hello=STRING
    Hello string
    </pre> <p>where the '-h, --hello=STRING' part is derived from the spec definition (by convention with short args first, then long, then label/type, if any).</p> </li> <li>Second, if the string contains a '%s' it will be formatted via &quot;sprintf&quot; with the 'default' as the argument i.e.  <pre>  sprintf($help, $default)
    </pre> </li>
</ul> <p>Multi-line help is useful in cases where an argument can be of different types and you want to make this explicit in your help output e.g.</p>

<pre>  $ng-&gt;arg(
    spec =&gt; 'warning|w=s',
    help =&gt; [
      'Exit with WARNING status if less than BYTES bytes of disk are free',
      'Exit with WARNING status if less than PERCENT of disk is free',
    ],
    label =&gt; [ 'BYTES', 'PERCENT%' ],
  );
</pre>
<p>would be displayed in the help output as:</p>

<pre> -w, --warning=BYTES
    Exit with WARNING status if less than BYTES bytes of disk are free
 -w, --warning=PERCENT%
    Exit with WARNING status if less than PERCENT of disk space is free
</pre>
<p>Note that in this case we've also specified explicit labels in another arrayref corresponding to the &quot;help&quot; one - if this had been omitted the types would have defaulted to 'STRING', instead of 'BYTES' and 'PERCENT%'.</p> <dl> 
<dt>label</dt> 
<dd>The &quot;label&quot; argument is a scalar or an arrayref (see 'Multi-line help' description above) that overrides the standard type expansion when generating help text from the spec definition. By default, &quot;spec=i&quot; arguments are labelled as &quot;=INTEGER&quot; in the help text, and &quot;spec=s&quot; arguments are labelled as &quot;=STRING&quot;. By supplying your own &quot;label&quot; argument you can override these standard 'INTEGER' and 'STRING' designations. <p>For multi-line help, you can supply an ordered list (arrayref) of labels to match the list of help strings e.g.</p>  <pre>  label =&gt; [ 'BYTES', 'PERCENT%' ]
    </pre> <p>Any labels that are left as undef (or just omitted, if trailing) will just use the default 'INTEGER' or 'STRING' designations e.g.</p>  <pre>  label =&gt; [ undef, 'PERCENT%' ]
    </pre> </dd> 
<dt>default</dt> 
<dd>The &quot;default&quot; argument is the default value to be given to this parameter if none is explicitly supplied.</dd> 
<dt>required</dt> 
<dd>The &quot;required&quot; argument is a boolean used to indicate that this argument is mandatory (Monitoring::Plugin::Getopt will exit with your usage message and a 'Missing argument' indicator if any required arguments are not supplied).</dd>
</dl>
<p>Note that --help lists your arguments in the order they are defined, so you should order your arg() calls accordingly.</p> <h3>GETOPTS</h3>
<p>The main parsing and processing functionality is provided by the <b>getopts()</b> method, which takes no arguments:</p>

<pre>  # Parse and process arguments
  $ng-&gt;getopts;
</pre>
<p>This parses the command line arguments passed to your plugin using Getopt::Long and the builtin and provided argument specifications. Flags and argument values are recorded within the object, and can be accessed either using the generic <b>get()</b> accessor, or using named accessors corresponding to your argument names. For example:</p>

<pre>  print $ng-&gt;get('hello');
  print $ng-&gt;hello();
  if ($ng-&gt;verbose) {
    # ...
  }
  if ($ng-&gt;get('ports') =~ m/:/) {
    # ...
  }
</pre>
<p>Note that where you have defined alternate argument names, the first is considered the citation form. All the builtin arguments are available using their long variant names.</p> <h3>BUILTIN PROCESSING</h3>
<p>The getopts() method also handles processing of the immediate builtin arguments, namely --usage, --version, --help, as well as checking all required arguments have been supplied, so you don't have to handle those yourself. This means that your plugin will exit from the <b>getopts()</b> call in these cases - if you want to catch that you can run <b>getopts()</b> within an eval{}.</p>
<p>getopts() also sets up a default ALRM timeout handler so you can use an</p>

<pre>  alarm $ng-&gt;timeout;
</pre>
<p>around any blocking operations within your plugin (which you are free to override if you want to use a custom timeout message).</p> <h2>SEE ALSO</h2>
<p>Monitoring::Plugin, Getopt::Long</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p>
<p>Originally: <br/> Gavin Carr &lt;gavin@openfusion.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
