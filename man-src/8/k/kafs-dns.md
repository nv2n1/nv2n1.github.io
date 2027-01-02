---
title: "kafs-dns(8)"
name: "kafs-dns"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kafs-dns/"
description: "kafs-dns – AFS filesystem address resolution helper"
---

<p>kafs-dns – AFS filesystem address resolution helper</p> <h2>SYNOPSIS</h2>
<pre><code>      /usr/libexec/kafs-dns\fR [OPTION]... &lt;key_serial&gt;
      /usr/libexec/kafs-dns\fR -D [OPTION]... &lt;desc&gt; &lt;calloutinfo&gt;
      /usr/libexec/kafs-dns\fR -V</code></pre><p>Where options are:</p><pre><code>      [-v] [-c &lt;conffile&gt;]* [-N &lt;restriction&gt;] [-o &lt;dumpfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program is invoked by the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) kernel upcall handling program to handle an address resolution request on behalf of the in-kernel AFS filesystem driver to find the Volume Location servers for a cell. It is capable of using static configuration, NSS and DNS SRV and AFSDB record lookups.</p>
<p>Note that this program is not meant to be called directly, though it does have a debugging mode that can be used.</p>
<p>The first form of the command, without the \fB-D\fR flag cannot be called directly as it requires an under-construction kernel key as its parameter.</p>
<p>The debugging form, in which \fB-D\fR is given, doesn't require a key, but must be given a proposed key description and a callout information string. Information about what it is doing is dumped to the output. The result blob may be binary and so is not dumped to stdout, but can be dumped to a file with &quot;-o\ &lt;dumpfile&quot;&gt;.</p> <h2>ARGUMENTS</h2>
<p>The key description, &quot;desc&quot;, should be the name of a cell prefixed by &quot;afsdb:&quot;.</p>
<p>The callout information string, &quot;calloutinfo&quot;, is a comma separated list of none or more of the following items:</p>
<dl> 
<dt>ipv4</dt> 
<dd>Get IPv4 addresses only.</dd> 
<dt>ipv6</dt> 
<dd>Get IPv6 addresses only.</dd> 
<dt>srv=&lt;ver&gt;</dt> 
<dd>Allow the extra information that can be gleaned from SRV records to be rendered as output format &quot;ver&quot;, where &quot;ver&quot; is a number.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Execute in debug mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of the output. This may be specified multiple times.</dd> 
<dt><b>-c &lt;conffile</b>&gt;</dt> 
<dd>Specify a configuration file to read instead of the system default. This may be specified multiple times and the configuration files are read and applied in order.</dd> 
<dt><b>-N &lt;restriction</b>&gt;</dt> 
<dd>Apply a restriction to the lookup performed for the listed cells (if any are). Restrictions include:</dd>
</dl> <dl> 
<dt>vl-srv</dt> 
<dd>Don't use SRV records to find Volume Location servers.</dd> 
<dt>vl-afsdb</dt> 
<dd>Don't use AFSDB records to find Volume Location servers.</dd> 
<dt>vl-all</dt> 
<dd>Don't use SRV or AFSDB records to find Volume Location servers.</dd> 
<dt>vl-host</dt> 
<dd>Don't look cell name up as hostname to find a Volume Location server.</dd> 
<dt>vl-dns</dt> 
<dd>Don't do any lookups to find Volume Location servers. Use only the static configuration.</dd>
</dl> 
<dl> 
<dt><b>-o &lt;dumpfile</b>&gt;</dt> 
<dd>Specify a file in which to dump the proposed payload with which to instantiate a resolver key.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0 - On success</dt> 
 
<dt>1 - If an error occurs during processing</dt> 
 
<dt>2 - If a command line error occurs</dt> 
 
<dt>3 - If bad configuration is detected.</dt> 

</dl> <h2>EXAMPLE</h2>
<p>The program can be called with something like:</p>

<pre>      /usr/libexec/kafs-dns -D afsdb:example.com srv=1
</pre>
<p>The program can also be invoked indirectly with something like:</p>

<pre>      keyctl request2 dns_resolver afsdb:example.com srv=1 @s
</pre>
<p>which will return the serial number of a key that can then be displayed.</p> <h2>SEE ALSO</h2>
<p><b>kafs</b> (7), <b>kafs-client.conf</b>(5), <b>keyctl</b> (1), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
