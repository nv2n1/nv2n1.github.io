---
title: "Paranoid::Network::Socket(3)"
name: "paranoid-network-socket"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-network-socket/"
description: "Paranoid::Network::Socket – Socket wrapper for seemless IPv6 support"
---

<p>Paranoid::Network::Socket – Socket wrapper for seemless IPv6 support</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Network/Socket.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  # use Socket; # no longer needed
  use Paranoid::Network::Socket;
  use Paranoid::Network::Socket qw(:crlf);
  $ipv6_enabled = has_ipv6();</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper for <b><a href="/docs/linux/man/3-socket/">Socket</a></b>(3) and <b><a href="/docs/linux/man/3-socket6/">Socket6</a></b>(3), and is meant to be used in lieu of using those packages directly. Doing so removes any of the version dependent support issues on Perl and its bundled <b><a href="/docs/linux/man/3-socket/">Socket</a></b>(3) where IPv6 is concerned.</p>
<p>Starting in Perl 5.12 the beginnings of IPv6 support emerged in the bundled <b><a href="/docs/linux/man/3-socket/">Socket</a></b>(3) module, but full IPv6 support didn't arrive until 5.14. Prior versions of Perl required the use of the external <b><a href="/docs/linux/man/3-socket6/">Socket6</a></b>(3) module (available on CPAN).</p>
<p>With this module IPv6 support, if available, is brought in automatically at runtime, regardless of where that support is provided. It also makes a default export of <b>inet_pton</b> and <b>inet_ntop</b>, something that <b><a href="/docs/linux/man/3-socket/">Socket</a></b>(3) only does on request.</p>
<p>Finally, this module provides a <b>has_ipv6</b> function which will return whether your Perl has full IPv6 support. Full support is determined by the presence of <b>sockaddr_in6</b>.</p>
<p>All of the regular tag sets provided by either <b>Socket</b> modules are supported by this module.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    has_ipv6 @Socket::EXPORT
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults @Socket::EXPORT_OK
</pre>
<p><b>NOTE:</b> As a substitute for using Socket directly, this also passes on all the specialized targets of that module.</p> <h2>SUBROUTINES/METHODS</h2> <h3>has_ipv6</h3>
<pre>    $ipv6_enabled = has_ipv6();
</pre>
<p>Returns a boolean value denoting whether or not this module has full IPv6 support.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Socket</dd> 
<dt>o</dt> 
<dd>Socket6 (optional)</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
