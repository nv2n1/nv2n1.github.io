---
title: "atUserValid(3)"
name: "atuservalid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atuservalid/"
description: "atUserValid, atScanUser, atUserName, atUserUid – user handling"
---

<p>atUserValid, atScanUser, atUserName, atUserUid – user handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
void atScanUser (char *userName; Af_user *resultUser);
char* atUserName (Af_user *user);
Uid_t atUserUid (Af_user *user);
int atUserValid (Af_user *user);</code></pre><h2>DESCRIPTION</h2>
<p><i>atScanUser</i> scans the given string <i>userName</i> and tries to derive an AtFS user identification (<i>resultUser</i>) from it. It does <i>not</i> verify the existence of a corresponding UNIX (/etc/passwd) user entry. Use atUserUid to test that. atScanUser understands the following formats:</p>
<dl> 
<dt><i>user</i></dt> 
<dd>When the string does not contain an at sign, it is considered to be a plain user name from the current host and domain.</dd> 
<dt><i>user@host</i></dt> 
<dd>In the case that the part after the at sign doe not contain a period, it is assumed to be a hostname. Domain is the current domain.</dd> 
<dt><i>user@host.domain</i></dt> 
<dd>This format can only be recognized, when the given domain is equal to the current domain, and the hostname remains as <i>rest</i> between the at sign and domain name.</dd> 
<dt><i>user@domain</i></dt> 
<dd>An user identification string with a domain name different to the local domain is treated as user@domain, although this might be wrong.</dd>
</dl>
<p><i>atUserName</i> returns a string of the form <i>user@domain</i> generated from the given <i>user</i> structure. If no domain name is given in the structure, it returns <i>user@host</i> instead. With no host and no domain name, just <i>user</i> is returned. The result string resides in static memory and will be overwritten on subsequent calls.</p>
<p><i>atUserUid</i> tries to map the given <i>user</i> structure to a UNIX user identification. It returns the uid on success, -1 otherwise.</p>
<p><i>atUserValid</i> checks the given <i>user</i> structure for plausibility. It returns FALSE on fauilure, a non null value on success.</p>
