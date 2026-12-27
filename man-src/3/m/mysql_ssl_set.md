---
title: "mysql_ssl_set(3)"
name: "mysql_ssl_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_ssl_set/"
description: "mysql_ssl_set – Used for establishing a secure TLS connection."
---

<h3>Name</h3>
<p>mysql_ssl_set - Sets TLS/SSL options</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_ssl_set(MYSQL *mysql,
                      const char *key,
                      const char *cert,
                      const char *ca,
                      const char *capath,
                      const char *cipher)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Used for establishing a secure TLS connection. It must be called before attempting to use <b>mysql_real_connect(3)</b>. TLS support must be enabled in the client library in order for the function to have any effect.</p>
<p>NULL can be used for an unused parameter. Always returns zero.</p>
<p>To enable TLS without specifying certificates, set all values to NULL:</p>
<dl> 
 
<dd> <pre>mysql_ssl_set(mysql, NULL, NULL, NULL, NULL, NULL)
    </pre> </dd>
</dl>
<p>This is the same as mysql_optionsv(mysql, MYSQL_OPT_SSL_ENFORCE, &amp;yes).</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>key - path to the key file.</dd> 
<dt>•</dt> 
<dd>cert - path to the certificate file.</dd> 
<dt>•</dt> 
<dd>ca - path to the certificate authority file.</dd> 
<dt>•</dt> 
<dd>capath - path to the directory containing the trusted TLS CA certificates in PEM format.</dd> 
<dt>•</dt> 
<dd>cipher list of permitted (SSLv3, TLSv1.0 or TLSv1.2) cipher suites to use for TLS encryption.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b> will return an error if attempting to connect and TLS is incorrectly set up.</dd> 
<dt>•</dt> 
<dd>Even if Connector/C supports TLSv1.3 protocol, it is not possible yet to specify TLSv1.3 cipher suites via cipher parameter.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_ssl_cipher(3)</b></dd>
</dl>
