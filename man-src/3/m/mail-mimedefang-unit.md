---
title: "Mail::MIMEDefang::Unit(3)"
name: "mail-mimedefang-unit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-unit/"
description: "Mail::MIMEDefang::Unit – Methods used by MIMEDefang regression tests"
---

<p>Mail::MIMEDefang::Unit – Methods used by MIMEDefang regression tests</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Unit are a set of methods that are called from MIMEDefang regression tests.</p> <h2>METHODS</h2>
<dl> 
<dt>include_mimedefang</dt> 
<dd>Method that includes <i>mimedefang.pl.in</i> code without running anything.</dd> 
<dt>smtp_mail</dt> 
<dd>Method which sends a test email and returns SMTP replies.</dd> 
<dt>get_abs_path</dt> 
<dd>Method which returns the absolute path of a file by reading $PATH.</dd>
</dl>
