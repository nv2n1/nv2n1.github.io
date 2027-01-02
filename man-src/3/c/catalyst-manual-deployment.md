---
title: "Catalyst::Manual::Deployment(3)"
name: "catalyst-manual-deployment"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment/"
description: "Catalyst::Manual::Deployment – Deploying Catalyst"
---

<p>Catalyst::Manual::Deployment – Deploying Catalyst</p> <h2>DEPLOYMENT OPTIONS</h2>
<p>Catalyst applications are most often deployed as a FastCGI or mod_perl application (with FastCGI being the recommended option). However, as Catalyst is based on the PSGI specification, any web handler implementing that specification can be used to run Catalyst applications.</p>
<p>This documentation most thoroughly covers the normal and traditional deployment options, but will mention alternate methods of deployment, and we welcome additional documentation from people deploying Catalyst in non-standard environments.</p> <h3>Deployment in a shared hosting environment</h3>
<p>Almost all shared hosting environments involve deploying Catalyst as a FastCGI application on Apache. You will usually want to have a set of libraries specific to your application installed on your shared host.</p>
<p>Full details of deploying Catalyst in a shared hosting environment are at Catalyst::Manual::Deployment::SharedHosting.</p> <h3>FastCGI</h3>
<p>FastCGI is the most common Catalyst deployment option. It is documented generally in Catalyst::Manual::Deployment::FastCGI, and there are specific instructions for using FastCGI with common web servers below:</p>
<p><i>Apache</i></p>
<p>Catalyst::Manual::Deployment::Apache::FastCGI</p>
<p><i>nginx</i></p>
<p>Catalyst::Manual::Deployment::nginx::FastCGI</p>
<p><i>lighttpd</i></p>
<p>Catalyst::Manual::Deployment::lighttpd::FastCGI</p>
<p><i>Microsoft IIS</i></p>
<p>Catalyst::Manual::Deployment::IIS::FastCGI</p> <h3>mod_perl</h3>
<p>Traditionally a common deployment option for dedicated applications, mod_perl has some advantages and disadvantages over FastCGI. Use of mod_perl is documented in Catalyst::Manual::Deployment::Apache::mod_perl.</p> <h3>Development Server</h3>
<p>It is possible to deploy the Catalyst development server behind a reverse proxy. This may work well for small-scale applications which are in an early development phase, but which you want to be able to show to people. See Catalyst::Manual::Deployment::DevelopmentServer.</p> <h3>PSGI</h3>
<p>Catalyst can be deployed with any PSGI-compliant handler. See Catalyst::PSGI for more information; a list of possible deployment servers are shown below:</p>
<p><i>NGINX Unit</i></p>
<p>NGINX Unit &lt;https://unit.nginx.org&gt; is a lightweight, dynamically configurable web app server that supports running PSGI-capable apps.</p>
<p><i>Starman</i></p>
<p>Starman is a high-performance Perl server implementation, which is designed to be used directly (rather than behind a reverse proxy). It includes HTTP/1.1 support, chunked requests and responses, keep-alive, and pipeline requests.</p>
<p><i>Starlet</i></p>
<p>Starlet is a standalone HTTP/1.0 server with keep‐alive support which is suitable for running HTTP application servers behind a reverse proxy.</p>
<p><i>Twiggy</i></p>
<p>Twiggy is a high-performance asynchronous web server. It can be used in conjunction with Catalyst, but there are a number of caveats which mean that it is not suitable for most deployments.</p> <h3>Chef</h3>
<p>Chef &lt;https://www.chef.io/products/chef-infra/&gt; is an open-source systems integration framework built specifically for automating cloud computing deployments. A Cookbooks demonstrating how to deploy a Catalyst application using Chef is available at &lt;https://supermarket.chef.io/cookbooks/catalyst&gt; and &lt;https://github.com/melezhik/cookbooks/wiki/Catalyst-cookbook-intro&gt;.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
