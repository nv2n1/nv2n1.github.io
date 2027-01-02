---
title: "Lemonldap::NG::Portal(3)"
name: "lemonldap-ng-portal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal/"
description: "Lemonldap::NG::Portal – The authentication portal part of Lemonldap::NG Web-SSO system."
---

<p>Lemonldap::NG::Portal – The authentication portal part of Lemonldap::NG Web-SSO system.</p> <h2>SYNOPSIS</h2>
<p>Use any of Plack launcher. Example:</p><pre><code>  #!/usr/bin/env plackup
  
  use Lemonldap::NG::Portal;
  
  # This must be the last instruction! See PSGI for more
  Lemonldap::NG::Portal-&gt;run($opts);</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG is a modular Web-SSO based on Apache::Session modules. It provides an easy way to build a secured area to protect applications with very few changes.</p>
<p>Lemonldap::NG manages both authentication and authorization. Furthermore it provides headers for accounting. So you can have a full AAA protection for your web space as described below.</p>
<p>Lemonldap::NG::Portal provides portal components. See &lt;http://lemonldap-ng.org&gt; for more.</p> <h2>KINEMATICS</h2>
<p>The portal object is based on Lemonldap::NG::Handler::Try: underlying handler tries to authenticate user and follows initialized auth / unauth routes.</p> <h3>Initialization</h3>
<p>Initialization process subscribes portal to handler configuration reload and requests handler initialization (Lemonldap::NG::Portal::Main::Init). So configuration is read by handler at each reload.</p>
<p>During configuration reload, each enabled components are loaded as plugins:</p>
<dl> 
<dt>authentication module</dt> 
 
<dt>userDB module</dt> 
 
<dt>other enabled plugins (issuers,...)</dt> 

</dl>
<p><b>init()</b> is called for each plugin. If a plugin initialization fails (<b>init()</b> returns 0), the portal responds a 500 status code for each request.</p>
<p>See Lemonldap::NG::Portal::Main::Plugin to see how to write modules.</p> <h3>Main route</h3>
<p>The &quot;/&quot; route is declared in Lemonldap::NG::Portal::Main::Init. It points to different methods in Lemonldap::NG::Portal::Main::Run. Theses methods select methods to call in the process and call <b>do()</b>.</p>
<p><b>do()</b> stores methods to call in $req-&gt;steps and launches <b>Lemonldap::NG::Portal::Main::Process::process()</b>. This method removes each method stored in $req-&gt;steps and launches it. If the result is PE_OK, <b>process()</b> continues, else it returns the error code.</p>
<p>If it is an Ajax request, <b>do()</b> responds in JSON format else it manages redirection if any. Else it calls <b>Lemonldap::NG::Portal::Main::Display::display()</b> to load template and arguments, and launches <b>Lemonldap::NG::Common::PSGI::sendHtml()</b> using them.</p> <h2>DEVELOPER INSTRUCTIONS</h2>
<p>Portal main object is defined in Lemonldap::NG::Portal::Main::* classes. Other components are plugins. Plugins do not have to store any hash key in main object.</p>
<p>Main and plugin keys must be set during initialization process. They must be read-only during requests receiving.</p>
<p>The Lemonldap::NG::Portal::Main::Request request has fixed keys. A plugin that wants to store a temporary key must store it in &quot;$req-&gt;data&quot; or use defined keys, but it must never create a root key. Plugin keys may have explicit names to avoid conflicts.</p>
<p>Whole configuration is always available. It is stored in $self-&gt;conf. It must not be modified by any components even during initialization process or receiving request (during initialization, copy the value in the plugin namespace instead).</p>
<p>All plugins can access to portal methods using $self-&gt;p which points to portal main object. Some main methods are mapped to the plugin namespace:</p>
<dl> 
<dt><b>logger()</b> accessor to log</dt> 
 
<dt><b>userLogger()</b> accessor to log user actions</dt> 
 
<dt><b>error()</b> accessor (use it to store error during initialization)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Most of the documentation is available on &lt;http://lemonldap-ng.org&gt; website</p> <h3>OTHER POD FILES</h3>
<dl> 
<dt>Writing an authentication module: Lemonldap::NG::Portal::Auth</dt> 
 
<dt>Writing a UserDB module: Lemonldap::NG::Portal::UserDB</dt> 
 
<dt>Writing a second factor module: Lemonldap::NG::Portal::Main::SecondFactor</dt> 
 
<dt>Writing an issuer module: Lemonldap::NG::Portal::Main::Issuer</dt> 
 
<dt>Writing another plugin: Lemonldap::NG::Portal::Main::Plugin</dt> 
 
<dt>Request object: Lemonldap::NG::Portal::Main::Request</dt> 
 
<dt>Adding parameters in the manager: Lemonldap::NG::Manager::Build</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
