---
title: "rt-ldapimport(8)"
name: "rt-ldapimport"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-ldapimport/"
description: "rt-ldapimport – Import user attributes from an LDAP directory"
---

<p>rt-ldapimport – Import user attributes from an LDAP directory</p> <h2>SYNOPSIS</h2>
<pre><code>  rt-ldapimport [--import]</code></pre><h2>DESCRIPTION</h2>
<p>See RT::LDAPImport for configuration instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--import&quot;</dt> 
<dd>Without this flag, merely does a dry-run of the import.</dd> 
<dt>&quot;--verbose&quot;</dt> 
<dd>Log more data when importing.</dd> 
<dt>&quot;--quiet&quot;</dt> 
<dd>Only print warnings/errors in --import mode.</dd> 
<dt>&quot;--no-users&quot;</dt> 
<dd>Skip user import.</dd> 
<dt>&quot;--no-groups&quot;</dt> 
<dd>Skip group import.</dd>
</dl>
