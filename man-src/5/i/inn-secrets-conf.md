---
title: "inn-secrets.conf(5)"
name: "inn-secrets-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-inn-secrets-conf/"
description: "inn-secrets.conf – Configuration data for InterNetNews secrets"
---

<p>inn-secrets.conf – Configuration data for InterNetNews secrets</p> <h2>DESCRIPTION</h2>
<p><i>inn-secrets.conf</i> in <i>pathetc</i> is a configuration file containing general secrets used by INN. It was added in INN 2.7.0 for the implementation of Cancel-Lock. The intent is that new secrets used by INN are added to that file, and that all secrets currently stored in several other configuration files eventually move to that file.</p>
<p>The <i>inn-secrets.conf</i> file is not required. It currently only serves the purpose of Cancel-Lock. If not present or empty, the Cancel-Lock authentication system will just be deactivated for local posts.</p>
<p>This file is intended to be fairly static. Any changes made to it will generally not affect any running programs until they restart.</p>
<p>Changes in Cancel-Lock secrets will be taken into account when new <b>nnrpd</b> processes are spawned (which happens each time a reader opens a new connection).</p>
<p>Blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines specify parameters, and are organized in groups. The general form is:</p>

<pre>    &lt;group&gt; {
        &lt;parameter&gt;: &lt;value&gt;
    }
</pre>
<p>(Any amount of whitespace can be put after the colon and is optional.) If the value contains embedded whitespace or any of the characters &quot;[]&lt;&gt;{}&quot;\:;&quot;, it must be enclosed in double quotes (&quot;&quot;). A backslash (&quot;\&quot;) can be used to escape quotes and backslashes inside double quotes. &lt;group&gt; and &lt;parameter&gt; are case-sensitive; &quot;cancels&quot; is not the same as &quot;Cancels&quot; or &quot;CANCELS&quot;. (<i>inn-secrets.conf</i> groups and parameters are generally all in lowercase.)</p>
<p>The two parameters currently defined in this file have as their value a list of strings, that is to say space-separated elements enclosed in square brackets. Examples follow in the documentation.</p> <h2>PARAMETERS</h2> <h3>Cancel-Lock secrets</h3>
<p>These secrets are used for the Cancel-Lock authentication system described in RFC 8315. This mechanism permits verifying that the withdrawal of an article is valid, that is to say the poster, posting agent, moderator, or injecting agent that processed the original article has requested to withdraw it via the use of a cancel control article or a Supersedes header field.</p>
<p>You'll need to build INN with version 3.3.0 or later of libcanlock to embed Cancel-Lock support. This library is available at &lt;https://micha.freeshell.org/libcanlock/&gt;. The &quot;configure&quot; script will automatically enable Cancel-Lock support if it finds libcanlock; you may have to specify the <b>--with-canlock</b> option to help &quot;configure&quot; find it.</p>
<p>The &quot;cancels&quot; group is defined as follows (you should naturally use other passwords than the following ones):</p>

<pre>    cancels {
        canlockadmin: [ &quot;9kc3ZtAACpNZRGtmYiPlbfkDacqNwPbcEfzFodc5X48g&quot; ]
        canlockuser:  [ &quot;TSrg41qEbp6AyZuQoIIHo6sUzFkBLOocJYN3KsUVdgft&quot; ]
    }
</pre>
<p>If one of the <i>canlockadmin</i> or <i>canlockuser</i> parameters is not an empty list, <b>nnrpd</b> will add information to every posted article that will permit other news servers to later ensure that an attempt to cancel or supersede the article is not forged, and really originates from the authenticated original sender or the administrator of the local server.</p>
<p>If your users are not individually authenticated or identifiable with a unique static IP, you must not set <i>canlockuser</i> as otherwise anyone would be able to cancel the articles of any other person with the same assigned identity. If all or only some of your users are individually authenticated or identifiable, you can set <i>canlockuser</i> and make sure to parameterize <i>addcanlockuser</i> to &quot;none&quot; in all the access groups in <i>readers.conf</i> that are shared between several different persons with the same identity.</p>
<p>More concretely, for each secret in <i>canlockadmin</i>, <b>nnrpd</b> adds two Base64-encoded hashes to a Cancel-Lock header field. These hashes are based on the secret and the Message-ID of the article. If this field already exists, it will just append the Base64-encoded hashes to its end. One hash uses the SHA-1 algorithm (for interoperability reasons as not all news software implement SHA-256), and the other hash uses the mandatory SHA-256 algorithm per RFC 8315. Besides, <b>nnrpd</b> will similarly add two Base64-encoded hashes for each secret in <i>canlockuser</i>; these hashes are based on the secret, the identity assigned in <i>readers.conf</i> to the connection or its static IP (depending on the setting of <i>addcanlockuser</i>), and the Message-ID of the article.</p>
<p>When a cancel or supersede article is posted by an authenticated user, <b>nnrpd</b> will add to a Cancel-Key header field two pre-images for each secret in <i>canlockuser</i>. (This is why it is important, if you have set <i>canlockuser</i>, to parameterize <i>addcanlockuser</i> to &quot;none&quot; in all the access groups in <i>readers.conf</i> not corresponding to individual persons.) Other news servers can then hash one of these pre-images with SHA-1 or SHA-256 algorithms (one is enough) and verify that the resulted Base64-encoded hash is the same as the one present in the Cancel-Lock header field of the original article. (Necessarily, the same authenticated user on the same local server sent the original article.) When receiving articles with a Cancel-Key header field (locally or from other peers), <b>innd</b> applies that check to verify the authenticity of the withdrawal before deciding to honour it.</p>
<p>Naturally, no pre-images for each secret in <i>canlockadmin</i> are added by <b>nnrpd</b>. As these pre-images are not based on a user name, only the news administrator can generate them (with the <b>gencancel</b> tool shipped with INN) and then inject the cancel or supersede request with for instance <b>inews</b>. The news administrator is therefore capable to send authenticated withdrawal requests for articles posted by all the users of his news server, be they authenticated or not.</p>
<p>After this (little) introduction to explain what Cancel-Lock is for, here are the two relevant parameters:</p>
<dl> 
<dt><i>canlockadmin</i></dt> 
<dd>This parameter expects a list of strings. It is unset by default (no admin hashes will be generated). <p>If this parameter is not an empty list, each provided secret will be used to generate admin hashes.</p> <p>To maximize security, secrets should have a length of at least the output size of the hash function used (32 octets for SHA-256). You can for instance generate a strong secret based on 33 random octets (so that the last character is not systematically &quot;=&quot;, as it happens when Base64-encoding 32 random octets) with:</p>  <pre>    % openssl rand -base64 33
    nfwx6FS+U/dXXXqTOTp1Z5J9glV9UpjyhUcVcsDqXSC8
    </pre> <p>and use it as follows:</p>  <pre>    canlockadmin: [ &quot;nfwx6FS+U/dXXXqTOTp1Z5J9glV9UpjyhUcVcsDqXSC8&quot; ]
    </pre> <p>The purpose of providing several secrets is when you want to rotate secrets. For instance, if your policy is to change secrets each year, you can use two secrets during a transition period:</p>  <pre>    canlockadmin: [ &quot;rH5L8geEzkNVvpAZQMJJcd4AYkpSkkx5S/4qewPDA/U=&quot;
                    &quot;nfwx6FS+U/dXXXqTOTp1Z5J9glV9UpjyhUcVcsDqXSC8&quot; ]
    </pre> <p>Withdrawals of previously posted articles will still work with the old secret (still added to the Cancel-Key header field).</p> <p>As all posted articles will have a Cancel-Lock header field with the admin secret, you should also set <i>canlockuser</i> (and individually authenticate the posters) because otherwise posters may not be able to withdraw their own articles (unless their posting agents generate Cancel-Lock header fields themselves with their own secrets).</p> </dd> 
<dt><i>canlockuser</i></dt> 
<dd>This parameter expects a list of strings. It is unset by default (no user-specific hashes will be generated). <p>The same recommendation of more than 32 random octets applies, and the secrets must not be the same as <i>canlockadmin</i>.</p> <p>If this parameter is not an empty list, each provided secret will be used to generate hashes based on the identity assigned to users by <i>readers.conf</i> or their static IP (depending on the setting of <i>addcanlockuser</i>). Beware that if your users are not individually authenticated, you must not set <i>canlockuser</i> as otherwise anyone would be able to cancel the articles of any other person with the same assigned identity. If needed, you can deactivate the generation of user-specific hashes in access groups shared between several different persons with the same identity in <i>readers.conf</i> by setting <i>addcanlockuser</i> to &quot;none&quot; in these access groups (it may for instance be the case for localhost connections, if some articles are injected with <b>inews</b> from an external source).</p> <p>When using <i>canlockuser</i>, you should also set <i>canlockadmin</i> because you may otherwise not always be able to generate the needed hash to cancel an article posted by the users of your news server (notably if you do not manage to find out the identity a user had when posting the original article).</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Documentation written by Julien Elie for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gencancel/">gencancel</a>(1), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
