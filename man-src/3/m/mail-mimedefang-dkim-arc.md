---
title: "Mail::MIMEDefang::DKIM::ARC(3)"
name: "mail-mimedefang-dkim-arc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-dkim-arc/"
description: "Mail::MIMEDefang::DKIM::ARC – ARC interface for MIMEDefang"
---

<p>Mail::MIMEDefang::DKIM::ARC – ARC interface for MIMEDefang</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::DKIM::ARC is a module with a set of ARC related methods called from <i>mimedefang-filter</i> to operate with ARC signatures.</p> <h2>METHODS</h2>
<dl> 
<dt>md_arc_sign</dt> 
<dd>Returns an hash with mail headers and the ARC signature for the message. If ARC sign fails the hash will contain an error message. The method accepts the following parameters:</dd>
</dl> <dl> 
<dt>$keyfile</dt> 
<dd>The path to the private ARC key</dd> 
<dt>$algorithm</dt> 
<dd>The algorithm to be used to sign the message, by default is 'rsa-sha256'</dd> 
<dt>$chain</dt> 
<dd>The cv= value for the Arc-Seal header. &quot;ar&quot; means to copy it from an Authentication-Results header, or use none if there isn't one.</dd> 
<dt>$domain</dt> 
<dd>The domain to be used when signing the message.</dd> 
<dt>$srvid</dt> 
<dd>The authserv-id in the Authentication-Results headers, defaults to Domain.</dd> 
<dt>$selector</dt> 
<dd>The selector to be used when signing the message, by default it's 'default'</dd> 
<dt>$headers</dt> 
<dd>The headers to sign, by default the headers are: <br/> From Sender Reply-To Subject Date <br/> Message-ID To Cc MIME-Version <br/> Content-Type Content-Transfer-Encoding Content-ID Content-Description <br/> Resent-Date Resent-From Resent-Sender Resent-To Resent-cc <br/> Resent-Message-ID <br/> In-Reply-To References <br/> List-Id List-Help List-Unsubscribe List-Subscribe <br/> List-Post List-Owner List-Archive</dd>
</dl>
