---
title: "Net::SFTP::Foreign::Compat(3)"
name: "net-sftp-foreign-compat"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign-compat/"
description: "Net::SFTP::Foreign::Compat – Adapter for Net::SFTP compatibility"
---

<p>Net::SFTP::Foreign::Compat – Adapter for Net::SFTP compatibility</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SFTP::Foreign::Compat;
    my $sftp = Net::SFTP::Foreign::Compat-&gt;new($host);
    $sftp-&gt;get("foo", "bar");
    $sftp-&gt;put("bar", "baz");
    use Net::SFTP::Foreign::Compat ':supplant';
    my $sftp = Net::SFTP-&gt;new($host);</code></pre><h2>DESCRIPTION</h2>
<p>This package is a wrapper around Net::SFTP::Foreign that provides an API (mostly) compatible with that of Net::SFTP.</p>
<p>Methods on this package are identical to those in Net::SFTP except that Net::SFTP::Foreign::Attributes::Compat objects have to be used instead of Net::SFTP::Attributes.</p>
<p>If the &quot;:supplant&quot; tag is used, this module installs also wrappers on the &quot;Net::SFTP&quot; and Net::SFTP::Attributes packages so no other parts of the program have to modified in order to move from Net::SFTP to Net::SFTP::Foreign.</p> <h3>Setting defaults</h3>
<p>The hash %Net::SFTP::Foreign::DEFAULTS can be used to set default values for Net::SFTP::Foreign methods called under the hood and otherwise not accessible through the Net::SFTP API.</p>
<p>The entries currently supported are:</p>
<dl> 
<dt>new =&gt; \@opts</dt> 
<dd>extra options passed to Net::SFTP::Foreign constructor.</dd> 
<dt>get =&gt; \@opts</dt> 
<dd>extra options passed to Net::SFTP::Foreign::get method.</dd> 
<dt>put =&gt; \@opts</dt> 
<dd>extra options passed to Net::SFTP::Foreign::put method.</dd> 
<dt>ls =&gt; \@opts</dt> 
<dd>extra options passed to Net::SFTP::Foreign::ls method.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2008, 2011 Salvador Fandiño</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
