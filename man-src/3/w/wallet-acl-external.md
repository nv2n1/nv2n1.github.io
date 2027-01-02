---
title: "Wallet::ACL::External(3)"
name: "wallet-acl-external"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-external/"
description: "Wallet::ACL::External – Wallet ACL verifier using an external command"
---

<p>Wallet::ACL::External – Wallet ACL verifier using an external command</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::External-&gt;new;
    my $status = $verifier-&gt;check ($principal, $acl);
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::External runs an external command to determine whether access is granted. The command configured via $EXTERNAL_COMMAND in Wallet::Config will be run. The first argument to the command will be the principal requesting access. The identifier of the ACL will be split on whitespace and passed in as the remaining arguments to this command.</p>
<p>No other arguments are passed to the command, but the command will have access to all of the remctl environment variables seen by the wallet server (such as REMOTE_USER). For a full list of environment variables, see &quot;ENVIRONMENT&quot; in <b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8).</p>
<p>The external command should exit with a non-zero status but no output to indicate a normal failure to satisfy the ACL. Any output will be treated as an error.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier. For this verifier, this just confirms that the wallet configuration sets an external command.</dd> 
<dt>check(PRINCIPAL, ACL, TYPE, NAME)</dt> 
<dd>Returns true if the external command returns success when run with that PRINCIPAL, object TYPE and NAME, and ACL. So, for example, the ACL &quot;external mdbset shell&quot; will, when triggered by a request from rra@EXAMPLE.COM for the object &quot;file password&quot;, result in the command:  <pre>    $Wallet::Config::EXTERNAL_COMMAND rra@EXAMPLE.COM file password \
        'mdbset shell'
    </pre> </dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error if <b>check()</b> returned undef.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The <b>new()</b> method may fail with one of the following exceptions:</p>
<dl> 
<dt>external ACL support not configured</dt> 
<dd>The required configuration parameters were not set. See Wallet::Config for the required configuration parameters and how to set them.</dd>
</dl>
<p>Verifying an external ACL may fail with the following errors (returned by the <b>error()</b> method):</p>
<dl> 
<dt>cannot fork: %s</dt> 
<dd>The attempt to fork in order to execute the external ACL verifier command failed, probably due to a lack of system resources.</dd> 
<dt>no principal specified</dt> 
<dd>The PRINCIPAL parameter to <b>check()</b> was undefined or the empty string.</dd>
</dl>
<p>In addition, if the external command fails and produces some output, that will be considered a failure and the first line of its output will be returned as the error message. The external command should exit with a non-zero status but no error to indicate a normal failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8), <b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
