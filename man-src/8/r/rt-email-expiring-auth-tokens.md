---
title: "rt-email-expiring-auth-tokens(8)"
name: "rt-email-expiring-auth-tokens"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-email-expiring-auth-tokens/"
description: "rt-email-expiring-auth-tokens – email users about expiring auth tokens"
---

<p>rt-email-expiring-auth-tokens – email users about expiring auth tokens</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-email-expiring-auth-tokens --expires-by '7 days' --template 'Auth tokens expiring in 7 days in HTML' [--email-to 'admin@domain.com,other@domain.com'] [--user-filter 'apiuser,otheruser']</code></pre><h2>DESCRIPTION</h2>
<p>This script is a tool to email users about their expiring auth tokens.</p>
<p>You may have some users used only for API access that do not have valid email addresses. Use the email-to and user-filter options to send emails about their expiring tokens to a valid email address.</p> <h2>OPTIONS</h2>
<dl> 
<dt>expires-by</dt> 
<dd>All auth tokens that will expire between today and this date will be included in the email. <p>Format is YYYY-MM-DD or any date format supported by Time::ParseDate.</p> </dd> 
<dt>expires-on</dt> 
<dd>All auth tokens that expire on this date will be included in the email. <p>Format is YYYY-MM-DD or any date format supported by Time::ParseDate.</p> </dd> 
<dt>template</dt> 
<dd>Specify name or id of template you want to use.</dd> 
<dt>email-to</dt> 
<dd>Send the email to these email addresses instead of the user's email address. Accepts a comma separated string of email addresses.</dd> 
<dt>user-filter</dt> 
<dd>A comma separated string of usernames for filtering the users to check for expiring auth tokens.</dd> 
<dt>print</dt> 
<dd>Print the expiring auth tokens to STDOUT; don't email them.</dd> 
<dt>help</dt> 
<dd>Print this message</dd>
</dl>
