---
title: "Mojolicious::Guides(3)"
name: "mojolicious-guides"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides/"
description: "Mojolicious::Guides – The Mojolicious Guide to the Galaxy"
---

<p>Mojolicious::Guides – The Mojolicious Guide to the Galaxy</p> <h2>DON'T PANIC!</h2>
<p>The Mojolicious &lt;https://mojolicious.org&gt; documentation is structured into three parts. The &quot;TUTORIAL&quot; everyone starts with, the &quot;GUIDES&quot; that explain all major features in detail, and the &quot;API&quot; reference listing all available classes.</p>
<p>Some parts of the documentation only use the Mojolicious::Lite micro web framework for examples, but that's merely a convenience for the reader. Almost all features are exactly the same for full Mojolicious applications.</p> <h2>BASICS</h2> <h3>Learning Perl</h3>
<p>If you are new to Perl, we recommend Learn Perl in 2 hours 30 minutes &lt;https://qntm.org/perl_en&gt; for a quick introduction, or the Modern Perl book &lt;https://pragprog.com/book/swperl/modern-perl-fourth-edition&gt;, freely available in many formats. Both are excellent introductions to the language. For more books and documentation, check out learn.perl.org &lt;https://learn.perl.org/&gt;.</p> <h3>Learning Web Technologies</h3>
<p>All web development starts with HTML, CSS and JavaScript, to learn the basics we recommend the Mozilla Developer Network &lt;https://developer.mozilla.org/en-US/docs/Web&gt;. And if you want to know more about how browsers and web servers actually communicate, there's also a very nice introduction to HTTP &lt;https://developer.mozilla.org/en-US/docs/Web/HTTP&gt;.</p> <h2>CONVENTIONS</h2> <h3>Modern Perl</h3>
<p>Mojolicious uses a modern subset of Perl exclusively, and therefore all documentation assumes that strict, warnings, utf8 and Perl 5.16 features are enabled, even if examples don't specifically mention it.</p>

<pre>  use strict;
  use warnings;
  use utf8;
  use feature ':5.16';
</pre>
<p>Some modules, like Mojo::Base and Mojolicious::Lite, will enable them for you automatically, whenever they are used.</p> <h3>Signatures</h3>
<p>On Perl 5.20+ you can also use the &quot;-signatures&quot; flag with Mojo::Base to enable support for subroutine signatures. Signatures are used in all examples for clarity, even when &quot;-signatures&quot; is omitted for brevity.</p> <h3>Variable names</h3>
<p>For brevity and clarity, example variables will reflect the type of data the API uses. For instance, $bytes or $chars to distinguish whether it is encoded bytes or decoded characters in a Perl string, $bool if the value just indicates true or false, $c to denote a Mojolicious::Controller object, or $app to denote the application object.</p>
<p>When the return value of a method is the object it was called on, this will be represented by using the same variable name in the example. This does not mean the return value needs to be assigned back to it, but indicates that further methods can be called in a chain.</p> <h2>TUTORIAL</h2>
<dl> 
<dt>Mojolicious::Guides::Tutorial</dt> 
<dd>A fast and fun way to get started developing web applications with Mojolicious. The tutorial introduces the Mojolicious::Lite micro web framework, which is only a thin wrapper around the full web framework. The simplified notation introduced in the tutorial is commonly used throughout the guides and is therefore considered a prerequisite, you should definitely take a look!</dd>
</dl> <h2>GUIDES</h2>
<dl> 
<dt>Mojolicious::Guides::Growing</dt> 
<dd>Starting a Mojolicious::Lite prototype from scratch and growing it into a well-structured Mojolicious application.</dd> 
<dt>Mojolicious::Guides::Routing</dt> 
<dd>Simple and fun introduction to the Mojolicious router.</dd> 
<dt>Mojolicious::Guides::Rendering</dt> 
<dd>Generating content with the Mojolicious renderer.</dd> 
<dt>Mojolicious::Guides::Testing</dt> 
<dd>Powerful yet elegant testing techniques and tools for Mojolicious and other web applications.</dd> 
<dt>Mojolicious::Guides::Cookbook</dt> 
<dd>Cooking with Mojolicious, recipes for every taste.</dd> 
<dt>Mojolicious::Guides::Contributing</dt> 
<dd>Become a part of the ongoing Mojolicious development.</dd> 
<dt>Mojolicious::Guides::FAQ</dt> 
<dd>Answers to the most frequently asked questions.</dd>
</dl> <h2>HIGHLIGHTS</h2>
<p>Mojolicious and Mojolicious::Lite are the sum of many parts, built on top of the Mojo web development toolkit. Small building blocks that can be used independently for all kinds of applications, these are the most prominent ones.</p>
<dl> 
<dt>Mojo::UserAgent</dt> 
<dd>Full featured non-blocking I/O HTTP and WebSocket user agent.</dd> 
<dt>Mojo::DOM</dt> 
<dd>Very fun and minimalistic HTML/XML DOM parser with CSS selector support.</dd> 
<dt>Mojo::JSON</dt> 
<dd>Minimalistic JSON implementation that just works.</dd> 
<dt>Mojo::Server::Daemon</dt> 
<dd>Full featured, highly portable non-blocking I/O HTTP and WebSocket server, with self-restart support through Mojo::Server::Morbo, perfect for development and testing.</dd> 
<dt>Mojo::Server::Prefork</dt> 
<dd>Full featured, UNIX optimized, preforking non-blocking I/O HTTP and WebSocket server with support for zero downtime software upgrades (hot deployment) through Mojo::Server::Hypnotoad.</dd> 
<dt>Mojo::Server::CGI, Mojo::Server::PSGI</dt> 
<dd>Transparent CGI and PSGI support out of the box.</dd> 
<dt>Mojo::IOLoop</dt> 
<dd>A minimalistic event loop with support for multiple reactor backends.</dd> 
<dt>Mojo::Template</dt> 
<dd>Very Perl-ish and minimalistic template system.</dd> 
<dt>Test::Mojo</dt> 
<dd>Testing toolkit for web applications.</dd> 
<dt>ojo</dt> 
<dd>Fun one-liners using everything above.</dd>
</dl> <h2>FULL-STACK</h2>
<p>These modules are not part of the Mojolicious distribution, but have been designed to be used with it and are being developed under the same umbrella.</p>
<dl> 
<dt>Mojo::Pg</dt> 
<dd>A tiny wrapper around DBD::Pg that makes PostgreSQL &lt;https://www.postgresql.org&gt; a lot of fun to use with Mojolicious. Perform queries blocking and non-blocking, use all SQL features &lt;https://www.postgresql.org/docs/current/static/sql.html&gt; PostgreSQL has to offer, generate CRUD queries from data structures, manage your database schema with migrations and build scalable real-time web applications with the publish/subscribe pattern. <p><b>Examples:</b> The minimal chat &lt;https://github.com/mojolicious/mojo-pg/tree/main/examples/chat.pl&gt; application will show you how to scale WebSockets to multiple servers, and the well-structured blog &lt;https://github.com/mojolicious/mojo-pg/tree/main/examples/blog&gt; application how to apply the MVC design pattern in practice.</p> </dd> 
<dt>Minion</dt> 
<dd>A full featured job queue for Mojolicious with support for multiple backends (such as PostgreSQL &lt;https://www.postgresql.org&gt;). Job queues allow you to process time and/or computationally intensive tasks in background processes, outside of the request/response lifecycle. Among those tasks you'll commonly find image resizing, spam filtering, HTTP downloads, building tarballs, warming caches and basically everything else you can imagine that's not super fast. <p><b>Examples:</b> The link checker &lt;https://github.com/mojolicious/minion/tree/main/examples/linkcheck&gt; will show you how to integrate background jobs into well-structured Mojolicious applications.</p> </dd>
</dl> <h2>API</h2>
<p>This is the class hierarchy of the Mojolicious distribution.</p>
<ul> <li>Mojo</li> <li>Mojo::Base</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojolicious</dd>
</dl> <ul> <li>Mojo::HelloWorld</li> <li>Mojolicious::Lite</li>
</ul> 
<ul> <li>Mojo::Cache</li> <li>Mojo::Cookie</li>
</ul> <ul> <li>Mojo::Cookie::Request</li> <li>Mojo::Cookie::Response</li>
</ul> 
<ul> <li>Mojo::DOM::CSS</li> <li>Mojo::DOM::HTML</li> <li>Mojo::Date</li> <li>Mojo::EventEmitter</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojo::Asset</dd>
</dl> <ul> <li>Mojo::Asset::File</li> <li>Mojo::Asset::Memory</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Mojo::Content</dd>
</dl> <ul> <li>Mojo::Content::MultiPart</li> <li>Mojo::Content::Single</li>
</ul> 
<ul> <li>Mojo::IOLoop</li> <li>Mojo::IOLoop::Client</li> <li>Mojo::IOLoop::Server</li> <li>Mojo::IOLoop::Stream</li> <li>Mojo::IOLoop::Subprocess</li> <li>Mojo::IOLoop::TLS</li> <li>Mojo::Log</li> <li>Mojo::Message</li>
</ul> <ul> <li>Mojo::Message::Request</li> <li>Mojo::Message::Response</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Mojo::Reactor</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Mojo::Reactor::Poll</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Mojo::Reactor::EV</dd>
</dl>  
<dl> 
<dt>•</dt> 
<dd>Mojo::Server</dd>
</dl> <ul> <li>Mojo::Server::CGI</li> <li>Mojo::Server::Daemon</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojo::Server::Prefork</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Mojo::Server::PSGI</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Mojo::Transaction</dd>
</dl> <ul> <li>Mojo::Transaction::HTTP</li> <li>Mojo::Transaction::WebSocket</li>
</ul> 
<ul> <li>Mojo::UserAgent</li> <li>Mojolicious::Plugins</li>
</ul> 
<ul> <li>Mojo::Exception</li> <li>Mojo::Headers</li> <li>Mojo::JSON::Pointer</li> <li>Mojo::Parameters</li> <li>Mojo::Path</li> <li>Mojo::Promise</li> <li>Mojo::Server::Hypnotoad</li> <li>Mojo::Server::Morbo</li> <li>Mojo::Server::Morbo::Backend</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojo::Server::Morbo::Backend::Poll</dd>
</dl> 
<ul> <li>Mojo::Template</li> <li>Mojo::URL</li> <li>Mojo::Upload</li> <li>Mojo::UserAgent::CookieJar</li> <li>Mojo::UserAgent::Proxy</li> <li>Mojo::UserAgent::Server</li> <li>Mojo::UserAgent::Transactor</li> <li>Mojolicious::Command</li>
</ul> <ul> <li>Mojolicious::Command::cgi</li> <li>Mojolicious::Command::daemon</li> <li>Mojolicious::Command::eval</li> <li>Mojolicious::Command::get</li> <li>Mojolicious::Command::prefork</li> <li>Mojolicious::Command::psgi</li> <li>Mojolicious::Command::routes</li> <li>Mojolicious::Command::version</li> <li>Mojolicious::Command::Author::cpanify</li> <li>Mojolicious::Command::Author::generate::app</li> <li>Mojolicious::Command::Author::generate::dockerfile</li> <li>Mojolicious::Command::Author::generate::lite_app</li> <li>Mojolicious::Command::Author::generate::makefile</li> <li>Mojolicious::Command::Author::generate::plugin</li> <li>Mojolicious::Command::Author::inflate</li> <li>Mojolicious::Commands</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Command::Author::generate</dd>
</dl>  
<ul> <li>Mojolicious::Controller</li> <li>Mojolicious::Plugin</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Plugin::Config</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Plugin::JSONConfig</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Plugin::NotYAMLConfig</dd>
</dl>  
<ul> <li>Mojolicious::Plugin::DefaultHelpers</li> <li>Mojolicious::Plugin::EPLRenderer</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Plugin::EPRenderer</dd>
</dl> 
<ul> <li>Mojolicious::Plugin::HeaderCondition</li> <li>Mojolicious::Plugin::Mount</li> <li>Mojolicious::Plugin::TagHelpers</li>
</ul> 
<ul> <li>Mojolicious::Renderer</li> <li>Mojolicious::Routes::Match</li> <li>Mojolicious::Routes::Pattern</li> <li>Mojolicious::Routes::Route</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojolicious::Routes</dd>
</dl> 
<ul> <li>Mojolicious::Sessions</li> <li>Mojolicious::Static</li> <li>Mojolicious::Types</li> <li>Mojolicious::Validator</li> <li>Mojolicious::Validator::Validation</li> <li>Test::Mojo</li>
</ul> 
<ul> <li>Mojo::ByteStream</li> <li>Mojo::Collection</li> <li>Mojo::DynamicMethods</li> <li>Mojo::DOM</li> <li>Mojo::File</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Mojo::Home</dd>
</dl> 
<ul> <li>Mojo::JSON</li> <li>Mojo::Loader</li> <li>Mojo::Util</li> <li>Mojo::WebSocket</li> <li>ojo</li>
</ul> <h2>MORE</h2>
<p>A lot more documentation and examples by many different authors can be found in the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
