---
title: "ad-keytab(8)"
name: "ad-keytab"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ad-keytab/"
description: "ad-keytab – Manage and display keytabs for Active Directory principals"
---

<p>ad-keytab – Manage and display keytabs for Active Directory principals</p> <h2>SYNOPSIS</h2>
<pre><code>ad-keytab create|update|delete|show keytab-id [keytab-file] [--ad_server=hostname] [--computer_rdn=dn] [--user_rdn] [--dump] [--help] [--manual] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a wrapper around msktutil and ldapsearch to simplify the creation of host and service keytabs. The script is useful for boot strapping the Kerberos credentials required to use Active Directory as a backend keytab store for wallet. The script shares the wallet configuration file.</p>
<p>Generally, two keytabs will need to be created to setup wallet. One host keytab for the wallet server host and one service keytab for wallet to use when connecting to an Active Directory Domain Controller.</p>
<p>Note, this script does not update the Wallet database which means any keytabs created by it will be invisible from wallet.</p> <h2>ACTIONS</h2>
<dl> 
<dt>create</dt> 
<dd>Add a keytab to AD and update the keytab file. Fails if the keytab already exists.</dd> 
<dt>update</dt> 
<dd>Update an existing keytab in AD and update the keytab file. Fails if the keytab does not exist.</dd> 
<dt>delete</dt> 
<dd>Delete a keytab from AD and remove it from the keytab file.</dd> 
<dt>show</dt> 
<dd>Show AD's view of the account corresponding to the keytab. This action does not use msktutil and queries AD directly using LDAP.</dd>
</dl> <h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt>keytab-id</dt> 
<dd>This is either host principal name of the form host/&lt;fqdn&gt; or a service principal name of the form service/&lt;id&gt;. Service keytab identifiers cannot be longer than 18 characters because of an Active Directory restriction.</dd> 
<dt>keytab-filename</dt> 
<dd>The name of the keytab file. Defaults to /etc/krb5.keytab.</dd> 
<dt>--conf=filename</dt> 
<dd>The configuration file to read. The script searches for a configuration file in the following order.  <pre>      * The command line switch --conf
      * The environment variable ADKEYTAB
      * The file .ad-keytab.conf
      * The file /etc/ad-keytab.conf
    </pre> </dd> 
<dt>--ad_server=hostname</dt> 
<dd>The name of the Active Directory host to connect to. It is important what the script contact only _one_ server due to the fact that propagation within an Active Directory domain can be quite slow.</dd> 
<dt>--base_dn=ou=org,dc=domain,dc=tld</dt> 
<dd>The base distinguished name holding both computer and user accounts.</dd> 
<dt>--computer_rdn=dn</dt> 
<dd>The relative distinguished name to use as the base DN for both the creation of host keytabs and searches of Active Directory. The distinguished name formed will be computer_rdn,base_dn.</dd> 
<dt>--user_rdn=dn</dt> 
<dd>The relative distinguished name to use as the base DN for LDAP searches of Active Directory for service keytabs. The distinguished name formed will be user_rdn_rdn,base_dn.</dd> 
<dt>--dump</dt> 
<dd>When displaying keytab attributes show all of the attributes.</dd> 
<dt>--help</dt> 
<dd>Displays help text.</dd> 
<dt>--manual</dt> 
<dd>Displays more complete help text.</dd> 
<dt>--debug</dt> 
<dd>Turns on debugging displays.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Set the documentation for Wallet::Config for configuration information, i.e. perldoc Wallet::Config.</p> <h2>AUTHOR</h2>
<p>Bill MacAllister &lt;whm@dropbox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2016 Dropbox, Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>SPDX-License-Identifier: MIT</p>
