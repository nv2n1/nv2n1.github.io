---
title: "Bundle::ApacheTest(3)"
name: "bundle-apachetest"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bundle-apachetest/"
description: "Bundle::ApacheTest – A bundle to install all Apache-Test related modules"
---

<p>Bundle::ApacheTest – A bundle to install all Apache-Test related modules</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MCPAN -e 'install Bundle::ApacheTest'</code></pre><h2>CONTENTS</h2>
<p>Crypt::SSLeay - For https support</p>
<p>Devel::CoreStack - For getting core stack info</p>
<p>Devel::Symdump - For, uh, dumping symbols</p>
<p>Digest::MD5 - Needed for Digest authentication</p>
<p>URI - There are URIs everywhere</p>
<p>Net::Cmd - For libnet</p>
<p>MIME::Base64 - Used in authentication headers</p>
<p>HTML::Tagset - Needed by HTML::Parser</p>
<p>HTML::Parser - Need by HTML::HeadParser</p>
<p>HTML::HeadParser - To get the correct $res-&gt;base</p>
<p>LWP - For libwww-perl</p>
<p>LWP::Protocol::https - LWP plug-in for the https protocol</p>
<p>IPC::Run3 - Used in Apache::TestSmoke</p> <h2>DESCRIPTION</h2>
<p>This bundle lists all the CPAN modules used by Apache-Test.</p>
