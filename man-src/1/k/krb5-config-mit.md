---
title: "krb5-config.mit(1)"
name: "krb5-config-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-krb5-config-mit/"
description: "krb5-config – tool for linking against MIT Kerberos libraries"
---

<p>krb5-config – tool for linking against MIT Kerberos libraries</p> <h2>SYNOPSIS</h2>
<pre><code>krb5-config [--help | --all |
    --version | --vendor | --prefix |
    --exec-prefix | --defccname |
    --defktname | --defcktname |
    --cflags | --libs [libraries]]</code></pre><h2>DESCRIPTION</h2>
<p>krb5-config tells the application programmer what flags to use to compile and link programs against the installed Kerberos libraries.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-</b><b>-help</b></dt> 
<dd>prints a usage message. This is the default behavior when no options are specified.</dd> 
<dt><b>-</b><b>-all</b></dt> 
<dd>prints the version, vendor, prefix, and exec-prefix.</dd> 
<dt><b>-</b><b>-version</b></dt> 
<dd>prints the version number of the Kerberos installation.</dd> 
<dt><b>-</b><b>-vendor</b></dt> 
<dd>prints the name of the vendor of the Kerberos installation.</dd> 
<dt><b>-</b><b>-prefix</b></dt> 
<dd>prints the prefix for which the Kerberos installation was built.</dd> 
<dt><b>-</b><b>-exec-prefix</b></dt> 
<dd>prints the prefix for executables for which the Kerberos installation was built.</dd> 
<dt><b>-</b><b>-defccname</b></dt> 
<dd>prints the built-in default credentials cache location.</dd> 
<dt><b>-</b><b>-defktname</b></dt> 
<dd>prints the built-in default keytab location.</dd> 
<dt><b>-</b><b>-defcktname</b></dt> 
<dd>prints the built-in default client (initiator) keytab location.</dd> 
<dt><b>-</b><b>-cflags</b></dt> 
<dd>prints the compilation flags used to build the Kerberos installation.</dd> 
<dt><b>-</b><b>-libs</b> [<i>library</i>]</dt> 
<dd>prints the compiler options needed to link against <i>library</i>. Allowed values for <i>library</i> are: <table style="border-top-style: solid;"> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">krb5</td> <td style="border-right-style: solid;">Kerberos 5 applications (default)</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">gssapi</td> <td style="border-right-style: solid;">GSSAPI applications with Kerberos 5 bindings</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">kadm-client</td> <td style="border-right-style: solid;">Kadmin client</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">kadm-server</td> <td style="border-right-style: solid;">Kadmin server</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">kdb</td> <td style="border-right-style: solid;">Applications that access the Kerberos database</td> </tr> </table> </dd>
</dl><h2>EXAMPLES</h2>
<p>krb5-config is particularly useful for compiling against a Kerberos installation that was installed in a non-standard location. For example, a Kerberos installation that is installed in <b>/opt/krb5/</b> but uses libraries in <b>/usr/local/lib/</b> for text localization would produce the following output:</p> 
<pre>shell% krb5-config --libs krb5
-L/opt/krb5/lib -Wl,-rpath -Wl,/opt/krb5/lib -L/usr/local/lib -lkrb5 -lk5crypto -lcom_err
</pre>
<h2>SEE ALSO</h2>
<p><i>kerberos</i>, <a href="/docs/linux/man/1-cc/">cc</a>(1)</p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
