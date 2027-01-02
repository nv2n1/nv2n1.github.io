---
title: "Wallet::Database(3)"
name: "wallet-database"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-database/"
description: "Wallet::Dabase – Wrapper module for wallet database connections"
---

<p>Wallet::Dabase – Wrapper module for wallet database connections</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wallet::Database;
    my $dbh = Wallet::Database-&gt;connect;</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Database is a thin wrapper module around DBI that takes care of building a connect string and setting database options based on wallet configuration. The only overridden method is <b>connect()</b>. All other methods should work the same as in DBI and Wallet::Database objects should be usable exactly as if they were DBI objects.</p>
<p><b>connect()</b> will obtain the database connection information from the wallet configuration; see Wallet::Config for more details. It will also automatically set the RaiseError attribute to true and the PrintError and AutoCommit attributes to false, matching the assumptions made by the wallet database code.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>connect()</b></dt> 
<dd>Opens a new database connection and returns the database object. On any failure, throws an exception. Unlike the DBI method, <b>connect()</b> takes no arguments; all database connection information is derived from the wallet configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3), <b>Wallet::Config</b>(3)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
