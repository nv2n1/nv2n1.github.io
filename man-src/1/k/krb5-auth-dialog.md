---

title: "krb5-auth-dialog(1)"
name: "krb5-auth-dialog"
section: "1"
letter: "k"
url: "/docs/linux/man/1-krb5-auth-dialog/"
description: "krb5-auth-dialog – Kerberos 5 credential checking"
---

<p>krb5-auth-dialog – Kerberos 5 credential checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>krb5-auth-dialog [--auto]</code></pre><h2>DESCRIPTION</h2>
<p>The krb5-auth-dialog application will periodically check (every 30 seconds) if the user has Kerberos credentials, and if so, if they will expire soon (in less than 30 minutes). If it determines that this is the case, krb5-auth-dialog will attempt to obtain fresh credentials, prompting the user for whatever information is necessary.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>--auto</b></dt> 
<dd>If this option is specified, rb5-auth-dialogwill start only if it finds that the user has Kerberos credentials. This may be used to ensure that only users who actually use Kerberos see the program. Note that in some settings, users may authenticate to Kerberos at a later time even if they do not have Kerberos credentials initially.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a></b>(5)</p>
 <h2>BUGS</h2>
<p>Probably, but let's hope not. If you find any, please file them in the bug database at https://gitlab.gnome.org/GNOME/krb5-auth-dialog/-/issues</p>
 <h2>AUTHORS</h2>
<p>Christopher Aillon &lt;caillon@redhat.com&gt; <br/> Jonathan Blandford &lt;jrb@redhat.com&gt; <br/> Guido Günther &lt;agx@sigxcpu.org&gt;</p>
