---
title: "Reply::Plugin(3)"
name: "reply-plugin"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-plugin/"
description: "Reply::Plugin – base class for Reply plugins"
---

<p>Reply::Plugin – base class for Reply plugins</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  package Reply::Plugin::Foo;
  use strict;
  use warnings;
  use base 'Reply::Plugin';
  # ...</code></pre><h2>DESCRIPTION</h2>
<p>A Reply plugin is an object which adds some functionality to a Reply instance by implementing some specific methods which the Reply object will call at various points during execution. Plugins may implement as many callback methods as necessary to implement their functionality (although the more callbacks a given plugin implements, the more likely it is that the plugin may be more useful as multiple independent plugins).</p>
<p>Callback methods have three potential calling conventions:</p>
<dl> 
<dt>wrapped</dt> 
<dd>Wrapped callbacks receive a coderef as their first argument (before any arguments to the callback itself), and that coderef can be used to call the next callback in the list (if more than one plugin implements a given callback). In particular, this allows calling the next plugin multiple times, or not at all if necessary. Wrapped plugins should always call their coderef in list context. All plugins listed below are wrapped plugins unless indicated otherwise.</dd> 
<dt>chained</dt> 
<dd>Chained callbacks receive a list of arguments, and return a new list of arguments which will be passed to the next plugin in the chain. This allows each plugin a chance to modify a value before it's actually used by the repl.</dd> 
<dt>concatenate</dt> 
<dd>Concatenate callbacks receive a list of arguments, and return a list of response values. Each plugin that implements the given callback will be called with the same arguments, and the results will be concatenated together into a single list, which will be returned. Callbacks for published messages are of this type.</dd>
</dl> <h3>CALLBACKS</h3>
<dl> 
<dt>prompt</dt> 
<dd>Called to determine the prompt to use when reading the next line. Takes no arguments, and returns a single string to use as the prompt. The default implementation returns &quot;&gt;&quot;</dd> 
<dt>read_line</dt> 
<dd>Called to actually read a line from the user. Takes no arguments, and returns a single string. The default implementation uses the &quot;&lt;&gt;&quot; operator to read a single line from &quot;STDIN&quot;.</dd> 
<dt>command_$name (chained)</dt> 
<dd>If the line read from the user is of the form &quot;#foo args...&quot;, then plugins will be searched for a callback method named &quot;command_foo&quot;. This callback takes a single string containing the provided arguments, and returns a new line to evaluate instead, if any.</dd> 
<dt>mangle_line (chained)</dt> 
<dd>Modifies the line read from the user before it's evaluated. Takes the line as a string and returns the modified line.</dd> 
<dt>compile</dt> 
<dd>Compiles the string of Perl code into a coderef. Takes the line of code as a string and a hash of extra parameters, and returns the coderef to be executed. The default implementation uses Eval::Closure to compile the given string. <p>The hash of extra parameters is passed directly to &quot;eval_closure&quot;.</p> </dd> 
<dt>execute</dt> 
<dd>Executes the coderef which has just been compiled. Takes the coderef and a list of parameters to pass to it, and returns the list of results returned by calling the coderef. The default implementation just calls the coderef directly.</dd> 
<dt>mangle_error (chained)</dt> 
<dd>If the &quot;compile&quot; or &quot;execute&quot; callbacks throw an exception, this callback will be called to modify the exception before it is passed to &quot;print_error&quot;. It receives the exception and returns the modified exception.</dd> 
<dt>print_error</dt> 
<dd>If the &quot;compile&quot; or &quot;execute&quot; callbacks throw an exception, this callback will be called to display it to the user. It receives the exception and returns nothing. The default implementation just uses &quot;print&quot; to print it to the screen.</dd> 
<dt>mangle_result (chained)</dt> 
<dd>This callback is used to modify the result of evaluating the line of code before it is displayed. It receives the list of results and returns a modified list of results.</dd> 
<dt>print_result</dt> 
<dd>This callback displays to the user the results of evaluating the given line of code. It receives the list of results, and returns nothing. The default implementation just uses &quot;print&quot; to print them to the screen.</dd> 
<dt>loop (chained)</dt> 
<dd>This callback is called at the end of each evaluation. It receives whether the repl has been requested to terminate so far, and returns whether the repl should terminate.</dd>
</dl>
<p>Reply plugins can also communicate among each other via a pub/sub mechanism. By calling the &quot;publish&quot; method, all plugins which respond to the given message (implement a method of the given name) will have that method called with the given arguments, and all of the responses will be collected and returned. Some messages used by the default plugins are:</p>
<dl> 
<dt>tab_handler ($line)</dt> 
<dd>Plugins can publish this message when they want to attempt tab completion. Plugins that respond to this message should return a list of potential completions of the line which is passed in.</dd> 
<dt>lexical_environment</dt> 
<dd>Plugins which wish to modify the lexical environment should do so by implementing this message, which should return a hashref of variable names (including sigils) to value references. There can be more than one lexical environment (each maintained by a different plugin), so plugins that wish to inspect the lexical environment should do so by calling &quot;$self-&gt;publish('lexical_environment')&quot;, and then merging together all of the hashrefs which are returned.</dd> 
<dt>package</dt> 
<dd>Plugins which wish to modify the currently active package should do so by implementing this message, which should return the name of the current package. Then, to access the currently active package, a plugin can call &quot;($self-&gt;publish('package'))[-1]&quot;.</dd>
</dl>
<p>Your plugins, however, are not limited to these messages - you can use whatever messages you want to communicate.</p> <h2>METHODS</h2> <h3>publish ($name, @args)</h3>
<p>Publish a message to other plugins which respond to it. All loaded plugins which implement a method named $name will have it called with @args as the parameters. Returns a list of everything that each plugin responded with.</p> <h3>commands</h3>
<p>Returns the names of the &quot;#&quot; commands that this plugin implements. This can be used in conjunction with &quot;publish&quot; - &quot;$plugin-&gt;publish('commands')&quot; will return a list of all commands which are available in the current Reply session.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
