---
title: "Wallet::Admin(3)"
name: "wallet-admin"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-admin/"
description: "Wallet::Admin – Wallet system administrative interface"
---

<p>Wallet::Admin – Wallet system administrative interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wallet::Admin;
    my $admin = Wallet::Admin-&gt;new;
    unless ($admin-&gt;initialize ('user/admin@EXAMPLE.COM')) {
        die $admin-&gt;error;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Admin implements the administrative interface to the wallet server and database. It is normally instantiated and used by <b>wallet-admin</b>, a thin wrapper around this object that provides a command-line interface to its actions.</p>
<p>To use this object, several configuration variables must be set (at least the database configuration). For information on those variables and how to set them, see Wallet::Config. For more information on the normal user interface to the wallet server, see Wallet::Server.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new wallet administrative object and connects to the database. On any error, this method throws an exception.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<p>For all methods that can fail, the caller should call <b>error()</b> after a failure to get the error message.</p>
<dl> 
<dt>destroy ()</dt> 
<dd>Destroys the database, deleting all of its data and all of the tables used by the wallet server. Returns true on success and false on failure.</dd> 
<dt>error ()</dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method.</dd> 
<dt>initialize(PRINCIPAL)</dt> 
<dd>Initializes the database as configured in Wallet::Config and loads the wallet database schema. Then, creates an ACL with the name ADMIN and adds an ACL entry of scheme &quot;krb5&quot; and instance PRINCIPAL to that ACL. This bootstraps the authorization system and lets that Kerberos identity make further changes to the ADMIN ACL and the rest of the wallet database. Returns true on success and false on failure. <p><b>initialize()</b> uses &quot;localhost&quot; as the hostname and PRINCIPAL as the user when logging the history of the ADMIN ACL creation and for any subsequent actions on the object it returns.</p> </dd> 
<dt>register_object (TYPE, CLASS)</dt> 
<dd>Register in the database a mapping from the object type TYPE to the class CLASS. Returns true on success and false on failure (including when the verifier is already registered).</dd> 
<dt>register_verifier (SCHEME, CLASS)</dt> 
<dd>Register in the database a mapping from the ACL scheme SCHEME to the class CLASS. Returns true on success and false on failure (including when the verifier is already registered).</dd> 
<dt>reinitialize (PRINCIPAL)</dt> 
<dd>Performs the same actions as <b>initialize()</b>, but first drops any existing wallet database tables from the database, allowing this function to be called on a prior wallet database. All data stored in the database will be deleted and a fresh set of wallet database tables will be created. This method is equivalent to calling <b>destroy()</b> followed by <b>initialize()</b>. Returns true on success and false on failure.</dd> 
<dt>upgrade ()</dt> 
<dd>Upgrades the database to the latest schema version, preserving data as much as possible. Returns true on success and false on failure.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wallet-admin</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
