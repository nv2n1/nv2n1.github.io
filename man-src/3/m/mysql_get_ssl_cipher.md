---
title: "mysql_get_ssl_cipher(3)"
name: "mysql_get_ssl_cipher"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_ssl_cipher/"
description: "mysql_get_ssl_cipher – Returns the name of the currently used cipher suite of the secure connection, or NULL for non TLS connections."
---

<h3>Name</h3>
<p>mysql_get_ssl_cipher - returns the cipher suite in use</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char *mysql_get_ssl_cipher(MYSQL *mysql) 
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the name of the currently used cipher suite of the secure connection, or NULL for non TLS connections.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>For using mysql_get_ssl_cipher() MariaDB Connector/C must be built with TLS/SSL support, otherwise the function will return NULL.</dd> 
<dt>•</dt> 
<dd>`mysql_get_ssl_cipher()’ can be used to determine if the client server connection is secure.</dd> 
<dt>•</dt> 
<dd>Depending on the TLS library in use (OpenSSL, GnuTLS or Windows Schannel) the name of the cipher suites may differ. For example the cipher suite 0x002F (TLS_RSA_WITH_AES_128_CBC_SHA) has different names: AES128-SHA for OpenSSL and Schannel and TLS_RSA_AES_128_CBC_SHA1 for GnuTLS.</dd>
</dl> <h3>Return value</h3>
<p>Returns a zero terminated string containing the cipher suite used for a secure connection, or NULL if connection doesn’t use TLS/SSL.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_ssl_set(3)</b></dd>
</dl>
