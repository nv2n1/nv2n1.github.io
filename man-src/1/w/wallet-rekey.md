---
title: "wallet-rekey(1)"
name: "wallet-rekey"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wallet-rekey/"
description: "wallet-rekey – Client for rekeying a Kerberos keytab using wallet"
---

<p>wallet-rekey – Client for rekeying a Kerberos keytab using wallet</p> <h2>SYNOPSIS</h2>
<pre><code>wallet-rekey [-hv] [-c command] [-k principal]
[-p port] [-s server] [-u principal] [keytab ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wallet-rekey</b> is a specialized client for the wallet system used to rekey a Kerberos keytab by downloading new keytab objects from wallet for each principal found in the keytab. For each keytab file listed on the command line, it walks through the principals in that keytab, finds all from the local default realm, requests new wallet keytab objects for each principal (removing the realm when naming the keytab), and merges the new keys into the keytab.</p>
<p>If an error occurs, <b>wallet-rekey</b> continues to rekey all principals that it can, producing error messages for those that it cannot rekey.</p>
<p>If no keytab file name is given on the command line, <b>wallet-rekey</b> attempts to rekey <i>/etc/krb5.keytab</i>, the system default keytab file.</p>
<p>The new keys are merged into the existing keytab file, but old keys are not removed. This means that, over time, the keytab will grow and accumulate old keys, which eventually should no longer be honored. Administrators may want to run:</p>

<pre>    kadmin -q 'ktremove -k &lt;keytab&gt; &lt;principal&gt; old'
</pre>
<p>for MIT Kerberos, where &lt;keytab&gt; is the path to the keytab and &lt;principal&gt; is a principal in the keytab (repeating the command for each principal) or:</p>

<pre>    ktutil -k &lt;keytab&gt; purge
</pre>
<p>for Heimdal. The Heimdal command can be run by any user with access to the keytab, but the MIT Kerberos command unfortunately has to be run by a someone with direct <b>kadmin</b> access. This functionality will eventually be provided by <b>wallet-rekey</b> directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>The command prefix (remctl type) to use. Normally this is an internal implementation detail and the default (&quot;wallet&quot;) should be fine. It may sometimes be useful to use a different prefix for testing a different version of the wallet code on the server. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-k</b> <i>principal</i></dt> 
<dd>The service principal of the wallet server. The default is to use the &quot;host&quot; principal for the wallet server. The principal chosen must match one of the keys in the keytab used by <b>remctld</b> on the wallet server. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief summary of options and exit. All other valid options and commands are ignored.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>The port to connect to on the wallet server. The default is the default remctl port. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-s</b> <i>server</i></dt> 
<dd>The wallet server to connect to. The default may be set when compiling the wallet client. If it isn't, either <b>-s</b> must be given or the server must be set in <i>krb5.conf</i>. See CONFIGURATION below.</dd> 
<dt><b>-u</b> <i>principal</i></dt> 
<dd>Rather than using the user's existing ticket cache for authentication, authenticate as <i>principal</i> first and use those credentials for authentication to the wallet server. <b>wallet</b> will prompt for the password for <i>principal</i>. Non-password authentication methods such as PKINIT aren't supported; to use those, run <b>kinit</b> first and use an existing ticket cache.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version of the <b>wallet</b> client and exit. All other valid options and commands are ignored.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The wallet system, including <b>wallet-rekey</b>, can optionally be configured in the system <i>krb5.conf</i>. It will read the default <i>krb5.conf</i> file for the Kerberos libraries with which it was compiled. To set an option, put the option in the [appdefaults] section. <b>wallet-rekey</b> will look for options either at the top level of the [appdefaults] section or in a subsection named &quot;wallet&quot;. For example, the following fragment of a <i>krb5.conf</i> file would set the default port to 4373 and the default server to &quot;wallet.example.org&quot;.</p>

<pre>    [appdefaults]
        wallet_port = 4373
        wallet = {
            wallet_server = wallet.example.org
        }
</pre>
<p>The supported options are:</p>
<dl> 
<dt>wallet_principal</dt> 
<dd>The service principal of the wallet server. The default is to use the &quot;host&quot; principal for the wallet server. The principal chosen must match one of the keys in the keytab used by <b>remctld</b> on the wallet server. The <b>-k</b> command-line option overrides this setting.</dd> 
<dt>wallet_port</dt> 
<dd>The port to connect to on the wallet server. The default is the default remctl port. The <b>-p</b> command-line option overrides this setting.</dd> 
<dt>wallet_server</dt> 
<dd>The wallet server to connect to. The <b>-s</b> command-line option overrides this setting. The default may be set when compiling the wallet client. If it isn't, either <b>-s</b> must be given or this parameter must be present in in <i>krb5.conf</i>.</dd> 
<dt>wallet_type</dt> 
<dd>The command prefix (remctl type) to use. Normally this is an internal implementation detail and the default (&quot;wallet&quot;) should be fine. It may sometimes be useful to use a different prefix for testing a different version of the wallet code on the server. The <b>-c</b> command-line option overrides this setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b>kadmin</b>(8), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a></b>(5), <b><a href="/docs/linux/man/1-remctl/">remctl</a></b>(1), <b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8), <b>wallet</b>(1)</p>
<p>This program is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p>
<p><b>wallet-rekey</b> uses the remctl protocol. For more information about remctl, see &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
