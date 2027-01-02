---
title: "Net::Route(3)"
name: "net-route"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-route/"
description: "Net::Route – Portable interface to the routing table"
---

<p>Net::Route – Portable interface to the routing table</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Route::Table;
    my $table_ref = Net::Route::Table-&gt;from_system();
    my $route_ref = $table_ref-&gt;default_route();
    print "Default gateway: ", $route_ref-&gt;gateway(), "\n";</code></pre><h2>VERSION</h2>
<p>Version 0.02, $Revision: 372 $</p> <h2>DESCRIPTION</h2> <h3>The Net::Route Module</h3>
<p>Every OS provides its custom interface to the routing table: Linux' &quot;route&quot; utility is different from BSD's &quot;route show&quot;, from Windows' &quot;route print&quot;, etc. Parsing all these different output styles in an (otherwise portable) script can quickly become inconvenient.</p>
<p>Net::Route abstracts the system specifics and provides a single, portable interface.</p> <h3>The Net::Route Class</h3>
<p>Net::Route objects represent single entries from a Net::Route::Table.</p> <h2>INTERFACE</h2>
<p>This documents Net::Route as a class. To know how to use the module, refer to the synopsis or Net::Route::Table (the entry point from a user perspective).</p> <h3>Object Methods</h3>
<p><i></i><b><i>destination()</i></b><i></i></p>
<p><i></i><b><i>gateway()</i></b><i></i></p>
<p><i></i><b><i>metric()</i></b><i></i></p>
<p><i></i><b><i>interface()</i></b><i></i></p>
<p><i></i><b><i>is_active()</i></b><i></i></p>
<p><i></i><b><i>is_dynamic()</i></b><i></i></p> <h2>INSTALLING DEPENDENCIES ON SUN SOLARIS SYSTEMS WITH GCC</h2>
<p>The perl interpreter shipped with Solaris was compiled with Sun's proprietary C compiler, and therefore attempts to compile XS modules with the same tool and options. However, Solaris comes by default with the GNU C Compiler (&quot;gcc&quot;) only, which has its own set of incompatible command-line arguments. Mixing these two to compile &quot;XS&quot; Perl modules doesn't work.</p>
<p>Therefore, when you need to install CPAN modules (such as Net::Route's dependencies) which make use of &quot;XS&quot; (C code) on a system without the Sun C Compiler, you have to use the wrapper script provided by Sun which will invoke &quot;gcc&quot; correctly (replace &quot;Module&quot; as needed):</p>

<pre>  /usr/perl5/bin/perlgcc -MCPAN -e 'install Module'.
</pre> <h2>STATUS AND ROADMAP</h2>
<p>Please refer to the Changes file for a detailed history.</p> <h3>0.01 - First Public Release</h3>
<p>Net::Route meets our goals for a first public release:</p>
<ul> <li>It can list all routes</li> <li>It can get the default route</li> <li>It can provide the most common characteristics of routes</li> <li>It is portable on Linux, Solaris and Windows</li>
</ul>
<p>Net::Route is used in other Straton IT (&lt;http://en.straton-it.fr/&gt;) software, such as Cancerbero 0.7 (&lt;http://en.straton-it.fr/open-source/cancerbero-07&gt;) and Confdump/Sys (&lt;http://confdump.sourceforge.net/&gt;).</p> <h3>0.xx - Community Releases</h3>
<p>These releases will include features and bugfixes suggested, reported and/or contributed by the community. For example:</p>
<ul> <li>Differentiating between &quot;Net::Route&quot;-as-a-class and &quot;Net::Route&quot;-as-a-module</li> <li>Support for more operating systems</li> <li>Getting rid of CPAN dependencies that are troublesome to install on some platforms.</li> <li>Your idea (&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Net-Route&gt;) here...</li>
</ul>
<p>The API might change somewhat, if necessary.</p> <h3>1.0 - API Freeze</h3>
<p>When appropriate (according to the user reports), we will freeze the interface and release version 1.0.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-route at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Net-Route&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Net::Route
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Net-Route&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Net-Route&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Net-Route&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Net-Route&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Created by Alexandre Storoz, &quot;&lt;astoroz@straton-it.fr&gt;&quot;</p>
<p>Maintained by Thomas Equeter, &quot;&lt;tequeter@straton-it.fr&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2009 Straton IT.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
