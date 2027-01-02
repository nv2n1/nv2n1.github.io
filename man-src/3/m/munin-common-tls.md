---
title: "Munin::Common::TLS(3)"
name: "munin-common-tls"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-tls/"
description: "Munin::Node::TLS – Abstract base class implementing the STARTTLS protocol"
---

<p>Munin::Node::TLS – Abstract base class implementing the STARTTLS protocol</p> <h2>SYNOPSIS</h2>
<p>Should not be called directly. See synopsis for Munin::Common::TLSServer and Munin::Common::TLSClient.</p><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> my $tls = Munin::Common::TLSFoo-&gt;new({ # Substitute Foo with Client or Server
     # Mandatory attributes:  
     logger      =&gt; \&amp;a_logger_func,
     read_fd     =&gt; fileno($socket),
     read_func   =&gt; \&amp;a_socket_read_func,
     write_fd    =&gt; fileno($socket),
     write_func  =&gt; \&amp;a_socket_read_func,
     # Optional attributes                          DEFAULTS
     DEBUG              =&gt; 0,                       # 0
     tls_ca_cert        =&gt; &quot;path/to/ca/cert.pem&quot;,   # ''
     tls_cert           =&gt; &quot;path/to/cert.pem&quot;,      # ''
     tls_paranoia       =&gt; 1,                       # 0
     tls_priv           =&gt; &quot;path/to/priv_key.pem&quot;,  # ''
     tls_vdepth         =&gt; 5,                       # 0
     tls_verify         =&gt; 1,                       # 0
 });
    </pre> <p>Constructor. Should not be called directly. This documents the attributes that are in common for Munin::Common::TLSServer and Munin::Common::TLSClient.</p> </dd> 
<dt><b>read</b></dt> 
<dd> <pre> my $msg = $tls-&gt;read();
    </pre> <p>Encrypted read.</p> </dd> 
<dt><b>write</b></dt> 
<dd> <pre> $tls-&gt;write($msg);
    </pre> <p>Encrypted write.</p> </dd> 
<dt><b>session_started</b></dt> 
<dd> <pre> my $bool = $tls-&gt;session_started();
    </pre> <p>Returns true if the TLS object is ready to read/write encrypted data.</p> </dd>
</dl>
