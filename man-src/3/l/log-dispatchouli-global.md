---
title: "Log::Dispatchouli::Global(3)"
name: "log-dispatchouli-global"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatchouli-global/"
description: "Log::Dispatchouli::Global – a system for sharing a global, dynamically-scoped logger"
---

<p>Log::Dispatchouli::Global – a system for sharing a global, dynamically-scoped logger</p> <h2>VERSION</h2>
<p>version 3.101</p> <h2>DESCRIPTION</h2>
<p><b>Warning</b>: This interface is still experimental.</p>
<p>Log::Dispatchouli::Global is a framework for a global logger object. In your top-level programs that are actually executed, you'd add something like this:</p>

<pre>  use Log::Dispatchouli::Global '$Logger' =&gt; {
    init =&gt; {
      ident     =&gt; 'My::Daemon',
      facility  =&gt; 'local2',
      to_stdout =&gt; 1,
    },
  };
</pre>
<p>This will import a $Logger into your program, and more importantly will initialize it with a new Log::Dispatchouli object created by passing the value for the &quot;init&quot; parameter to Log::Dispatchouli's &quot;new&quot; method.</p>
<p>Much of the rest of your program, across various libraries, can then just use this:</p>

<pre>  use Log::Dispatchouli::Global '$Logger';
  sub whatever {
    ...
    $Logger-&gt;log(&quot;about to do something&quot;);
    local $Logger = $Logger-&gt;proxy({ proxy_prefix =&gt; &quot;whatever: &quot; });
    for (@things) {
      $Logger-&gt;log([ &quot;doing thing %s&quot;, $_ ]);
      ...
    }
  }
</pre>
<p>This eliminates the need to pass around what is effectively a global, while still allowing it to be specialized within certain contexts of your program.</p>
<p><b>Warning!</b> Although you <i>could</i> just use Log::Dispatchouli::Global as your shared logging library, you almost <i>certainly</i> want to write a subclass that will only be shared amongst your application's classes. Log::Dispatchouli::Global is meant to be subclassed and shared only within controlled systems. Remember, <i>sharing your state with code you don't</i> <i>control is dangerous</i>.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>USING</h2>
<p>In general, you will either be using a Log::Dispatchouli::Global class to get a $Logger or to initialize it (and then get $Logger). These are both demonstrated above. Also, when importing $Logger you may request it be imported under a different name:</p>

<pre>  use Log::Dispatchouli::Global '$Logger' =&gt; { -as =&gt; 'L' };
  $L-&gt;log( ... );
</pre>
<p>There is only one class method that you are likely to use: &quot;current_logger&quot;. This provides the value of the shared logger from the caller's context, initializing it to a default if needed. Even this method is unlikely to be required frequently, but it <i>does</i> allow users to <i>see</i> $Logger without importing it.</p> <h2>SUBCLASSING</h2>
<p>Before using Log::Dispatchouli::Global in your application, you should subclass it. When you subclass it, you should provide the following methods:</p> <h3>logger_globref</h3>
<p>This method should return a globref in which the shared logger will be stored. Subclasses will be in their own package, so barring any need for cleverness, every implementation of this method can look like the following:</p>

<pre>  sub logger_globref { no warnings 'once'; return \*Logger }
</pre> <h3>default_logger</h3>
<p>If no logger has been initialized, but something tries to log, it gets the default logger, created by calling this method.</p>
<p>The default implementation calls &quot;new&quot; on the &quot;default_logger_class&quot; with the result of &quot;default_logger_args&quot; as the arguments.</p> <h3>default_logger_class</h3>
<p>This returns the class on which &quot;new&quot; will be called when initializing a logger, either from the &quot;init&quot; argument when importing or the default logger.</p>
<p>Its default value is Log::Dispatchouli.</p> <h3>default_logger_args</h3>
<p>If no logger has been initialized, but something tries to log, it gets the default logger, created by calling &quot;new&quot; on the &quot;default_logger_class&quot; and passing the results of calling this method.</p>
<p>Its default return value creates a sink, so that anything logged without an initialized logger is lost.</p> <h3>default_logger_ref</h3>
<p>This method returns a scalar reference in which the cached default value is stored for comparison. This is used when someone tries to &quot;init&quot; the global. When someone tries to initialize the global logger, and it's already set, then:</p>
<ul> <li>if the current value is the same as the default, the new value is set</li> <li>if the current value is <i>not</i> the same as the default, we die</li>
</ul>
<p>Since you want the default to be isolated to your application's logger, the default behavior is default loggers are associated with the glob reference to which the default might be assigned. It is unlikely that you will need to interact with this method.</p> <h2>COOKBOOK</h2> <h3>Common Logger Recipes</h3>
<p>Say you often use the same configuration for one kind of program, like automated tests. You've already written your own subclass to get your own storage and defaults, maybe &quot;MyApp::Logger&quot;.</p>
<p>You can't just write a subclass with a different default, because if another class using the same global has set the global with <i>its</i> default, yours won't be honored. You don't just want this new value to be the default, you want it to be <i>the</i> logger. What you want to do in this case is to initialize your logger normally, then reexport it, like this:</p>

<pre>  package MyApp::Logger::Test;
  use parent 'MyApp::Logger';
  use MyApp::Logger '$Logger' =&gt; {
    init =&gt; {
      ident    =&gt; &quot;Tester($0)&quot;,
      to_self  =&gt; 1,
      facility =&gt; undef,
    },
  };
</pre>
<p>This will set up the logger and re-export it, and will properly die if anything else attempts to initialize the logger to something else.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
