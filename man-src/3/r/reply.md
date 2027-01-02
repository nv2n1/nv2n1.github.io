---
title: "Reply(3)"
name: "reply"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply/"
description: "Reply – read, eval, print, loop, yay!"
---

<p>Reply – read, eval, print, loop, yay!</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  use Reply;
  Reply-&gt;new(config =&gt; "$ENV{HOME}/.replyrc")-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: This is an early release, and implementation details of this module are still very much in flux. Feedback is welcome!</p>
<p>Reply is a lightweight, extensible REPL for Perl. It is plugin-based (see Reply::Plugin), and through plugins supports many advanced features such as coloring and pretty printing, readline support, and pluggable commands.</p> <h2>METHODS</h2> <h3>new(%opts)</h3>
<p>Creates a new Reply instance. Valid options are:</p>
<dl> 
<dt>config</dt> 
<dd>Name of a configuration file to load. This should contain INI-style configuration for plugins as described above.</dd> 
<dt>plugins</dt> 
<dd>An arrayref of additional plugins to load.</dd>
</dl> <h3>run</h3>
<p>Runs the repl. Will continue looping until the &quot;read_line&quot; callback returns undef (typically when the user presses &quot;Ctrl+D&quot;), or the &quot;loop&quot; callback returns false (by default, the &quot;#q&quot; command quits the repl in this way).</p> <h3>step($line, $verbose)</h3>
<p>Runs a single iteration of the repl. If $line is given, it will be used as the string to evaluate (and the &quot;prompt&quot; and &quot;read_line&quot; callbacks will not be called). If $verbose is true, the prompt and line will be displayed as though they were typed. Returns true if the repl can continue, and false if it was requested to quit.</p> <h2>CONFIGURATION</h2>
<p>Configuration uses an INI-style format similar to the configuration format of Dist::Zilla. Section names are used as the names of plugins, and any options within a section are passed as arguments to that plugin. Plugins are loaded in order as they are listed in the configuration file, which can affect the results in some cases where multiple plugins are hooking into a single callback (see Reply::Plugin for more information).</p>
<p>In addition to plugin configuration, there are some additional options recognized. These must be specified at the top of the file, before any section headers.</p>
<dl> 
<dt>script_file</dt> 
<dd>This contains a filename whose contents will be evaluated as perl code once the configuration is done being loaded.</dd> 
<dt>script_line&lt;<i>n</i>&gt;</dt> 
<dd>Any options that start with &quot;script_line&quot; will be sorted by their key and then each value will be evaluated individually once the configuration is done being loaded. <p>NOTE: this is currently a hack due to the fact that Config::INI doesn't support multiple keys with the same name in a section. This may be fixed in the future to just allow specifying &quot;script_line&quot; multiple times.</p> </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/doy/reply/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Devel::REPL</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc Reply
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Reply&gt;</p> </li> <li>Github <p>&lt;https://github.com/doy/reply&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Reply&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Reply&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
