---
title: "Socket::GetAddrInfo::Emul(3)"
name: "socket-getaddrinfo-emul"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket-getaddrinfo-emul/"
description: "\"Socket::GetAddrInfo::Emul\" – Pure Perl emulation of \"getaddrinfo\" and \"getnameinfo\" using IPv4-only legacy resolvers"
---

<p>&quot;Socket::GetAddrInfo::Emul&quot; – Pure Perl emulation of &quot;getaddrinfo&quot; and &quot;getnameinfo&quot; using IPv4-only legacy resolvers</p> <h2>DESCRIPTION</h2>
<p>&quot;Socket::GetAddrInfo&quot; attempts to provide the &quot;getaddrinfo&quot; and &quot;getnameinfo&quot; functions by some XS code that calls the real functions in <i>libc</i>. If for some reason this cannot be done; either there is no C compiler, or <i>libc</i> does not provide these functions, then they will be emulated using the legacy resolvers &quot;gethostbyname&quot;, etc... These emulations are not a complete replacement of the real functions, because they only support IPv4 (the &quot;AF_INET&quot; socket family). In this case, the following restrictions will apply.</p> <h3>getaddrinfo</h3>
<ul> <li>If the &quot;family&quot; hint is supplied, it must be &quot;AF_INET&quot;. Any other value will result in an error thrown by &quot;croak&quot;.</li> <li>The only supported &quot;flags&quot; hint values are &quot;AI_PASSIVE&quot;, &quot;AI_CANONNAME&quot;, &quot;AI_NUMERICSERV&quot; and &quot;AI_NUMERICHOST&quot;. <p>The flags &quot;AI_V4MAPPED&quot; and &quot;AI_ALL&quot; are recognised but ignored, as they do not apply to &quot;AF_INET&quot; lookups. Since this function only returns &quot;AF_INET&quot; addresses, it does not need to probe the system for configured addresses in other families, so the &quot;AI_ADDRCONFIG&quot; flag is also ignored.</p> <p>Note that &quot;AI_NUMERICSERV&quot; is an extension not defined by RFC 2553, but is provided by most OSes. It is possible (though unlikely) that even the native XS implementation does not recognise this constant.</p> </li>
</ul> <h3>getnameinfo</h3>
<ul> <li>If the sockaddr family of $addr is anything other than &quot;AF_INET&quot;, an error will be thrown with &quot;croak&quot;.</li> <li>The only supported $flags values are &quot;NI_NUMERICHOST&quot;, &quot;NI_NUMERICSERV&quot;, &quot;NI_NOFQDN&quot;, &quot;NI_NAMEREQD&quot; and &quot;NI_DGRAM&quot;.</li>
</ul> <h2>IDN SUPPORT</h2>
<p>This pure-perl emulation provides the IDN constants such as &quot;AI_IDN&quot; and &quot;NI_IDN&quot;, but the &quot;getaddrinfo&quot; and &quot;getnameinfo&quot; functions will croak if passed these flags. This should allow a program to probe for their support, and fall back to some other behaviour instead.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
