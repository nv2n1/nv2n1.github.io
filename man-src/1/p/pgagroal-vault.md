---
title: "pgagroal-vault(1)"
name: "pgagroal-vault"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgagroal-vault/"
description: "pgagroal-vault – Simple vault that hosts an HTTP server to handle user frontend password requests"
---

<p>pgagroal-vault - Simple vault that hosts an HTTP server to handle user frontend password requests</p> <h2>SYNOPSIS</h2>
<pre><code>pgagroal-vault [ -c CONFIG_FILE ] [ -u USERS_FILE ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pgagroal-vault</b> is a basic HTTP server designed to handle special HTTP GET requests for retrieving pgagroal user passwords. When a client sends an HTTP GET request to <b>http://&lt;host_name&gt;:&lt;port&gt;/users/&lt;frontend_user&gt;</b>, the vault extracts <b>&lt;frontend_user&gt;</b> from the URL. It then connects to the pgagroal main process to fetch the current <b>&lt;frontend_password&gt;</b> corresponding to the <b>&lt;frontend_user&gt;</b>.</p>
<p>If the vault successfully fetches the <b>&lt;frontend_password&gt;</b>, it responds with an HTTP status code 200 and includes <b>&lt;frontend_password&gt;</b> in the response body. Otherwise, the server responds with an HTTP 404 error indicating that the password for the specified user could not be found.</p>
<p><b>Note:</b> For pgagroal-vault to operate correctly, the management port of the pgagroal server must be open and functional.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c<b>,</b><b></b></b><i><b>--config</b></i><b><b> CONFIG_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_vault.conf file</dd> 
<dt><b>-u<b>,</b><b></b></b><i><b>--users</b></i><b><b> USERS_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_vault_users.conf file</dd> 
<dt><b>-d<b>,</b><b> --daemon</b></b></dt> 
<dd>Run as a daemon</dd>
</dl><dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help</dd>
</dl><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal-cli(1), pgagroal-admin(1), pgagroal(1)</p>
