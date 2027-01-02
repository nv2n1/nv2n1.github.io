---
title: "Wallet::Object::Duo(3)"
name: "wallet-object-duo"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-object-duo/"
description: "Wallet::Object::Duo – Duo integration object implementation for wallet"
---

<p>Wallet::Object::Duo – Duo integration object implementation for wallet</p> <h2>SYNOPSIS</h2>
<pre><code>    my @name = qw(duo host.example.com);
    my @trace = ($user, $host, time);
    my $object = Wallet::Object::Duo-&gt;create (@name, $schema, @trace);
    my $config = $object-&gt;get (@trace);
    $object-&gt;destroy (@trace);</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Object::Duo is a representation of Duo integrations the wallet. It implements the wallet object API and provides the necessary glue to create a Duo integration, return a configuration file containing the key and API information for that integration, and delete the integration from Duo when the wallet object is destroyed.</p>
<p>Usually you will want to use one of the subclasses of this module, which override the output to give you a configuration fragment suited for a specific application type. However, you can always use this module for generic integrations where you don't mind massaging the output into the configuration for the application using Duo.</p>
<p>This object can be retrieved repeatedly without changing the secret key, matching Duo's native behavior with integrations. To change the keys of the integration, delete it and recreate it.</p>
<p>To use this object, at least one configuration parameter must be set. See Wallet::Config for details on supported configuration parameters and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<p>This object mostly inherits from Wallet::Object::Base. See the documentation for that class for all generic methods. Below are only those methods that are overridden or behave specially for this implementation.</p>
<dl> 
<dt>create(TYPE, NAME, DBH, PRINCIPAL, HOSTNAME [, DATETIME, INTEGRATION_TYPE])</dt> 
<dd>This is a class method and should be called on the Wallet::Object::Duo class. It creates a new object with the given TYPE and NAME (TYPE is normally &quot;duo&quot; and must be for the rest of the wallet system to use the right class, but this module doesn't check for ease of subclassing), using DBH as the handle to the wallet metadata database. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is creating the object. If DATETIME isn't given, the current time is used. <p>When a new Duo integration object is created, a new integration will be created in the configured Duo account and the integration key will be stored in the wallet object. If the integration already exists, <b>create()</b> will fail. If an integration type isn't given, the new integration's type is controlled by the DUO_TYPE configuration variable, which defaults to &quot;unix&quot;. See Wallet::Config for more information.</p> <p>If <b>create()</b> fails, it throws an exception.</p> </dd> 
<dt>destroy(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Destroys a Duo integration object by removing it from the database and deleting the integration from Duo. If deleting the Duo integration fails, <b>destroy()</b> fails. Returns true on success and false on failure. The caller should call <b>error()</b> to get the error message after a failure. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is destroying the object. If DATETIME isn't given, the current time is used.</dd> 
<dt>get(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Retrieves the configuration information for the Duo integration and returns that information in the format expected by the configuration file for the Duo UNIX integration. Returns undef on failure. The caller should call <b>error()</b> to get the error message if <b>get()</b> returns undef. <p>The returned configuration look look like:</p>  <pre>    [duo]
    ikey = &lt;integration-key&gt;
    skey = &lt;secret-key&gt;
    host = &lt;api-hostname&gt;
    </pre> <p>The &quot;host&quot; parameter will be taken from the configuration file pointed to by the DUO_KEY_FILE configuration variable.</p> <p>PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is downloading the keytab. If DATETIME isn't given, the current time is used.</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Only one Duo account is supported for a given wallet implementation.</p> <h2>SEE ALSO</h2>
<p><b>Net::Duo</b>(3), <b>Wallet::Config</b>(3), <b>Wallet::Object::Base</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
