---
title: "Debbugs::Libravatar(3)"
name: "debbugs-libravatar"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-libravatar/"
description: "Debbugs::Libravatar – Libravatar service handler (mod_perl)"
---

<p>Debbugs::Libravatar -- Libravatar service handler (mod_perl)</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;Location /libravatar&gt;
SetHandler perl-script
PerlResponseHandler Debbugs::Libravatar &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Debbugs::Libravatar is a libravatar service handler which will serve libravatar requests. It also contains utility routines which are used by the libravatar.cgi script for those who do not have mod_perl.</p> <h2>BUGS</h2>
<p>None known.</p>
<dl> 
<dt>retrieve_libravatar</dt> 
<dd> <pre>     $cache_location = retrieve_libravatar(location =&gt; $cache_location,
                                           email =&gt; lc($param{email}),
                                          );
    </pre> <p>Returns the cache location where a specific avatar can be loaded. If there isn't a matching avatar, or there is an error, returns undef.</p> </dd>
</dl>
