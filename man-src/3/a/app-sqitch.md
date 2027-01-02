---
title: "App::Sqitch(3)"
name: "app-sqitch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch/"
description: "App::Sqitch – Sensible database change management"
---

<p>App::Sqitch - Sensible database change management</p> <h2>Synopsis</h2>
<pre><code>  use App::Sqitch;
  exit App::Sqitch-&gt;go;</code></pre><h2>Description</h2>
<p>This module provides the implementation for sqitch. You probably want to read its documentation, or the tutorial. Unless you want to hack on Sqitch itself, or provide support for a new engine or command. In which case, you will find this API documentation useful.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;go&quot;</i><i></i></p>

<pre>  App::Sqitch-&gt;go;
</pre>
<p>Called from &quot;sqitch&quot;, this class method parses command-line options and arguments in @ARGV, parses the configuration file, constructs an App::Sqitch object, constructs a command object, and runs it.</p> <h3>Constructor</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $sqitch = App::Sqitch-&gt;new(\%params);
</pre>
<p>Constructs and returns a new Sqitch object. The supported parameters include:</p>
<dl> 
<dt>&quot;options&quot;</dt> 
 
<dt>&quot;user_name&quot;</dt> 
 
<dt>&quot;user_email&quot;</dt> 
 
<dt>&quot;editor&quot;</dt> 
 
<dt>&quot;verbosity&quot;</dt> 

</dl> <h3>Accessors</h3>
<p><i>&quot;user_name&quot;</i><i></i></p>
<p><i>&quot;user_email&quot;</i><i></i></p>
<p><i>&quot;editor&quot;</i><i></i></p>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my $options = $sqitch-&gt;options;
</pre>
<p>Returns a hashref of the core command-line options.</p>
<p><i>&quot;config&quot;</i><i></i></p>

<pre>  my $config = $sqitch-&gt;config;
</pre>
<p>Returns the full configuration, combined from the project, user, and system configuration files.</p>
<p><i>&quot;verbosity&quot;</i><i></i></p> <h3>Instance Methods</h3>
<p><i>&quot;run&quot;</i><i></i></p>

<pre>  $sqitch-&gt;run('echo', '-n', 'hello');
</pre>
<p>Runs a system command and waits for it to finish. Throws an exception on error. Does not use the shell, so arguments must be passed as a list. Use &quot;shell&quot; to run a command and its arguments as a single string.</p>
<dl> 
<dt>&quot;target&quot;</dt> 
<dd>The name of the target, as passed.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>A database URI object, to be used to connect to the target database.</dd> 
<dt>&quot;registry&quot;</dt> 
<dd>The name of the Sqitch registry in the target database.</dd>
</dl>
<p>If the $target argument looks like a database URI, it will simply returned in the hash reference. If the $target argument corresponds to a target configuration key, the target configuration will be returned, with the &quot;uri&quot; value a upgraded to a URI object. Otherwise returns &quot;undef&quot;.</p>
<p><i>&quot;shell&quot;</i><i></i></p>

<pre>  $sqitch-&gt;shell('echo -n hello');
</pre>
<p>Shells out a system command and waits for it to finish. Throws an exception on error. Always uses the shell, so a single string must be passed encapsulating the entire command and its arguments. Use &quot;quote_shell&quot; to assemble strings into a single shell command. Use &quot;run&quot; to execute a list without a shell.</p>
<p><i>&quot;quote_shell&quot;</i><i></i></p>

<pre>  my $cmd = $sqitch-&gt;quote_shell('echo', '-n', 'hello');
</pre>
<p>Assemble a list into a single string quoted for execution by &quot;shell&quot;. Useful for combining a specified command, such as editor(), which might include the options in the string, for example:</p>

<pre>  $sqitch-&gt;shell( $sqitch-&gt;editor, $sqitch-&gt;quote_shell($file) );
</pre>
<p><i>&quot;capture&quot;</i><i></i></p>

<pre>  my @files = $sqitch-&gt;capture(qw(ls -lah));
</pre>
<p>Runs a system command and captures its output to &quot;STDOUT&quot;. Returns the output lines in list context and the concatenation of the lines in scalar context. Throws an exception on error.</p>
<p><i>&quot;probe&quot;</i><i></i></p>

<pre>  my $git_version = $sqitch-&gt;capture(qw(git --version));
</pre>
<p>Like &quot;capture&quot;, but returns just the &quot;chomp&quot;ed first line of output.</p>
<p><i>&quot;spool&quot;</i><i></i></p>

<pre>  $sqitch-&gt;spool($sql_file_handle, 'sqlite3', 'my.db');
  $sqitch-&gt;spool(\@file_handles, 'sqlite3', 'my.db');
</pre>
<p>Like run, but spools the contents of one or ore file handle to the standard input the system command. Returns true on success and throws an exception on failure.</p>
<p><i>&quot;trace&quot;</i><i></i></p>
<p><i>&quot;trace_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;trace_literal('About to fuzzle the wuzzle.');
  $sqitch-&gt;trace('Done.');
</pre>
<p>Send trace information to &quot;STDOUT&quot; if the verbosity level is 3 or higher. Trace messages will have &quot;trace: &quot; prefixed to every line. If it's lower than 3, nothing will be output. &quot;trace&quot; appends a newline to the end of the message while &quot;trace_literal&quot; does not.</p>
<p><i>&quot;debug&quot;</i><i></i></p>
<p><i>&quot;debug_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;debug('Found snuggle in the crib.');
  $sqitch-&gt;debug_literal('ITYM &quot;snuggie&quot;.');
</pre>
<p>Send debug information to &quot;STDOUT&quot; if the verbosity level is 2 or higher. Debug messages will have &quot;debug: &quot; prefixed to every line. If it's lower than 2, nothing will be output. &quot;debug&quot; appends a newline to the end of the message while &quot;debug_literal&quot; does not.</p>
<p><i>&quot;info&quot;</i><i></i></p>
<p><i>&quot;info_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;info('Nothing to deploy (up-to-date)');
  $sqitch-&gt;info_literal('Going to frobble the shiznet.');
</pre>
<p>Send informational message to &quot;STDOUT&quot; if the verbosity level is 1 or higher, which, by default, it is. Should be used for normal messages the user would normally want to see. If verbosity is lower than 1, nothing will be output. &quot;info&quot; appends a newline to the end of the message while &quot;info_literal&quot; does not.</p>
<p><i>&quot;comment&quot;</i><i></i></p>
<p><i>&quot;comment_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;comment('On database flipr_test');
  $sqitch-&gt;comment_literal('Uh-oh...');
</pre>
<p>Send comments to &quot;STDOUT&quot; if the verbosity level is 1 or higher, which, by default, it is. Comments have &quot;# &quot; prefixed to every line. If verbosity is lower than 1, nothing will be output. &quot;comment&quot; appends a newline to the end of the message while &quot;comment_literal&quot; does not.</p>
<p><i>&quot;emit&quot;</i><i></i></p>
<p><i>&quot;emit_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;emit('core.editor=emacs');
  $sqitch-&gt;emit_literal('Getting ready...');
</pre>
<p>Send a message to &quot;STDOUT&quot;, without regard to the verbosity. Should be used only if the user explicitly asks for output, such as for &quot;sqitch config --get core.editor&quot;. &quot;emit&quot; appends a newline to the end of the message while &quot;emit_literal&quot; does not.</p>
<p><i>&quot;vent&quot;</i><i></i></p>
<p><i>&quot;vent_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;vent('That was a misage.');
  $sqitch-&gt;vent_literal('This is going to be bad...');
</pre>
<p>Send a message to &quot;STDERR&quot;, without regard to the verbosity. Should be used only for error messages to be printed before exiting with an error, such as when reverting failed changes. &quot;vent&quot; appends a newline to the end of the message while &quot;vent_literal&quot; does not.</p>
<p><i>&quot;page&quot;</i><i></i></p>
<p><i>&quot;page_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;page('Search results:');
  $sqitch-&gt;page(&quot;Here we go\n&quot;);
</pre>
<p>Like emit(), but sends the output to a pager handle rather than &quot;STDOUT&quot;. Unless there is no TTY (such as when output is being piped elsewhere), in which case it <i>is</i> sent to &quot;STDOUT&quot;. &quot;page&quot; appends a newline to the end of the message while &quot;page_literal&quot; does not. Meant to be used to send a lot of data to the user at once, such as when display the results of searching the event log:</p>

<pre>  $iter = $engine-&gt;search_events;
  while ( my $change = $iter-&gt;() ) {
      $sqitch-&gt;page(join ' - ', @{ $change }{ qw(change_id event change) });
  }
</pre>
<p><i>&quot;warn&quot;</i><i></i></p>
<p><i>&quot;warn_literal&quot;</i><i></i></p>

<pre>  $sqitch-&gt;warn('Could not find nerble; using nobble instead.');
  $sqitch-&gt;warn_literal(&quot;Cannot read file: $!\n&quot;);
</pre>
<p>Send a warning messages to &quot;STDERR&quot;. Warnings will have &quot;warning: &quot; prefixed to every line. Use if something unexpected happened but you can recover from it. &quot;warn&quot; appends a newline to the end of the message while &quot;warn_literal&quot; does not.</p>
<p><i>&quot;prompt&quot;</i><i></i></p>

<pre>  my $ans = $sqitch-&gt;('Why would you want to do this?', 'because');
</pre>
<p>Prompts the user for input and returns that input. Pass in an optional default value for the user to accept or to be used if Sqitch is running unattended. An exception will be thrown if there is no prompt message or if Sqitch is unattended and there is no default value.</p>
<p><i>&quot;ask_yes_no&quot;</i><i></i></p>

<pre>  if ( $sqitch-&gt;ask_yes_no('Are you sure?', 1) ) { # do it! }
</pre>
<p>Prompts the user with a &quot;yes&quot; or &quot;no&quot; question. Returns true if the user replies in the affirmative and false if the reply is in the negative. If the optional second argument is passed and true, the answer will default to the affirmative. If the second argument is passed but false, the answer will default to the negative. When a translation library is in use, the affirmative and negative replies from the user should be localized variants of &quot;yes&quot; and &quot;no&quot;, and will be matched as such. If no translation library is in use, the answers will default to the English &quot;yes&quot; and &quot;no&quot;.</p>
<p>If the user inputs an invalid value three times, an exception will be thrown. An exception will also be thrown if there is no message. As with prompt(), an exception will be thrown if Sqitch is running unattended and there is no default.</p>
<p><i>&quot;ask_y_n&quot;</i><i></i></p>
<p>This method has been deprecated in favor of ask_yes_no() and will be removed in a future version of Sqitch.</p> <h3>Constants</h3>
<p><i>&quot;ISWIN&quot;</i><i></i></p>

<pre>  my $app = 'sqitch' . ( ISWIN ? '.bat' : '' );
</pre>
<p>True when Sqitch is running on Windows, and false when it's not.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
