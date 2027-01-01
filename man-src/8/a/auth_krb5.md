---
title: "auth_krb5(8)"
name: "auth_krb5"
section: "8"
letter: "a"
url: "/docs/linux/man/8-auth_krb5/"
description: "auth_krb5 – nnrpd Kerberos v5 authenticator"
---

<p>auth_krb5 – nnrpd Kerberos v5 authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>auth_krb5 [-i instance]</code></pre><h2>DESCRIPTION</h2>
<p>This program does authentication for <b>nnrpd</b> against a Kerberos v5 KDC. This is NOT real Kerberos authentication using service tickets; instead, a username and password is used to attempt to obtain a Kerberos v5 TGT to confirm that they are valid. As such, this authenticator assumes that <b>nnrpd</b> has been given the user's username and password, and therefore is not as secure as real Kerberos authentication. It generally should only be used with NNTP over TLS to protect the password from sniffing.</p>
<p>Normally, you do not want to use this authenticator. Instead, use <b>ckpasswd</b> with PAM support and configure the <b>nnrpd</b> PAM stack to use a Kerberos PAM module. A full Kerberos PAM module is more sophisticated about how it validates passwords and has a much broader array of options than this authenticator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>instance</i></dt> 
<dd>If this option is given, <i>instance</i> will be used as the instance of the principal received from <b>nnrpd</b> and authentication will be done against that principal instead of the base principal. In other words, a principal like &quot;user&quot;, when passed to <b>auth_krb5</b> invoked with &quot;-i nntp&quot;, will be transformed into &quot;user/nntp&quot; before attempting Kerberos authentication. <p>Since giving one's password to <b>nnrpd</b> is not as secure as normal Kerberos authentication, this option supports a configuration where all users are given a separate instance just for news authentication with its own password, so their regular account password isn't exposed via NNTP.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) fragment tells nnrpd to authenticate users by attempting to obtain Kerberos v5 TGTs for them, appending an instance of &quot;nntp&quot; to usernames before doing so:</p>

<pre>    auth kerberos {
        auth: &quot;auth_krb5 -i nntp&quot;
    }
    access kerberos {
        users: &quot;*/nntp&quot;
        newsgroups: example.*
    }
</pre>
<p>Access is granted to the example.* groups for all users who successfully authenticate.</p> <h2>BUGS</h2>
<p>Currently, any username containing realm information (containing &quot;@&quot;) is rejected. This is to prevent someone from passing in a username corresponding to a principal in another realm that they have access to and gaining access to the news server via it. However, this is also something that people may wish to do under some circumstances, so there should be a better way of handling it (such as, perhaps, a list of acceptable realms or a <b>-r</b> flag specifying the realm in which to attempt authentication).</p>
<p>It's not clear the right thing to do when the username passed in contains a &quot;/&quot; and <b>-i</b> was also given. Right now, <b>auth_krb5</b> will create a malformed Kerberos principal with multiple instances and attempt to authenticate against it, which will fail but perhaps not with the best error message.</p> <h2>HISTORY</h2>
<p>Originally written by Christopher P. Lindsey. This documentation was written by Russ Allbery &lt;eagle@eyrie.org&gt; based on Christopher's original <i>README</i> file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ckpasswd/">ckpasswd</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
