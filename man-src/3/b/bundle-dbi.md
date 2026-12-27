---
title: "Bundle::DBI(3)"
name: "bundle-dbi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bundle-dbi/"
description: "Bundle::DBI – A bundle to install DBI and required modules."
---

<p>Bundle::DBI – A bundle to install DBI and required modules.</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MCPAN -e 'install Bundle::DBI'</code></pre><h2>CONTENTS</h2>
<p>DBI - for to get to know thyself</p>
<p>DBI::Shell 11.91 - the DBI command line shell</p>
<p>Storable 2.06 - for DBD::Proxy, DBI::ProxyServer, DBD::Forward</p>
<p>Net::Daemon 0.37 - for DBD::Proxy and DBI::ProxyServer</p>
<p>RPC::PlServer 0.2016 - for DBD::Proxy and DBI::ProxyServer</p>
<p>DBD::Multiplex 1.19 - treat multiple db handles as one</p> <h2>DESCRIPTION</h2>
<p>This bundle includes all the modules used by the Perl Database Interface (DBI) module, created by Tim Bunce.</p>
<p>A <i>Bundle</i> is a module that simply defines a collection of other modules. It is used by the CPAN module to automate the fetching, building and installing of modules from the CPAN ftp archive sites.</p>
<p>This bundle does not deal with the various database drivers (e.g. DBD::Informix, DBD::Oracle etc), most of which require software from sources other than CPAN. You'll need to fetch and build those drivers yourself.</p> <h2>AUTHORS</h2>
<p>Jonathan Leffler, Jochen Wiedmann and Tim Bunce.</p>
