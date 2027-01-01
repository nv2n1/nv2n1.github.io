---
title: "Mail::MIMEDefang::DKIM(3)"
name: "mail-mimedefang-dkim"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-dkim/"
description: "Mail::MIMEDefang::DKIM – DKIM interface for MIMEDefang"
---

<p>Mail::MIMEDefang::DKIM – DKIM interface for MIMEDefang</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::DKIM is a module with a set of DKIM related methods called from <i>mimedefang-filter</i> to operate with DKIM.</p> <h2>METHODS</h2>
<dl> 
<dt>md_dkim_sign</dt> 
<dd>Returns a mail header and the DKIM signature for the message. The method accepts the following parameters:</dd>
</dl> <dl> 
<dt>$keyfile</dt> 
<dd>The path to the private DKIM key</dd> 
<dt>$algorithm</dt> 
<dd>The algorithm to be used to sign the message, by default is 'rsa-sha1'</dd> 
<dt>$method</dt> 
<dd>The method used to sign the message, by default is 'relaxed/simple'</dd> 
<dt>$domain</dt> 
<dd>The domain to be used when signing the message, by default it's autodetected</dd> 
<dt>$selector</dt> 
<dd>The selector to be used when signing the message, by default it's 'default'</dd> 
<dt>$headers</dt> 
<dd>The headers to sign, by default the headers are: <br/> From Sender Reply-To Subject Date <br/> Message-ID To Cc MIME-Version <br/> Content-Type Content-Transfer-Encoding Content-ID Content-Description <br/> Resent-Date Resent-From Resent-Sender Resent-To Resent-cc <br/> Resent-Message-ID <br/> In-Reply-To References <br/> List-Id List-Help List-Unsubscribe List-Subscribe <br/> List-Post List-Owner List-Archive</dd> 
<dt>$wrap</dt> 
<dd>Option to enable or disable DKIM header lines wrap (enabled by default).</dd>
</dl> 
<dl> 
<dt>md_dkim_verify</dt> 
<dd>Verifies the DKIM signature of an email, this method has no parameters. <p>The first return value can be &quot;pass&quot;, &quot;fail&quot;, &quot;invalid&quot;, &quot;temperror&quot; or &quot;none&quot;.</p> <p>In case of multiple signatures, the &quot;best&quot; result will be returned.</p> <p>Best is defined as &quot;pass&quot;, followed by &quot;fail&quot;, &quot;invalid&quot;, and &quot;none&quot;.</p> <p>The second return value is the domain that has applied the signature.</p> <p>The third return value is the size of the DKIM public key.</p> <p>The forth return value is the value of the &quot;b&quot; tag of the DKIM signature.</p> </dd>
</dl>
