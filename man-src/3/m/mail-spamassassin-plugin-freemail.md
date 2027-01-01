---
title: "Mail::SpamAssassin::Plugin::FreeMail(3)"
name: "mail-spamassassin-plugin-freemail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-freemail/"
description: "FreeMail – check message headers/body for freemail-domains"
---

<p>FreeMail – check message headers/body for freemail-domains</p> <h2>SYNOPSIS</h2>
<p>If for example From-address is freemail, and Reply-To or address found in mail body is different freemail address, return success. Good sign of Nigerian scams etc. Test idea from Marc Perkel.</p><p>Also separate functions to check various portions of message for freemails.</p><h2>CONFIGURATION</h2>
<p>freemail_domains domain ...</p>

<pre>   List of domains to be used in checks.
   Regexp is not supported, but following wildcards work:
   ? for single character (does not match a dot)
   * for multiple characters (does not match a dot)
   For example:
   freemail_domains hotmail.com hotmail.co.?? yahoo.* yahoo.*.*
</pre>
<p>freemail_welcomelist email/domain ...</p>

<pre>   Previously freemail_whitelist which will work interchangeably until 4.1.
   Emails or domains listed here are ignored (pretend they aren't
   freemail). No wildcards!
</pre>
<p>freemail_import_welcomelist_auth 1/0</p>

<pre>   Entries in welcomelist_auth will also be used to welcomelist emails
   or domains from being freemail.  Default is 0.
</pre>
<p>freemail_import_def_welcomelist_auth 1/0</p>

<pre>   Entries in def_welcomelist_auth will also be used to welcomelist emails
   or domains from being freemail.  Default is 0.
</pre>
<p>header FREEMAIL_REPLYTO eval:check_freemail_replyto(['option'])</p>

<pre>   Checks/compares freemail addresses found from headers and body.
   Possible options:
   replyto      From: or body address is different than Reply-To
                (this is the default)
   reply        as above, but if no Reply-To header is found,
                compares From: and body
</pre>
<p>header FREEMAIL_FROM eval:check_freemail_from(['regex'])</p>

<pre>   Checks all possible &quot;from&quot; headers to see if sender is freemail.
   Uses SA all_from_addrs() function (includes 'Resent-From', 'From',
   'EnvelopeFrom' etc).
   Add optional regex to match the found email address(es). For example,
   to see if user ends in digit: check_freemail_from('\d@')
   If you use multiple check_freemail_from rules with regexes, remember
   that they might hit different emails from different heades. To match
   a certain header only, use check_freemail_header.
</pre>
<p>header FREEMAIL_HDRX eval:check_freemail_header('header' [, 'regex'])</p>

<pre>   Searches defined header for freemail address. Optional regex to match
   the found address (like in check_freemail_from).
</pre>
<p>header FREEMAIL_BODY eval:check_freemail_body(['regex'])</p>

<pre>   Searches body for freemail address. With optional regex to match.
</pre>
