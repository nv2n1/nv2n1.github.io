---
title: "App::Sqitch::Command(3)"
name: "app-sqitch-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command/"
description: "App::Sqitch::Command – Sqitch Command support"
---

<p>App::Sqitch::Command - Sqitch Command support</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command-&gt;load( deploy =&gt; \%params );
  $cmd-&gt;run;</code></pre><h2>Description</h2>
<p>App::Sqitch::Command is the base class for all Sqitch commands.</p> <h2>Interface</h2> <h3>Constants</h3>
<p><i>&quot;ENGINES&quot;</i><i></i></p>
<p>Returns the list of supported engines, currently:</p>
<ul> <li>&quot;firebird&quot;</li> <li>&quot;mysql&quot;</li> <li>&quot;oracle&quot;</li> <li>&quot;pg&quot;</li> <li>&quot;sqlite&quot;</li> <li>&quot;vertica&quot;</li> <li>&quot;exasol&quot;</li> <li>&quot;snowflake&quot;</li> <li>&quot;cockroach&quot;</li> <li>&quot;clickhouse&quot;</li>
</ul> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @spec = App::Sqitch::Command-&gt;options;
</pre>
<p>Returns a list of Getopt::Long options specifications. When &quot;load&quot; loads the class, any options passed to the command will be parsed using these values. The keys in the resulting hash will be the first part of each option, with dashes converted to underscores. This hash will be passed to &quot;configure&quot; along with a App::Sqitch::Config object for munging into parameters to be passed to the constructor.</p>
<p>Here's an example excerpted from the &quot;config&quot; command:</p>

<pre>  sub options {
      return qw(
          get
          unset
          list
          global
          system
          config-file=s
      );
  }
</pre>
<p>This will result in hash keys with the same names as each option except for &quot;config-file=s&quot;, which will be named &quot;config_file&quot;.</p>
<p><i>&quot;configure&quot;</i><i></i></p>

<pre>  my $params = App::Sqitch::Command-&gt;configure($config, $options);
</pre>
<p>Takes two arguments, an App::Sqitch::Config object and the hash of command-line options as specified by &quot;options&quot;. The returned hash should be the result of munging these two objects into a hash reference of parameters to be passed to the command subclass constructor.</p>
<p>By default, this method converts dashes to underscores in command-line options keys, and then merges the configuration values with the options, with the command-line options taking priority. You may wish to override this method to do something different.</p>
<p><i>&quot;class_for&quot;</i><i></i></p>

<pre>  my $subclass = App::Sqitch::Command-&gt;subclass_for($sqitch, $cmd_name);
</pre>
<p>This method attempts to load the subclass of App::Sqitch::Commmand that corresponds to the command name. Returns &quot;undef&quot; and sends errors to the &quot;debug&quot; method of the &lt;$sqitch&gt; object if no such subclass can be loaded.</p> <h3>Constructors</h3>
<p><i>&quot;load&quot;</i><i></i></p>

<pre>  my $cmd = App::Sqitch::Command-&gt;load( \%params );
</pre>
<p>A factory method for instantiating Sqitch commands. It loads the subclass for the specified command and calls &quot;create&quot; to instantiate and return an instance of the subclass. Sends error messages to the &quot;debug&quot; method of the &quot;sqitch&quot; parameter and throws an exception if the subclass does not exist or cannot be loaded. Supported parameters are:</p>
<dl> 
<dt>&quot;sqitch&quot;</dt> 
<dd>The App::Sqitch object driving the whole thing.</dd> 
<dt>&quot;config&quot;</dt> 
<dd>An App::Sqitch::Config representing the current application configuration state.</dd> 
<dt>&quot;command&quot;</dt> 
<dd>The name of the command to be executed.</dd> 
<dt>&quot;args&quot;</dt> 
<dd>An array reference of command-line arguments passed to the command.</dd>
</dl>
<p><i>&quot;create&quot;</i><i></i></p>

<pre>  my $pkg = App::Sqitch::Command-&gt;class_for( $sqitch, $cmd_name )
      or die &quot;No such command $cmd_name&quot;;
  my $cmd = $pkg-&gt;create({
      sqitch =&gt; $sqitch,
      config =&gt; $config,
      args   =&gt; \@ARGV,
  });
</pre>
<p>Creates and returns a new object for a subclass of App::Sqitch::Command. It parses options from the &quot;args&quot; parameter, calls &quot;configure&quot; to merge configuration with the options, and finally calls &quot;new&quot; with the resulting hash. Supported parameters are the same as for &quot;load&quot; except for the &quot;command&quot; parameter, which will be ignored.</p>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $cmd = App::Sqitch::Command-&gt;new(%params);
</pre>
<p>Instantiates and returns a App::Sqitch::Command object. This method is not designed to be overridden by subclasses; they should implement &quot;BUILDARGS&quot; or &quot;BUILD&quot;, instead.</p> <h3>Accessors</h3>
<p><i>&quot;sqitch&quot;</i><i></i></p>

<pre>  my $sqitch = $cmd-&gt;sqitch;
</pre>
<p>Returns the App::Sqitch object that instantiated the command. Commands may access its properties in order to manage global state.</p> <h3>Overridable Instance Methods</h3>
<p>These methods should be overridden by all subclasses.</p>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $cmd-&gt;execute;
</pre>
<p>Executes the command. This is the method that does the work of the command. Must be overridden in all subclasses. Dies if the method is not overridden for the object on which it is called, or if it is called against a base App::Sqitch::Command object.</p>
<p><i>&quot;command&quot;</i><i></i></p>

<pre>  my $command = $cmd-&gt;command;
</pre>
<p>The name of the command. Defaults to the last part of the package name, so as a rule you should not need to override it, since it is that string that Sqitch uses to find the command class.</p> <h3>Utility Instance Methods</h3>
<p>These methods are mainly provided as utilities for the command subclasses to use.</p>
<p><i>&quot;default_target&quot;</i><i></i></p>

<pre>  my $target = $cmd-&gt;default_target;
</pre>
<p>This method returns the default target. It should only be used by commands that don't use a parse_args() to find and load a target.</p>
<p>This method should always return a target option, never &quot;undef&quot;. If the &quot;core.engine&quot; configuration option has been set, then the target will support that engine. In the latter case, if &quot;engine.$engine.target&quot; is set, that value will be used. Otherwise, the returned target will have a URI of &quot;db:&quot; and no associated engine; the &quot;engine&quot; method will throw an exception. This behavior should be fine for commands that don't need to load the engine.</p>
<p><i>&quot;parse_args&quot;</i><i></i></p>

<pre>  my ($name1, $name2, $targets, $changes) = $cmd-&gt;parse_args(
    names  =&gt; \@names,
    target =&gt; $target_name,
    args   =&gt; \@args
  );
</pre>
<p>Examines each argument to determine whether it's a known change spec or identifies a target or engine. Unrecognized arguments will replace false values in the &quot;names&quot; array reference. Any remaining unknown arguments will trigger an error.</p>
<p>Returns a list consisting all the desired names, followed by an array reference of target objects and an array reference of change specs.</p>
<p>This method is useful for commands that take a number of arguments where the order may be mixed.</p>
<p>The supported parameters are:</p>
<dl> 
<dt>&quot;args&quot;</dt> 
<dd>An array reference of the command arguments.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>The name of a target, if any. Useful for commands that offer their own &quot;--target&quot; option. This target will be the default target, and the first returned in the targets array.</dd> 
<dt>&quot;names&quot;</dt> 
<dd>An array reference of names. If any is false, its place will be taken by an otherwise unrecognized argument. The number of values in this array reference determines the number of values returned as names in the return values. Such values may still be false or undefined; it's up to the caller to decide what to do about that.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>In the event that no targets are recognized (or changes that implicitly recognize the default target), if this parameter is true, then all known targets from the configuration will be returned.</dd> 
<dt>&quot;no_changes&quot;</dt> 
<dd>If true, the parser will not check to see if any argument corresponds to a change. The last value returned will be &quot;undef&quot; instead of the usual array reference. Any argument that might have been recognized as a change will instead be included in either the &quot;targets&quot; array -- if it's recognized as a target -- or used to set names to return. Any remaining are considered unknown arguments and will result in an exception.</dd>
</dl>
<p>If a target parameter is passed, it will always be instantiated and returned as the first item in the &quot;target&quot; array, and arguments recognized as changes in the plan associated with that target will be returned as changes.</p>
<p>If no target is passed or appears in the arguments, a default target will be instantiated based on the command-line options and configuration. Unlike the target returned by &quot;default_target&quot;, this target <b>must</b> have an associated engine specified by the configuration. This is on the assumption that it will be used by commands that require an engine to do their work. Of course, any changes must be recognized from the plan associated with this target.</p>
<p>Changes are only recognized if they're found in the plan of the target that precedes them. If no target precedes them, the target specified by the &quot;target&quot; parameter or the default target will be searched. Such changes can be specified in any way documented in sqitchchanges.</p>
<p>Targets may be recognized by any one of these types of arguments:</p>
<ul> <li>Target Name</li> <li>Database URI</li> <li>Engine Name</li> <li>Plan File</li>
</ul>
<p>In the case of plan files, parse_args() will return the first target it finds for that plan file, even if multiple targets use the same plan file. The order of precedence for this determination is the default project target, followed by named targets, then engine targets.</p>
<p><i>&quot;target_params&quot;</i><i></i></p>

<pre>  my $target = App::Sqitch::Target-&gt;new( $cmd-&gt;target_params );
</pre>
<p>Returns a list of parameters suitable for passing to the &quot;new&quot; or &quot;all_targets&quot; constructors of App::Sqitch::Target.</p>
<p><i>&quot;run&quot;</i><i></i></p>

<pre>  $cmd-&gt;run('echo hello');
</pre>
<p>Runs a system command and waits for it to finish. Throws an exception on error.</p>
<p><i>&quot;capture&quot;</i><i></i></p>

<pre>  my @files = $cmd-&gt;capture(qw(ls -lah));
</pre>
<p>Runs a system command and captures its output to &quot;STDOUT&quot;. Returns the output lines in list context and the concatenation of the lines in scalar context. Throws an exception on error.</p>
<p><i>&quot;probe&quot;</i><i></i></p>

<pre>  my $git_version = $cmd-&gt;capture(qw(git --version));
</pre>
<p>Like &quot;capture&quot;, but returns just the &quot;chomp&quot;ed first line of output.</p>
<p><i>&quot;verbosity&quot;</i><i></i></p>

<pre>  my $verbosity = $cmd-&gt;verbosity;
</pre>
<p>Returns the verbosity level.</p>
<p><i>&quot;trace&quot;</i><i></i></p>
<p>Send trace information to &quot;STDOUT&quot; if the verbosity level is 3 or higher. Trace messages will have &quot;trace: &quot; prefixed to every line. If it's lower than 3, nothing will be output.</p>
<p><i>&quot;debug&quot;</i><i></i></p>

<pre>  $cmd-&gt;debug('Found snuggle in the crib.');
</pre>
<p>Send debug information to &quot;STDOUT&quot; if the verbosity level is 2 or higher. Debug messages will have &quot;debug: &quot; prefixed to every line. If it's lower than 2, nothing will be output.</p>
<p><i>&quot;info&quot;</i><i></i></p>

<pre>  $cmd-&gt;info('Nothing to deploy (up-to-date)');
</pre>
<p>Send informational message to &quot;STDOUT&quot; if the verbosity level is 1 or higher, which, by default, it is. Should be used for normal messages the user would normally want to see. If verbosity is lower than 1, nothing will be output.</p>
<p><i>&quot;comment&quot;</i><i></i></p>

<pre>  $cmd-&gt;comment('On database flipr_test');
</pre>
<p>Send comments to &quot;STDOUT&quot; if the verbosity level is 1 or higher, which, by default, it is. Comments have &quot;# &quot; prefixed to every line. If verbosity is lower than 1, nothing will be output.</p>
<p><i>&quot;emit&quot;</i><i></i></p>

<pre>  $cmd-&gt;emit('core.editor=emacs');
</pre>
<p>Send a message to &quot;STDOUT&quot;, without regard to the verbosity. Should be used only if the user explicitly asks for output, such as for &quot;sqitch config --get core.editor&quot;.</p>
<p><i>&quot;vent&quot;</i><i></i></p>

<pre>  $cmd-&gt;vent('That was a misage.');
</pre>
<p>Send a message to &quot;STDERR&quot;, without regard to the verbosity. Should be used only for error messages to be printed before exiting with an error, such as when reverting failed changes.</p>
<p><i>&quot;page&quot;</i><i></i></p>

<pre>  $sqitch-&gt;page('Search results:');
</pre>
<p>Like emit(), but sends the output to a pager handle rather than &quot;STDOUT&quot;. Unless there is no TTY (such as when output is being piped elsewhere), in which case it <i>is</i> sent to &quot;STDOUT&quot;. Meant to be used to send a lot of data to the user at once, such as when display the results of searching the event log:</p>

<pre>  $iter = $engine-&gt;search_events;
  while ( my $change = $iter-&gt;() ) {
      $cmd-&gt;page(join ' - ', @{ $change }{ qw(change_id event change) });
  }
</pre>
<p><i>&quot;warn&quot;</i><i></i></p>

<pre>  $cmd-&gt;warn('Could not find nerble; using nobble instead.');
</pre>
<p>Send a warning messages to &quot;STDERR&quot;. Warnings will have &quot;warning: &quot; prefixed to every line. Use if something unexpected happened but you can recover from it.</p>
<p><i>&quot;usage&quot;</i><i></i></p>

<pre>  $cmd-&gt;usage('Missing &quot;value&quot; argument');
</pre>
<p>Sends the specified message to &quot;STDERR&quot;, followed by the usage sections of the command's documentation. Those sections may be named &quot;Name&quot;, &quot;Synopsis&quot;, or &quot;Options&quot;. Any or all of these will be shown. The doc used to display them will be the first found of:</p>
<dl> 
<dt>&quot;sqitch-$command-usage&quot;</dt> 
 
<dt>&quot;sqitch-$command&quot;</dt> 
 
<dt>&quot;sqitch&quot;</dt> 
 
<dt>&quot;App::Sqitch::Command::$command&quot;</dt> 
 
<dt>&quot;App::Sqitch::Command&quot;</dt> 

</dl>
<p>For an ideal usage messages, &quot;sqitch-$command-usage.pod&quot; should be created by all command subclasses.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
