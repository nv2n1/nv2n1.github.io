---
title: "Monitoring::Livestatus::Class(3)"
name: "monitoring-livestatus-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-livestatus-class/"
description: "Monitoring::Livestatus::Class – Object-Oriented interface for Monitoring::Livestatus"
---

<p>Monitoring::Livestatus::Class – Object-Oriented interface for Monitoring::Livestatus</p> <h2>DESCRIPTION</h2>
<p>This module is an object-oriented interface for Monitoring::Livestatus</p>
<p><b>The module is still in an early stage of development, there can be some</b> <b>api changes between releases.</b></p> <h2>REPOSITORY</h2>
<pre>    Git: http://github.com/rbo/Monitoring-Livestatus-Class
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Monitoring::Livestatus::Class;
    my $class = Monitoring::Livestatus::Class-&gt;new(
        peer =&gt; '/var/lib/nagios3/rw/livestatus.sock'
    );
    my $hosts = $class-&gt;table('hosts');
    my @data = $hosts-&gt;columns('display_name')-&gt;filter(
        { display_name =&gt; { '-or' =&gt; [qw/test_host_47 test_router_3/] } }
    )-&gt;hashref_array();
    print Dumper \@data;</code></pre><h2>ATTRIBUTES</h2> <h3>peer</h3>
<p>Connection point to the status check_mk livestatus addon. This can be a unix domain or tcp socket.</p>
<p><i>Socket</i></p>

<pre>    my $class = Monitoring::Livestatus::Class-&gt;new(
        peer =&gt; '/var/lib/nagios3/rw/livestatus.sock'
    );
</pre>
<p><i>TCP Connection</i></p>

<pre>    my $class = Monitoring::Livestatus::Class-&gt;new(
        peer =&gt; '192.168.1.1:2134'
    );
</pre> <h2>METHODS</h2> <h3>table_sources</h3>
<p>Arguments: none</p>
<p>Returns: @list</p>
<p>Get a list of all table class names.</p> <h3>table</h3>
<p>Arguments: $table_name</p>
<p>Returns: $table_object</p>
<p>Returns a table object based on Monitoring::Livestatus::Class::Base::Table</p> <h2>INTERNAL METHODS</h2>
<dl> 
<dt>BUILD</dt> 
<dd>Initializes the internal Monitoring::Livestatus object.</dd> 
<dt>TRACE</dt> 
<dd>Get the trace level</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2> <h3>MONITORING_LIVESTATUS_CLASS_TRACE</h3>
<p>Print tracer output from this object.</p> <h3>MONITORING_LIVESTATUS_CLASS_TEST_PEER</h3>
<p>Set peer for live tests.</p> <h2>AUTHOR</h2>
<p>Robert Bohne, &quot;&lt;rbo at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>nierlein: Sven Nierlein &lt;nierlein@cpan.org&gt;</p> <h2>TODO:</h2>
<dl> 
<dt>•</dt> 
<dd>Bettering the documentation</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-Monitoring-Livestatus-Class at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Monitoring-Livestatus-Class&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Monitoring::Livestatus::Class
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Monitoring-Livestatus-Class&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Monitoring-Livestatus-Class&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Monitoring-Livestatus-Class&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Monitoring-Livestatus-Class/&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Robert Bohne.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
