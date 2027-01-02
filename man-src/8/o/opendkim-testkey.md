---
title: "opendkim-testkey(8)"
name: "opendkim-testkey"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-testkey/"
description: "opendkim-testkey – DKIM filter installation test"
---

<p><b>opendkim-testkey</b> - DKIM filter installation test</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-testkey [-d domain] [-s selector] [-k keypath] [-v] [-x configfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-testkey</b> verifies the setup of signing and verifying (private and public) keys for use with <i>opendkim(8).</i></p>
<p>The test program will read a domain name and selector from the command line, configuration file or a key table, then query and parse the resulting DKIM key(s), reporting any errors found.</p>
<p>If a key path is also provided, the test program will read the private key named and attempt to confirm that the private key specified by <i>keypath</i> (or in the key table) and the public DKIM key retrieved match.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-d domain</i></dt> 
<dd>Names the domain in which signing is to be done. More specifically, names the domain in which the public key matching the provided private key will be found. This parameter must be provided either explicitly, or in the configuration file, or via a KeyTable (see <i>opendkim.conf(5)</i> for details).</dd> 
<dt><i>-k keypath</i></dt> 
<dd>Specifies the path to the private key file which should be used for this test. This parameter is optional</dd> 
<dt><i>-s selector</i></dt> 
<dd>Names the selector within the specified domain whose public key should be retrieved and tested, comparing it to the private key if provided. This parameter must be provided either explicitly, or in the configuration file, or via a KeyTable (see <i>opendkim.conf(5)</i> for details).</dd> 
<dt><i>-v</i></dt> 
<dd>Increases the amount of output (verbosity) of the program. May be specified multiple times for increased output.</dd> 
<dt><i>-x conffile</i></dt> 
<dd>Names a configuration file to be parsed. See the <i>opendkim.conf(5)</i> man page for details. The only values used are Domain, Selector, KeyFile, KeyTable, TrustAnchorFile and ResolverConfig. The default is <i>/etc/opendkim.conf.</i></dd>
</dl> <h2>NOTES</h2>
<p>The test program will also complain if a private key file is readable by anyone other than the user executing the program.</p> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-testkey</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007, 2008, Sendmail, Inc. and its suppliers. All rights reserved.</p>
<p>Copyright (c) 2009-2012, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
