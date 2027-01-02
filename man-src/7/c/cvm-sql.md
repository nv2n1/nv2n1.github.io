---
title: "cvm-sql(7)"
name: "cvm-sql"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cvm-sql/"
description: "cvm-sql – CVM SQL Framework"
---

<p>cvm-sql – CVM SQL Framework</p> <h2>QUERY SUBSTITUTION</h2>
<p><i>$VAR</i> and <i>${VAR}</i> are replaced with the <b>quoted</b> value of the environment variable named <i>VAR</i>. Use the second form when <i>VAR</i> contains anything other than alpha-numeric or underscore (_) characters. Do not include quotes in the query. The variables <i>account</i> and <i>domain</i> contain the account and domain names given by the CVM client. <i>$$</i> is replaced with a single dollar sign.</p> <h2>QUERY RESULTS</h2>
<p>The query must produce the following fields exactly in order. All required fields must not be null or empty.</p>
<dl> 
<dt>1.</dt> 
<dd>Password, encrypted with <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) (required)</dd> 
<dt>2.</dt> 
<dd>Actual account name (required)</dd> 
<dt>3.</dt> 
<dd>User ID (integer) (required)</dd> 
<dt>4.</dt> 
<dd>Group ID (integer) (required)</dd> 
<dt>5.</dt> 
<dd>Directory (required)</dd> 
<dt>6.</dt> 
<dd>Real name (optional)</dd> 
<dt>7.</dt> 
<dd>Login shell (optional)</dd> 
<dt>8.</dt> 
<dd>Group name (optional)</dd> 
<dt>9.</dt> 
<dd>Domain name (optional)</dd> 
<dt>10.</dt> 
<dd>System account name (optional)</dd> 
<dt>11.</dt> 
<dd>System account directory (optional)</dd> 
<dt>12.</dt> 
<dd>Mailbox path (optional)</dd>
</dl> <h2>DEFAULT QUERY</h2>
<p>SELECT password, username, userid, groupid, directory, realname, shell, groupname, domain, sys_username, sys_directory FROM accounts WHERE username=$account AND domain=$domain</p> <h2>SEE ALSO</h2>
<p>cvm-mysql(8), cvm-pgsql(8), cvm-pwfile(8), cvm-qmail(8), cvm-unix(8), cvm-vmailmgr(8), cvm-benchclient(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
