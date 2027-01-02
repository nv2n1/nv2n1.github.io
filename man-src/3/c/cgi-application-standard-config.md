---
title: "CGI::Application::Standard::Config(3)"
name: "cgi-application-standard-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-standard-config/"
description: "CGI::Application::Standard::Config – Define a standard configuration API for CGI::Application"
---

<p><br/>
Last updated: Sat Feb 18 23:42:29 EST 2006</p><h2>NAME</h2>
<p>CGI::Application::Standard::Config -- Define a standard configuration API for CGI::Application</p> <h2>RATIONALE</h2>
<p>This module defines a minimum standard interface that configuration plugins for CGI::Application should meet. Having such a standard allows other plugin authors to rely on basic configuration functionality without coding exceptions for several configuration modules, or giving up on such integration.</p> <h2>SYNOPSIS</h2>
<h3>For Average Users</h3><p>Simply load the config plugin before other modules that might use it:</p><pre><code>  use CGI::Application::Plugin::ConfigAuto;
  use CGI::Application::Plugin::Session;</code></pre><h3>For Configuration plugin authors</h3><p>Configuration plugin authors only need to follow the standards documented below.</p><h3>For other plugin authors who wish to rely on the standard</h3><p>Plugin authors who want to possibly use this standard can do so by simply using this module:</p><pre><code>  package CGI::Application::Plugin::Session;
  use CGI::Application::Standard::Config;</code></pre><p>If a standards complaint config module hasn't already been loaded a stub for config() will be added which will safely return "undef".</p><p>Example use by another plugin</p><p>Here code first tries to get configuration details first from a config file, then from options passed to a plugin-specific config method, and finally applies defaults if no configuration options are found.</p><pre><code> my $session_options = $self-&gt;config('Session_options')
                                      || $self-&gt;session_config()
                                      || $self-&gt;session_defaults;</code></pre><h2>Standard Interface Definition</h2>
<p>The following defines a minimum standard for configuration plugins to meet.</p>
<p>Config plugins are free to provide to additional functionality.</p>
<p>Configuration plugins are also encourage to explicitly document that they are using &quot;CGI::Application::Standard::Config&quot;.</p>
<p>If there are existing methods that follow the standard but have different names, you can use this example to always export your method:</p>

<pre>  sub import {
    my $app = caller;
    no strict 'refs';
    my $full_name = $app . '::config';
    # Change cfg to your config()-compliant method name
    *$full_name = \&amp;cfg;
    CGI::Application::Plugin::YourNameHere-&gt;export_to_level(1,@_);
  }
</pre> <h3>$self-&gt;std_config</h3>
<p>This method should be exported by default to simply declare that you meet the standard report which version of the standard you meet. This simple implementation is recommended:</p>

<pre> sub std_config { return 1; }
</pre> <h3>$self-&gt;config</h3>
<p>The intended use is to load to read-only configuration details once from a config file at start up time.</p>
<p>This service is provided by plugins (list below). They must support at at least this syntax:</p>

<pre> my $value = $self-&gt;config('key');
</pre>
<p>By default, &quot;config()&quot; simply returns undef, making it safe for other plugins to directly to check if &quot;$self-&quot;config('key')&gt; returns the value it needs.</p>
<p><b>config()</b> must be exported by default.</p>
<p>For applications that need little configuration, <b>config()</b> is not necessary-- using &quot;PARAMS&quot; in an instance script should suffice.</p>
<p>Also, the &quot;param()&quot; is the appropriate method to use to set a configuration value at run time.</p>
<p>Configuration plugins that provide at least this basic API include:</p>
<dl> 
<dt>CGI::Application::Plugin::ConfigAuto.</dt> 

</dl>
<p><i>Standard config variables</i></p>
<p>Users are encouraged to use these standard config variable names, to ease compatibility between plugins:</p>

<pre> ROOT_URI - A URI corresponding to the project root (http://foo.com/proj )
 ROOT_DIR - a file system path to the same location ( /home/joe/www/proj )
</pre>
<p>All-caps are used to denote that config variables are essentially global constants.</p>
<p>Why URI and not URL? The wikipedia explains:</p>

<pre>  The contemporary point of view among the working group that oversees URIs is
  that the terms URL and URN are context-dependent aspects of URI and rarely
  need to be distinguished. Furthermore, the term URL is increasingly becoming
  obsolete, as it is rarely necessary to differentiate between URLs and URIs,
  in general.
</pre> <h2>Standard Version</h2>
<p>This is 1.0 of the CGI::Application <b>config()</b> standard.</p> <h2>AUTHOR</h2>
<p>Written by Mark Stosberg &lt;mark@summersault.com&gt; with input from the CGI::Application community.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2008, Mark Stosberg. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
