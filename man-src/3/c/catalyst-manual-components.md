---
title: "Catalyst::Manual::Components(3)"
name: "catalyst-manual-components"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-components/"
description: "Catalyst::Manual::Components – Reuseable components for Catalyst applications"
---

<p>Catalyst::Manual::Components – Reuseable components for Catalyst applications</p> <h2>DESCRIPTION</h2>
<p>This section lists the some of the components (and plugins) that are available to extend the runtime functionality of Catalyst. Most components are not distributed with Catalyst but should be available from CPAN. They typically require additional modules from CPAN.</p>
<p>This list may well be outdated by the time you read this, and some plugins may be deprecated, or, conversely, may now part of core Catalyst. Be sure to check the Catalyst:: and CatalystX:: namespaces for additional components, and consult the mailing list ( &lt;http://wiki.catalystframework.org/wiki/Support&gt; ) for advice on the current status or preferred use of your chosen plugin/framework.</p> <h2>PLUGINS</h2>
<p>Take care with plugins! In general with a plugin ask &quot;should this be acting globally on my application?&quot;. If not it should be a Controller Role (e.g. see Catalyst::TraitFor::Controller::reCAPTCHA.</p> <h3>Catalyst::Plugin::Account::AutoDiscovery</h3>
<p>Provides Account Auto-Discovery for Catalyst.</p> <h3>Catalyst::Plugin::Acme::Scramble</h3>
<p>Implements a demonstration showing how easily fluent speakers can read scrambled text if the first and last letters remain constant but the middle . Operates on text/plain and text/html served by your Catalyst application. This should really be a controller role, or even a View these days.</p> <h3>Catalyst::Plugin::Alarm</h3> <h3>Catalyst::Plugin::AtomPP</h3>
<p>Allows you to dispatch AtomPP methods.</p> <h3>Catalyst::Plugin::AtomServer</h3>
<p>A plugin that implements the necessary bits to make it easy to build an Atom API server for any Catalyst-based application.</p> <h3>Catalyst::Plugin::Authentication</h3>
<p>An infrastructure plugin for the Catalyst authentication framework. Now the recommended way to do any form of Authentication.</p>
<p>Note that newer versions of the authentication plugin allow multiple &quot;realms&quot;, so that you can authenticate users in different ways in different parts of your application.</p>
<p>This, however, has involved deprecating all classes in the &quot;Catalyst::Plugin::Authentication::Credential::&quot; and &quot;Catalyst::Plugin::Authentication::Store::&quot; namespaces.</p>
<p>These plugins are still usable, but they have mostly been replaced with new modules in the new namespace which will work together.</p>
<p><i>Available Credential modules:</i></p>
<p>Catalyst::Authentication::Credential::AuthTkt</p>
<p>Allows you to use the Apache::AuthTkt module with Catalyst.</p>
<p>Catalyst::Authentication::Credential::FBConnect</p>
<p>Allows you to authenticate Facebook users using the FBConnect API.</p>
<p>Catalyst::Authentication::Credential::Flickr</p>
<p>Provides authentication via Flickr, using its API.</p>
<p>Catalyst::Authentication::Credential::HTTP</p>
<p>Allows you to authenticate users using HTTP Basic or Digest authentication.</p>
<p>Catalyst::Authentication::Credential::HTTP::Proxy</p>
<p>Allows you to authenticate users against a remote web server offering HTTP authentication.</p>
<p>Catalyst::Authentication::Credential::Kerberos</p>
<p>Allows you to authenticate your users against a Kerberos server.</p>
<p>Catalyst::Authentication::Credential::OAuth</p>
<p>Allows you to authenticate users using their login on other websites supporting the OAuth protocol.</p>
<p>Catalyst::Authentication::Credential::OpenID</p>
<p>Allows you to authenticate users using their login on other websites supporting the OpenID protocol.</p>
<p>Catalyst::Authentication::Credential::Password</p>
<p>Takes a username (or userid) and a password, and tries various methods of comparing a password based on what the chosen store's user objects support. Part of the Authentication Framework Catalyst::Plugin::Authentication.</p>
<p>Catalyst::Authentication::Credential::RPX</p>
<p>Allows you to authenticate users using the RPX protocol.</p>
<p>Catalyst::Authentication::Credential::Remote</p>
<p>Allows you to authenticate users in Catalyst that have already been authenticated by your web server. This is useful for authenticating users with SSL Client certificates, and using NTLM or any other authentication protocol natively supported by your web server.</p>
<p>Catalyst::Authentication::Credential::Testing</p>
<p>Allows you to set the same password for all users, which is useful when you want to test logging in as multiple users or multiple types of user, without having to mock things, or set all users' passwords in your test suite.</p>
<p>Catalyst::Authentication::Credential::Authen::Simple</p>
<p>Allows any of the Authen::Simple family of modules to be used to authenticate users in Catalyst.</p>
<p><i>Available Store modules:</i></p>
<p>Catalyst::Authentication::Store::DBIx::Class</p>
<p>Does authentication and authorization against a DBIx::Class model.</p>
<p>Catalyst::Authentication::Store::Htpasswd</p>
<p>Uses Authen::Htpasswd to let your application use &quot;.htpasswd&quot; files for its authentication storage.</p>
<p>Catalyst::Authentication::Store::AuthTkt</p>
<p>This module implements the Catalyst::Authentication API for Apache::AuthTkt.</p>
<p>Catalyst::Authentication::Store::DBI</p>
<p>Allows you to use a plain DBI database connection to identify users.</p>
<p>Catalyst::Authentication::Store::Htpasswd</p>
<p>Allows you to use an Apache htpasswd type file to authenticate users.</p>
<p>Catalyst::Authentication::Store::KiokuDB</p>
<p>Authenticate users stored as objects in the KiokuDB object graph storage engine system.</p>
<p>Catalyst::Authentication::Store::LDAP</p>
<p>Authenticates users using an LDAP server.</p>
<p>Catalyst::Authentication::Store::Minimal</p>
<p>Lets you create a very quick and dirty user database in your application's config hash. Great for testing or getting up and running quickly.</p>
<p>Catalyst::Authentication::Store::Null</p>
<p>The Null store is a transparent store where any supplied user data is accepted. This is mainly useful for remotely authenticating credentials (e.g. OpenID) which may not be tied to any local storage.</p>
<p>Catalyst::Authentication::Store::RDBO</p>
<p>Allows access to authentication information stored in a database via a Rose::DB::Object class.</p>
<p>Catalyst::Authentication::Store::Tangram</p>
<p>Allows access to authentication information stored in a database via a Tangram class.</p>
<p>Catalyst::Authentication::Store::DBIx::Class</p>
<p>Allows access to authentication information stored in a database via a DBIx::Class class.</p>
<p>Catalyst::Authentication::Store::Jifty::DBI</p>
<p>Allows access to authentication information stored in a database via a Jifty::DBI class.</p>
<p>Catalyst::Authentication::User::Hash</p>
<p>An easy authentication user object based on hashes. See Catalyst::Authentication::Store::Minimal for more info.</p> <h3>Catalyst::Plugin::Authorization::ACL</h3>
<p>This module provides Access Control List style path protection, with arbitrary rules for Catalyst applications. It operates only on the Catalyst private namespace, at least at the moment.</p> <h3>Catalyst::Plugin::Authorization::Roles</h3>
<p>Catalyst::Plugin::Authorization::Roles provides role-based authorization for Catalyst based on Catalyst::Plugin::Authentication.</p> <h3>Catalyst::Plugin::AutoSession</h3>
<p>Catalyst::Plugin::AutoSession enables specified request parameters to generate session variables.</p> <h3>Catalyst::Plugin::Browser</h3>
<p>Extends Catalyst::Request by adding the capability of browser detection. It returns an instance of HTTP::BrowserDetect, which lets you get information from the client's user agent.</p> <h3>Catalyst::Plugin::Cache</h3>
<p>Provides a cache method enabling easy access to a shared cache implementing the &quot;Cache::&quot; APO, such as:</p>
<dl> 
<dt>FastMmap</dt> 
 
<dt>FileCache</dt> 
 
<dt>BerkeleyDB</dt> 
 
<dt>Memcached</dt> 
 
<dt>CHI</dt> 

</dl> <h3>Catalyst::Plugin::CGI::Untaint</h3> <h3>Catalyst::Plugin::Charsets::Japanese</h3>
<p>Provides specific charset handlers for the Japanese charsets.</p> <h3>Catalyst::Plugin::Compress::Bzip2</h3> <h3>Catalyst::Plugin::Compress::Deflate</h3> <h3>Catalyst::Plugin::Compress::Gzip</h3> <h3>Catalyst::Plugin::Compress::Zlib</h3> <h3>Catalyst::Plugin::ConfigLoader</h3>
<p>Provides a standard method for loading config files. Support exists for various formats. See Catalyst::Plugin::ConfigLoader::General Catalyst::Plugin::ConfigLoader::INI, Catalyst::Plugin::ConfigLoader::JSON, Catalyst::Plugin::ConfigLoader::Perl, Catalyst::Plugin::ConfigLoader::XML, and Catalyst::Plugin::ConfigLoader::YAML</p> <h3>Catalyst::Plugin::ConfigurablePathTo</h3> <h3>Catalyst::Plugin::Devel::InPageLogs</h3> <h3>Catalyst::Plugin::Devel::InPageLogs::Log</h3> <h3>Catalyst::Plugin::Dojo</h3> <h3>Catalyst::Plugin::Dumper</h3> <h3>Catalyst::Plugin::Email::Japanese</h3> <h3>Catalyst::Plugin::Email::Page</h3> <h3>Catalyst::Plugin::FillInForm</h3>
<p>A plugin based on HTML::FillInForm, which describes itself as a module to automatically insert data from a previous HTML form into the HTML input, textarea, radio buttons, checkboxes, and select tags. HTML::FillInForm is a subclass of HTML::Parser and uses it to parse the HTML and insert the values into the form tags.</p> <h3>Catalyst::Plugin::Flavour</h3> <h3>Catalyst::Plugin::Geography</h3>
<p>Allows you to retrieve various kinds of geographical information. You can retrieve the country or code from the current user, from a given IP address, or from a given hostname.</p> <h3>Catalyst::Plugin::Geography::Implementation</h3> <h3>Catalyst::Plugin::HashedCookies</h3> <h3>Catalyst::Plugin::HTML::Scrubber</h3> <h3>Catalyst::Plugin::I18N</h3>
<p>An internationalization plugin for Catalyst. Supports &quot;mo&quot;/&quot;po&quot; files and Maketext classes under your application's I18N namespace.</p> <h3>Catalyst::Plugin::JSONRPC</h3> <h3>Catalyst::Plugin::Message</h3> <h3>Catalyst::Plugin::MobileAgent</h3> <h3>Catalyst::Plugin::Observe</h3>
<p>Provides the ability to register AOP-like callbacks to specific Engine events. Subclasses Class::Publisher.</p> <h3>Catalyst::Plugin::OrderedParams</h3>
<p>Adjusts the way that parameters operate, causing them to appear in the same order they were submitted by the browser. This can be useful for creating things such as email forms.</p> <h3>Catalyst::Plugin::PageCache</h3>
<p>Helps improve the performance of slow or frequently accessed pages by caching the entire output of your page. Subsequent requests to the page will receive the page very quickly from cache.</p> <h3>Catalyst::Plugin::Params::Nested</h3> <h3>Catalyst::Plugin::Params::Nested::Expander</h3> <h3>Catalyst::Plugin::Pluggable</h3>
<p>A plugin for pluggable Catalyst applications.</p> <h3>Catalyst::Plugin::Prototype</h3>
<p>A plugin for the Prototype JavaScript library. This plugin allows you to easily implement AJAX functionality without actually knowing Javascript.</p> <h3>Catalyst::Plugin::Redirect</h3>
<p>Allows for easy redirecting with the Catalyst app.</p> <h3>Catalyst::Plugin::RequestToken</h3> <h3>Catalyst::Plugin::RequireSSL</h3>
<p>Use this if you would like to force visitors to access certain pages using only SSL mode. An attempt to access the page in non-SSL mode will receive a redirect into SSL mode. Useful for login pages, shopping carts, user registration forms, and other sensitive data.</p> <h3>Catalyst::Plugin::Scheduler</h3> <h3>Catalyst::Plugin::Session</h3>
<p>The Catalyst::Plugin::Session series of modules provide an easy way to include session handling in an application. You can choose from several different backend storage methods and combine that with your choice of client-side storage methods.</p> <h3>Catalyst::Plugin::Session::PerUser</h3> <h3>Catalyst::Plugin::Session::State</h3> <h3>Catalyst::Plugin::Session::State::Cookie</h3> <h3>Catalyst::Plugin::Session::State::URI</h3> <h3>Catalyst::Plugin::Session::Store</h3> <h3>Catalyst::Plugin::Session::Store::CDBI</h3> <h3>Catalyst::Plugin::Session::Store::DBI</h3> <h3>Catalyst::Plugin::Session::Store::DBIC</h3> <h3>Catalyst::Plugin::Session::Store::Dummy</h3> <h3>Catalyst::Plugin::Session::Store::FastMmap</h3> <h3>Catalyst::Plugin::Session::Store::File</h3> <h3>Catalyst::Plugin::Session::Store::Memcached</h3> <h3>Catalyst::Plugin::Session::Test::Store</h3> <h3>Catalyst::Plugin::Singleton</h3> <h3>Catalyst::Plugin::Snippets</h3> <h3>Catalyst::Plugin::SRU</h3>
<p>Allows your controller class to dispatch SRU actions (&quot;explain&quot;, &quot;scan&quot;, and &quot;searchRetrieve&quot;) from its own class.</p> <h3>Catalyst::Plugin::StackTrace</h3> <h3>Catalyst::Plugin::Static</h3>
<p>Catalyst::Plugin::Static is a plugin to serve static files from &quot;$c-&gt;config(root =&gt; 'foo')&quot;. Intended chiefly for development purposes.</p> <h3>Catalyst::Plugin::Static::Simple</h3>
<p>Serves static files in your application without requiring a single line of code.</p> <h3>Catalyst::Plugin::SubRequest</h3>
<p>A plugin to allow subrequests to actions to be made within Catalyst. Nice for portal software and such.</p> <h3>Catalyst::Plugin::SuperForm</h3>
<p>An interface to the HTML::SuperForm module, enabling easy HTML form creation.</p> <h3>Catalyst::Plugin::Unicode::Encoding</h3>
<p>Provides a Unicode-aware Catalyst. On request, it decodes all params from UTF-8 octets into a sequence of logical characters. On response, it encodes the body into UTF-8 octets.</p> <h3>Catalyst::Plugin::Unicode</h3>
<p>Disrecommended plugin which tries to autodetect the uft8ness of the output and do the correct thing. This may work in some cases, but if it helps, you've already painted yourself into a corner - try to avoid!</p> <h3>Catalyst::Plugin::Upload::Basename</h3> <h3>Catalyst::Plugin::Upload::MD5</h3>
<p>Computes the MD5 message digest of uploaded files.</p> <h3>Catalyst::Plugin::Upload::MIME</h3> <h3>Catalyst::Plugin::UploadProgress</h3> <h3>Catalyst::Plugin::XMLRPC</h3>
<p>Allows your Controller class to dispatch XMLRPC methods from its own class.</p> <h2>CONTROLLERS</h2> <h3>Catalyst::Controller::HTML::FormFu</h3>
<p>Catalyst integration for HTML::FormFu.</p> <h2>MODELS</h2> <h3>Catalyst::Model::CDBI</h3>
<p>The Class::DBI (CDBI) model class. It is built on top of Class::DBI::Loader, which automates the definition of Class::DBI sub-classes by scanning the underlying table schemas, setting up columns and primary keys.</p> <h3>Catalyst::Model::CDBI::Plain</h3>
<p>A neutral interface to the Class::DBI module which does not attempt to automate table setup. It allows the user to manually set up Class::DBI classes, either by doing so within the Catalyst model classes themselves, or by inheriting from existing Class::DBI classes.</p> <h3>Catalyst::Model::DBIC::Schema</h3>
<p>A DBIx::Class model class that can use either an explicit DBIx::Class::Schema or one automatically loaded from your database via DBIx::Class::Schema::Loader.</p> <h3>Catalyst::Model::EVDB</h3> <h3>Catalyst::Model::File</h3> <h3>Catalyst::Model::Gedcom</h3> <h3>Catalyst::Model::LDAP</h3> <h3>Catalyst::Model::NetBlogger</h3> <h3>Catalyst::Model::Plucene</h3>
<p>A model class for the Plucene search engine.</p> <h3>Catalyst::Model::Proxy</h3> <h3>Catalyst::Model::SVN</h3> <h3>Catalyst::Model::Xapian</h3>
<p>A model class for the Xapian search engine.</p> <h2>VIEWS</h2> <h3>Catalyst::View::Atom::XML</h3> <h3>Catalyst::View::Chart::Strip</h3> <h3>Catalyst::View::CSS::Squish</h3> <h3>Catalyst::View::Embperl</h3> <h3>Catalyst::View::GD::Barcode</h3> <h3>Catalyst::View::GraphViz</h3> <h3>Catalyst::View::HTML::Template</h3>
<p>A view component for rendering pages with HTML::Template.</p> <h3>Catalyst::View::Jemplate</h3> <h3>Catalyst::View::JSON</h3> <h3>Catalyst::View::Mason</h3>
<p>A view component for rendering pages with HTML::Mason.</p> <h3>Catalyst::View::MicroMason</h3> <h3>Catalyst::View::PHP</h3> <h3>Catalyst::View::PSP</h3>
<p>A view component for rendering pages using PSP, a Perl extension implementing a JSP-like templating system. See Text::PSP.</p> <h3>Catalyst::View::Petal</h3>
<p>A view component for rendering pages using Petal, the Perl Template Attribute Language, an XML-based templating system. See Petal.</p> <h3>Catalyst::View::TT</h3>
<p>A view component for rendering pages with Template Toolkit. See Template::Manual.</p> <h3>Catalyst::View::XSLT</h3> <h3>Catalyst::View::vCard</h3> <h2>Actions</h2> <h3>Catalyst::Action::RenderView</h3>
<p>Creates a sane, standard end method for your application.</p> <h2>OBSOLETE MODULES</h2> <h3>Catalyst::Controller::BindLex</h3>
<p>Lets you mark lexical variables with a &quot;Stashed&quot; attribute, automatically passing them to the stash. Discouraged by the author.</p> <h3>Catalyst::Model::DBIC</h3>
<p>Replaced by Catalyst::Model::DBIC::Schema.</p> <h3>Catalyst::Plugin::Authentication::Basic::Remote</h3>
<p>Replaced by Catalyst::Plugin::Authentication::Credential::HTTP.</p> <h3>Catalyst::Plugin::Authentication::CDBI</h3>
<p>Replaced by Catalyst::Plugin::Authentication::Store::DBIC.</p> <h3>Catalyst::Plugin::Authentication::CDBI::Basic</h3>
<p>Replaced by Catalyst::Plugin::Authentication::Credential::HTTP.</p> <h3>Catalyst::Plugin::Authentication::LDAP</h3>
<p>Replaced by Catalyst::Plugin::Authentication::Store::LDAP.</p> <h3>Catalyst::Plugin::Authentication::Simple</h3>
<p>Replaced by Catalyst::Plugin::Authentication.</p> <h3>Catalyst::Plugin::Authorization::CDBI::GroupToken</h3> <h3>Catalyst::Plugin::CDBI::Transaction</h3> <h3>Catalyst::Plugin::Config::*</h3>
<p>The Catalyst::Plugin::Config::JSON and Catalyst::Plugin::Config::YAML modules have been replaced by their corresponding Catalyst::Plugin::ConfigLoader modules.</p> <h3>Catalyst::Plugin::DefaultEnd</h3>
<p>Replaced by Catalyst::Action::RenderView</p> <h3>Catalyst::Plugin::SanitizeUrl</h3> <h3>Catalyst::Plugin::SanitizeUrl::PrepAction</h3> <h3>Catalyst::Plugin::Session::*</h3>
<p>The Catalyst::Plugin::Session::CGISession, Catalyst::Plugin::Session::FastMmap, Catalyst::Plugin::Session::Flex, and Catalyst::Plugin::Session::Manager modules have been replaced by the &lt;Catalyst::Plugin::Session&gt; framework.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
