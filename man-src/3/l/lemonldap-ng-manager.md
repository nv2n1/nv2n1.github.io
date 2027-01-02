---
title: "Lemonldap::NG::Manager(3)"
name: "lemonldap-ng-manager"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-manager/"
description: "Lemonldap::NG::Manager – Perl extension for managing Lemonldap::NG Web-SSO system."
---

<p>Lemonldap::NG::Manager – Perl extension for managing Lemonldap::NG Web-SSO system.</p> <h2>SYNOPSIS</h2>
<p>Use any of Plack launcher. Example:</p><pre><code>  #!/usr/bin/env plackup
  
  use Lemonldap::NG::Manager;
  
  # This must be the last instruction ! See PSGI for more
  Lemonldap::NG::Manager-&gt;run($opts);</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Manager provides a web interface to manage Lemonldap::NG Web-SSO system.</p>
<p>The Perl part of Lemonldap::NG::Manager is the REST server. Web interface is written in Javascript, using AngularJS framework and can be found in `site` directory. The REST API is described in REST-API.md file provided in source tree.</p>
<p>Lemonldap::NG Manager uses Plack to be CGI, FastCGI and so on compatible. It inherits of Lemonldap::NG::Handler::PSGI::Router</p> <h2>ORGANIZATION</h2>
<p>Lemonldap::NG Manager contains 6 parts:</p>
<dl> 
<dt>Configuration management</dt> 
 
<dt>Session explorer</dt> 
 
<dt>Notification explorer</dt> 
 
<dt>Second Factors manager</dt> 
 
<dt>Configuration builder (see Lemonldap::NG::Manager::Build</dt> 
 
<dt>Command line interface (see Lemonldap::NG::Manager::Cli</dt> 

</dl> <h3>Static files generation</h3>
<p>`scripts/jsongenerator.pl` file uses Lemonldap::NG::Manager::Build::Attributes, Lemonldap::NG::Manager::Build::Tree and Lemonldap::NG::Manager::Build::CTrees to generate</p>
<dl> 
<dt>`site/htdocs/static/struct.json`:</dt> 
<dd>main file containing the tree view;</dd> 
<dt>`site/htdocs/static/js/conftree.js`:</dt> 
<dd>generates Virtualhosts, SAML and OpenID-Connect partners sub-trees;</dd> 
<dt>`Lemonldap::NG::Common::Conf::ReConstants`:</dt> 
<dd>constants used by all Perl manager components;</dd> 
<dt>`Lemonldap::NG::Common::Conf::DefaultValues`:</dt> 
<dd>constants used to read configuration.</dd>
</dl> <h2>PARAMETERS</h2>
<p>You can use a hash ref to override any LemonLDAP::NG parameter. Currently, you can specify where your lemonldap-ng.ini file is:</p>

<pre>  Lemonldap::NG::Manager-&gt;run( { confFile =&gt; '/path/to/lemonldap-ng.ini' } );
</pre> <h3>lemonldap-ng.ini parameters</h3>
<p>You can override any configuration parameter in lemonldap-ng.ini, but some are required and can't be set to global configuration (as any Lemonldap::NG module, you can also fix them in $opts hash ref passed as argument to <b>run()</b> or <b>new()</b>).</p>

<pre>  [manager]
  ;protection:     choose one of none, authenticate, manager as explain in
  ;                Lemonldap::NG::Handler::PSGI::Router doc.
  protection     = manager
  
  ;enabledModules: Modules to display. Default to `conf, sessions, notifications, 2ndFA`
  enabledModules = conf, sessions, notifications, 2ndFA
  
  ;logLevel:       choose one of error, warn, notice, info, debug
  ;                See Lemonldap::NG::Common::PSGI doc for more
  logLevel       = notice
  
  ;staticPrefix:   set here the URI path to static content
  ;                See Lemonldap::NG::Common::PSGI doc for more
  staticPrefix   = static/
  
  ;languages:      Available interface languages
  languages      = en, fr
  
  ;templateDir:    path to the directory containing HTML templates
  ;                See Lemonldap::NG::Common::PSGI doc for more
  templateDir    = /usr/share/lemonldap-ng/manager/
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p>
<p>Note that if you want to post a ticket for a conf upload problem, please see Lemonldap::NG::Manager::Conf::Parser before.</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
