---
title: "libsasl(5)"
name: "libsasl"
section: "5"
letter: "l"
url: "/docs/linux/man/5-libsasl/"
description: "libsasl – authentication library"
---

<p>libsasl – authentication library</p> <h2>SYNOPSIS</h2>
<pre><code>Cyrus SASL library handling communication between an application
    and the Cyrus SASL authentication framework.</code></pre><h2>Description</h2>
<p>This document describes generic configuration options for the Cyrus SASL authentication library libsasl.</p>
<p>The library handles communication between an application and the Cyrus SASL authentication framework. Both exchange information before libsasl can start offering authentication services for the application.</p>
<p>The application, among other data, sends the service_name. The service name is the services name as specified by IANA. SMTP servers, for example, send <b>smtp</b> as service_name. This information is handed over by libsasl e.g. when Kerberos or PAM authentication takes place.</p>
<p>Configuration options in general are read either from a file or passed by the application using libsasl during library initialization.</p> <h2>File-Based configuration</h2>
<p>When an application (server) starts, it initializes the libsasl library. The application passes app_name (application name) to the SASL library. Its value is used to construct the name of the application specific SASL configuration file. The Cyrus SASL sample-server, for example, sends <b>sample</b> as app_name. Using this value the SASL library will search the configuration directories for a file named <i>sample.conf</i> and read configuration options from it.</p>
<p><b>Note</b></p><p>Consult the applications manual to determine what app_name it sends to the Cyrus SASL library.</p> <h2>Application-Based Configuration</h2>
<p>Configuration options for libsasl are written down together with application specific options in the applications configuration file. The application reads them and passes them over to libsasl when it loads the library.</p>
<p><b>Note</b></p><p>An example for application-based configuration is the Cyrus IMAP server imapd. SASL configuration is written to <i>imapd.conf</i> and passed to the SASL library when the imapd server starts.</p> <h2>Configuration Syntax</h2>
<p>The general format of Cyrus SASL configuration file is as follows:</p>
<dl> 
<dt>Configuration options</dt> 
<dd>Configuration options are written each on a single physical line. Parameter and value must be separated by a colon and a single whitespace:  <pre>parameter: value</pre> </dd>
</dl>
<p><b>Important</b></p><p>There must be no trailing whitespace after the value or Cyrus SASL will fail to apply the value appropriately!</p> <dl> 
<dt>Comments, Empty lines and whitespace-only lines</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a ‘#’.</dd>
</dl> <h2>Options</h2>
<p>There are generic options and options specific to the password verification service or auxiliary property plugin chosen by the administrator. Such specific options are documented in manuals listed in <b>libsasl</b>(5).</p>
<p>The following configuration parameters are generic configuration options:</p>
<dl> 
<dt>authdaemond_path (default: <b>/dev/null</b>)</dt> 
<dd>Path to Courier MTA authdaemond's unix socket. Only applicable when pwcheck_method is set to <b>authdaemond</b>.</dd> 
<dt>auto_transition: (default: <b>no</b>)</dt> 
<dd>Automatically transition users to other mechanisms when they do a successful plaintext authentication and if an auxprop plugin is used.</dd>
</dl>
<p><b>Important</b></p><p>This option does not apply to the <b>ldapdb</b>(5) plugin. It is a read-only plugin.</p> <dl> 
<dt><b>no</b></dt> 
<dd>Do not transition users to other mechanisms.</dd> 
<dt><b>noplain</b></dt> 
<dd>Transition users to other mechanisms, but write non-plaintext secrets only.</dd> 
<dt><b>yes</b></dt> 
<dd>Transition users to other mechanisms.</dd>
</dl> <p><b>Note</b></p><p>The only mechanisms (as currently implemented) which don't use plaintext secrets are OTP and SRP.</p> <dl> 
<dt>auxprop_plugin: (default: empty)</dt> 
<dd>A whitespace-separated list of one or more auxiliary plugins used if the pwcheck_method parameter specifies <b>auxprop</b> as an option. Plugins will be queried in list order. If no plugin is specified, all available plugins will be queried.</dd>
</dl> <dl> 
<dt><b>ldapdb</b></dt> 
<dd>Specify <b>ldapdb</b> to use the Cyrus SASL <b>ldapdb</b>(5) plugin.</dd> 
<dt><b>sasldb</b></dt> 
<dd>Specify <b>sasldb</b> to use the Cyrus SASL <b>sasldb</b>(5) plugin.</dd> 
<dt><b>sql</b></dt> 
<dd>Specify <b>sql</b> to use the Cyrus SASL <b>sql</b>(5) plugin.</dd>
</dl> <dl> 
<dt>log_level: (default: <b>1</b>)</dt> 
<dd>Specifies a numeric log level. Available log levels are:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Don't log anything</dd> 
<dt><b>1</b></dt> 
<dd>Log unusual errors</dd> 
<dt><b>2</b></dt> 
<dd>Log all authentication failures</dd> 
<dt><b>3</b></dt> 
<dd>Log non-fatal warnings</dd> 
<dt><b>4</b></dt> 
<dd>More verbose than 3</dd> 
<dt><b>5</b></dt> 
<dd>More verbose than 4</dd> 
<dt><b>6</b></dt> 
<dd>Traces of internal protocols</dd> 
<dt><b>7</b></dt> 
<dd>Traces of internal protocols, including passwords</dd>
</dl> <p><b>Important</b></p><p>Cyrus SASL sends log messages to the application that runs it. The application decides if it forwards such messages to the <b>sysklogd</b>(8) service, to which facility they are sent and which priority is given to the message.</p> <dl> 
<dt>mech_list: (default: empty)</dt> 
<dd>The optional mech_list parameter specifies a whitespace-separated list of one or more mechanisms allowed for authentication.</dd> 
<dt>pwcheck_method: (default: <b>auxprop</b>)</dt> 
<dd>A whitespace-separated list of one or more mechanisms. Cyrus SASL provides the following mechanisms:</dd>
</dl> <dl> 
<dt><b>authdaemond</b></dt> 
<dd>Configures Cyrus SASL to contact the Courier MTA <b>authdaemond</b>(8) password verification service for password verification.</dd> 
<dt><b>alwaystrue</b></dt> 
<dd>Lets the pwcheck succeed always.</dd> 
<dt><b>auxprop</b></dt> 
<dd>Cyrus SASL will use its own plugin infrastructure to verify passwords. The auxprop_plugin parameter controls which plugins will be used.</dd> 
<dt><b>pwcheck</b></dt> 
<dd>Verify passwords using the Cyrus SASL <b>pwcheck</b>(8) password verification service. The pwcheck daemon is considered deprecated and should not be used anymore. Use the saslauthd password verification service instead.</dd> 
<dt><b>saslauthd</b></dt> 
<dd>Verify passwords using the Cyrus SASL <b><a href="/docs/linux/man/8-saslauthd/">saslauthd</a></b>(8) password verification service.</dd>
</dl> <dl> 
<dt>saslauthd_path: (default: empty)</dt> 
<dd>Path to <b><a href="/docs/linux/man/8-saslauthd/">saslauthd</a></b>(8) run directory (including the <i>/mux</i> named pipe)</dd>
</dl> <h2>See also</h2>
<p><b>authdaemond</b>(5), <b>ldapdb</b>(5), <b>libsasl</b>(5), <b><a href="/docs/linux/man/8-saslauthd/">saslauthd</a></b>(8), <b>saslauthd.conf</b>(5), <b>saslpasswd2</b>(5), <b>sasldblistusers2</b>(5), <b>sasldb</b>(5), <b>sql</b>(5)</p> <h2>Author</h2>
<p>This manual was written for the Debian distribution because the original program does not have a manual page. Parts of the documentation have been taken from the Cyrus SASL's <i>options.html</i>.</p>
 <pre>Patrick Ben Koetter
&lt;p@state-of-mind.de&gt;</pre>
