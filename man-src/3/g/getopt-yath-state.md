---
title: "Getopt::Yath::State(3)"
name: "getopt-yath-state"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-state/"
description: "Getopt::Yath::State – Representation of the result of parsing command-line options."
---

<p>Getopt::Yath::State – Representation of the result of parsing command-line options.</p> <h2>DESCRIPTION</h2>
<p>This object is returned by &quot;parse_options&quot; in Getopt::Yath (and &quot;process_args&quot; in Getopt::Yath::Instance). It holds the parsed settings, any skipped or remaining arguments, the stop token (if any), environment variable changes, cleared options, and the modules whose options were used.</p>
<p>This object is a blessed hash, so hash-key access (e.g., &quot;$state-&gt;{settings}&quot;) continues to work for backwards compatibility. However, accessor methods are preferred.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $state = parse_options(\@ARGV, stops =&gt; ['--']);
    my $settings = $state-&gt;settings;     # Getopt::Yath::Settings object
    my $remains  = $state-&gt;remains;      # args after a stop token
    my $skipped  = $state-&gt;skipped;      # skipped non-options
    my $stop     = $state-&gt;stop;         # what token stopped parsing
    my $env      = $state-&gt;env;          # env vars that were/would be set
    my $cleared  = $state-&gt;cleared;      # options cleared via --no-opt
    my $modules  = $state-&gt;modules;      # modules whose options were used</code></pre><h2>METHODS</h2>
<dl> 
<dt>$settings = $state-&gt;settings</dt> 
<dd>Returns the Getopt::Yath::Settings object containing all parsed option values organized by group.</dd> 
<dt>$arrayref = $state-&gt;skipped</dt> 
<dd>Returns an arrayref of arguments that were skipped during parsing (when &quot;skip_non_opts&quot; or &quot;skip_invalid_opts&quot; is enabled).</dd> 
<dt>$arrayref = $state-&gt;remains</dt> 
<dd>Returns an arrayref of arguments that were not processed, typically those appearing after a stop token such as &quot;--&quot;.</dd> 
<dt>$string = $state-&gt;stop</dt> 
 
<dt>$state-&gt;set_stop($token)</dt> 
<dd>Returns the token that caused parsing to stop (e.g., &quot;--&quot;, &quot;::&quot;), or &quot;undef&quot; if parsing completed normally. &quot;set_stop&quot; is used internally during parsing.</dd> 
<dt>$hashref = $state-&gt;env</dt> 
<dd>Returns a hashref of environment variable changes. Keys are variable names, values are what was (or would have been, with &quot;no_set_env&quot;) set. A value of &quot;undef&quot; means the variable was cleared.</dd> 
<dt>$hashref = $state-&gt;cleared</dt> 
<dd>Returns a hashref tracking which options were explicitly cleared via &quot;--no-opt&quot;. Structure is &quot;{ group_name =&gt; { field_name =&gt; 1 } }&quot;.</dd> 
<dt>$hashref = $state-&gt;modules</dt> 
<dd>Returns a hashref of modules whose options were used during parsing. Keys are module names, values are usage counts.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
