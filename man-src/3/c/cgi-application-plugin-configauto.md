---
title: "CGI::Application::Plugin::ConfigAuto(3)"
name: "cgi-application-plugin-configauto"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-configauto/"
description: "CGI::Application::Plugin::ConfigAuto – Easy config file management for CGI::Application"
---

<p>CGI::Application::Plugin::ConfigAuto – Easy config file management for CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code> use CGI::Application::Plugin::ConfigAuto (qw/cfg/);</code></pre><p>In your instance script:</p><pre><code> my $app = WebApp-&gt;new(PARAMS =&gt; { cfg_file =&gt; 'config.pl' });
 $app-&gt;run();</code></pre><p>In your application module:</p><pre><code> sub my_run_mode {
    my $self = shift;
    # Access a config hash key directly 
    $self-&gt;cfg('field');
       
    # Return config as hash
    %CFG = $self-&gt;cfg; 
 }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::ConfigAuto adds easy access to config file variables to your CGI::Application modules. Lazy loading is used to prevent the config file from being parsed if no configuration variables are accessed during the request. In other words, the config file is not parsed until it is actually needed. The Config::Auto package provides the framework for this plugin.</p> <h2>RATIONALE</h2>
<p>&quot;CGI::Application&quot; promotes re-usable applications by moving a maximal amount of code into modules. For an application to be fully re-usable without code changes, it is also necessary to store configuration variables in a separate file.</p>
<p>This plugin supports multiple config files for a single application, allowing config files to override each other in a particular order. This covers even complex cases, where you have a global config file, and second local config file which overrides a few variables.</p>
<p>It is recommended that you to declare your config file locations in the instance scripts, where it will have minimum impact on your application. This technique is ideal when you intend to reuse your module to support multiple configuration files. If you have an application with multiple instance scripts which share a single config file, you may prefer to call the plugin from the <b>setup()</b> method.</p> <h2>DECLARING CONFIG FILE LOCATIONS</h2>
<pre> # In your instance script
 # value can also be an arrayref of config files
 my $app = WebApp-&gt;new(PARAMS =&gt; { cfg_file =&gt; 'config.pl' })
 # OR ... 
 # Pass in an array of config files, and they will be processed in order.  
 $app-&gt;cfg_file('../../config/config.pl');
</pre>
<p>Your config files should be referenced using the syntax example above. Note that the key &quot;config_files&quot; can be used as alternative to cfg_file.</p>
<p>The format is detected automatically using Config::Auto. It it known to support the following formats: colon separated, space separated, equals separated, XML, Perl code, and Windows INI. See that modules documentation for complete details.</p> <h2>METHODS</h2> <h3><b>cfg()</b></h3>
<pre> # Access a config hash key directly 
 $self-&gt;cfg('field');
    
 # Return config as hash
 my %CFG = $self-&gt;cfg; 
 # return as hashref
 my $cfg_href = $self-&gt;cfg;
</pre>
<p>A method to access project configuration variables. The config file is parsed on the first call with a perl hash representation stored in memory. Subsequent calls will use this version, rather than re-reading the file.</p>
<p>In list context, it returns the configuration data as a hash. In scalar context, it returns the configuration data as a hashref.</p> <h3><b>config()</b></h3>
<p>&quot;<b>config()</b>&quot; in CGI::Application::Standard::Config is provided as an alias to <b>cfg()</b> for compliance with CGI::Application::Standard::Config. It always exported by default per the standard.</p> <h3><b>std_config()</b></h3>
<p>&quot;<b>std_config()</b>&quot; in CGI::Application::Standard::Config is implemented to comply with CGI::Application::Standard::Config. It's for developers. Users can ignore it.</p> <h3><b>cfg_file()</b></h3>
<pre> # Usual
 $self-&gt;cfg_file('my_config_file.pl');
    
 # Supply the first format, guess the second
 $self-&gt;cfg_file('my_config_file.pl',{ format =&gt; 'perl' } );
</pre>
<p>Supply an array of config files, and they will be processed in order. If a hash reference if found it, will be used to supply the format for the previous file in the array.</p> <h2>FILE FORMAT HINTS</h2> <h3>Perl</h3>
<p>Here's a simple example of my favorite config file format: Perl. Having the &quot;shebang&quot; line at the top helps &quot;Config::Auto&quot; to identify it as a Perl file. Also, be sure that your last statement returns a hash reference.</p>

<pre>    #!/usr/bin/perl
    my %CFG = ();
    # directory path name
    $CFG{DIR} = '/home/mark/www';
    # website URL
    $CFG{URL} = 'http://mark.stosberg.com/';
    \%CFG;
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application CGI::Application::Plugin::ValidateRM CGI::Application::Plugin::DBH CGI::Application::Standard::Config. <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Mark Stosberg &quot;mark@summersault.com&quot;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2004 - 2011 Mark Stosberg &quot;mark@summersault.com&quot;</p>
<p>This library is free software. You can modify and or distribute it under the same terms as Perl itself.</p>
