---
title: "Browser::Open(3)"
name: "browser-open"
section: "3"
letter: "b"
url: "/docs/linux/man/3-browser-open/"
description: "Browser::Open – open a browser in a given URL"
---

<p>Browser::Open – open a browser in a given URL</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use Browser::Open qw( open_browser );
    
    ### Try commands specific to the current Operating System
    my $ok = open_browser($url);
    # ! defined($ok): no recognized command found
    # $ok == 0: command found and executed
    # $ok != 0: command found, error while executing
    
    ### Try all known commands
    my $ok = open_browser($url, 1);</code></pre><h2>DESCRIPTION</h2>
<p>The functions optionaly exported by this module allows you to open URLs in the user browser.</p>
<p>A set of known commands per OS-name is tested for presence, and the first one found is executed. With an optional parameter, all known commands are checked.</p>
<p>The &quot;open_browser&quot; uses the system() function to execute the command. If you want more control, you can get the command with the &quot;open_browser_cmd&quot; or &quot;open_browser_cmd_all&quot; functions and then use whatever method you want to execute it.</p> <h2>API</h2>
<p>All functions are <b>not</b> exported by default. You must ask for them explicitly.</p> <h3>open_browser</h3>
<pre>    my $ok = open_browser($url, $all);
</pre>
<p>Find an appropriate command and executes it with your $url. If $all is false, the default, only commands that match the current OS will be tested. If true, all known commands will be tested.</p>
<p>If no command was found, returns &quot;undef&quot;.</p>
<p>If a command is found, returns the exit code of the execution attempt, 0 for success. See the system() for more information about this exit code.</p>
<p>If no $url is given, an exception will be thrown: &quot;Missing required parameter $url&quot;.</p> <h3>open_browser_cmd</h3>
<pre>    my $cmd = open_browser_cmd();
</pre>
<p>Returns the best command found to open a URL on your system.</p>
<p>If no command was found, returns &quot;undef&quot;.</p> <h3>open_browser_cmd_all</h3>
<pre>    my $cmd = open_browser_cmd_all();
</pre>
<p>Returns the first command found to open a URL.</p>
<p>If no command was found, returns &quot;undef&quot;.</p> <h2>AUTHOR</h2>
<p>Pedro Melo, &quot;&lt;melo at cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Pedro Melo.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
