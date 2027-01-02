---
title: "wallet-admin(8)"
name: "wallet-admin"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wallet-admin/"
description: "wallet-admin – Wallet server administrative commands"
---

<p>wallet-admin – Wallet server administrative commands</p> <h2>SYNOPSIS</h2>
<pre><code>wallet-admin command [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wallet-admin</b> provides a command-line interface for performing administrative actions for the wallet system, such as setting up a new database or running reports. It is intended to be run on the wallet server as a user with access to the wallet database and configuration.</p>
<p>This program is a fairly thin wrapper around Wallet::Admin that translates command strings into method calls and returns the results.</p> <h2>OPTIONS</h2>
<p><b>wallet-admin</b> takes no traditional options.</p> <h2>COMMANDS</h2>
<dl> 
<dt>destroy</dt> 
<dd>Deletes all data in the wallet database and drops all of the wallet-created tables, restoring the database to its state prior to an &quot;initialize&quot; command. Since this command is destructive and cannot be easily recovered from, <b>wallet-admin</b> will prompt first to be sure the user intends to do this.</dd> 
<dt>initialize &lt;principal&gt;</dt> 
<dd>Given an empty database, initializes it for use with the wallet server by creating the necessary tables and initial metadata. Also creates an ACL with the name ADMIN, used for administrative privileges to the wallet system, and adds an ACL entry to it with a scheme of &quot;krb5&quot; and an instance of &lt;principal&gt;. This bootstraps the authentication system and allows that user to make further changes to the ADMIN ACL and the rest of the wallet database. &quot;initialize&quot; uses &quot;localhost&quot; as the hostname and &lt;principal&gt; as the user when logging the history of the ADMIN ACL creation and for any subsequent actions required to initialize the database. <p>Before running &quot;initialize&quot;, the wallet system has to be configured. See <b>Wallet::Config</b>(3) for more details. Depending on the database backend used, the database may also have to be created in advance.</p> </dd> 
<dt>register (object | verifier) &lt;type&gt; &lt;class&gt;</dt> 
<dd>Registers an implementation of a wallet object or ACL verifier in the wallet database. The Perl class &lt;class&gt; is registered as the implementation of an object of type &lt;type&gt; or an ACL verifier of scheme &lt;type&gt;, allowing creation of objects with that type or ACL lines with that scheme. <p>All object and ACL implementations that come with wallet are registered by default as part of database initialization, so this command is used primarily to register local implementations of additional object types or ACL schemes.</p> </dd> 
<dt>upgrade</dt> 
<dd>Upgrades the database to the latest schema version, preserving data as much as possible.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011, 2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>SPDX-License-Identifier: MIT</p> <h2>SEE ALSO</h2>
<p><b>Wallet::Admin</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>This program is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p>
