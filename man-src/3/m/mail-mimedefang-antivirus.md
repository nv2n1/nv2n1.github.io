---
title: "Mail::MIMEDefang::Antivirus(3)"
name: "mail-mimedefang-antivirus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-antivirus/"
description: "Mail::MIMEDefang::Antivirus – Antivirus interface methods for email filters"
---

<p>Mail::MIMEDefang::Antivirus – Antivirus interface methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Antivirus are a set of methods that can be called from <i>mimedefang-filter</i> to scan with installed antivirus software the email message.</p> <h2>METHODS</h2>
<dl> 
<dt>message_contains_virus</dt> 
<dd>Method that scans a message using every installed virus scanner.</dd> 
<dt>entity_contains_virus</dt> 
<dd>Method that scans a &quot;MIME::Entity&quot; part using every installed virus scanner.</dd> 
<dt>initialize_virus_scanner_routines</dt> 
<dd>Method that sets @VirusScannerMessageRoutines and @VirusScannerEntityRoutines to arrays of virus-scanner routines to call, based on installed scanners.</dd> 
<dt>run_virus_scanner</dt> 
<dd>Method that runs a virus scanner, collecting output in $VirusScannerMessages.</dd>
</dl>
