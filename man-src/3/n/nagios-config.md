---
title: "Nagios::Config(3)"
name: "nagios-config"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nagios-config/"
description: "Nagios::Config – Parser for the Nagios::Object set of perl modules"
---

<p>Nagios::Config – Parser for the Nagios::Object set of perl modules</p> <h2>DESCRIPTION</h2>
<p>Ties all of the Nagios::Object modules together, doing all the parsing and background stuff so you don't have to.</p>
<p>All of the methods of Nagios::Object::Config and Nagios::Config::File are inherited by this module.</p> <h2>SYNOPSIS</h2>
<pre><code> my $nagios_cfg = Nagios::Config-&gt;new( "nagios.cfg" );
 my @host_objects = $nagios_cfg-&gt;list_hosts();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new Nagios::Config object, which will parse a Nagios main configuration file and all of it's object configuration files. The resource configuration file is not parsed - for that, use Nagios::Config::File.  <pre> my $cf = Nagios::Config-&gt;new( Filename =&gt; $configfile );
 my $cf = Nagios::Config-&gt;new( Filename =&gt; $configfile, Version =&gt; 1 );
 my $cf = Nagios::Config-&gt;new( Filename =&gt; $configfile, Version =&gt; 2 );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Tobey &lt;tobeya@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Nagios::Config::File, Nagios::Object::Config, Nagios::Object</p>
