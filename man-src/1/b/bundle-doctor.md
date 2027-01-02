---
title: "bundle-doctor(1)"
name: "bundle-doctor"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-doctor/"
description: "bundle-doctor – Checks the bundle for common problems"
---

<p><b>bundle-doctor</b> - Checks the bundle for common problems</p> <h2>SYNOPSIS</h2>
<pre><code>bundle doctor [diagnose] [--quiet] [--gemfile=GEMFILE] [--ssl]
bundle doctor ssl [--host=HOST] [--tls-version=TLS-VERSION] [--verify-mode=VERIFY-MODE]
bundle doctor help [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>You can diagnose common Bundler problems with this command such as checking gem environment or SSL/TLS issue.</p> <h2>SUB-COMMANDS</h2> <h3>diagnose (default command)</h3>
<p>Checks your Gemfile and gem environment for common problems. If issues are detected, Bundler prints them and exits status 1. Otherwise, Bundler prints a success message and exits status 0.</p>
<p>Examples of common problems caught include:</p>
<ul> <li>Invalid Bundler settings</li> <li>Mismatched Ruby versions</li> <li>Mismatched platforms</li> <li>Uninstalled gems</li> <li>Missing dependencies</li>
</ul>
<dl> 
 

</dl>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Only output warnings and errors.</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>The location of the Gemfile(5) which Bundler should use. This defaults to a Gemfile(5) in the current working directory. In general, Bundler will assume that the location of the Gemfile(5) is also the project's root and will try to find <b>Gemfile.lock</b> and <b>vendor/cache</b> relative to this location.</dd> 
<dt><b>--ssl</b></dt> 
<dd>Diagnose common SSL problems when connecting to https://rubygems.org.</dd>
<dd>This flag runs the <b>bundle doctor ssl</b> subcommand with default values underneath.</dd></dl> <h3>ssl</h3>
<p>If you've experienced issues related to SSL certificates and/or TLS versions while connecting to https://rubygems.org, this command can help troubleshoot common problems. The diagnostic will perform a few checks such as:</p>
<ul> <li>Verify the Ruby OpenSSL version installed on your system.</li> <li>Check the OpenSSL library version used for compilation.</li> <li>Ensure CA certificates are correctly setup on your machine.</li> <li>Open a TLS connection and verify the outcome.</li>
</ul>
<dl> 
 

</dl>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--host=HOST</b></dt> 
<dd>Perform the diagnostic on HOST. Defaults to <b>rubygems.org</b>.</dd> 
<dt><b>--tls-version=TLS-VERSION</b></dt> 
<dd>Specify the TLS version when opening the connection to HOST.</dd>
<dd>Accepted values are: <b>1.1</b> or <b>1.2</b>.</dd></dl>
<dl> 
<dt><b>--verify-mode=VERIFY-MODE</b></dt> 
<dd>Specify the TLS verify mode when opening the connection to HOST. Defaults to <b>SSL_VERIFY_PEER</b>.</dd>
<dd>Accepted values are: <b>CLIENT_ONCE</b>, <b>FAIL_IF_NO_PEER_CERT</b>, <b>NONE</b>, <b>PEER</b>.  </dd></dl>
