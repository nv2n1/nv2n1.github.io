---
title: "Mail::SpamAssassin::Plugin::AuthRes(3)"
name: "mail-spamassassin-plugin-authres"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-authres/"
description: "Mail::SpamAssassin::Plugin::AuthRes – use Authentication-Results header fields"
---

<p>Mail::SpamAssassin::Plugin::AuthRes – use Authentication-Results header fields</p> <h2>SYNOPSIS</h2>
<h3>SpamAssassin configuration:</h3><p>loadplugin Mail::SpamAssassin::Plugin::AuthRes</p><p>authres_trusted_authserv myserv.example.com authres_networks all</p><h2>DESCRIPTION</h2>
<p>This plugin parses Authentication-Results header fields and can supply the results obtained to other plugins, so as to avoid repeating checks that have been performed already.</p> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>authres_networks internal/trusted/all (default: internal)</dt> 
<dd>Process Authenticated-Results headers set by servers from these networks (refers to SpamAssassin *_networks zones). Any header outside this is completely ignored (affects all module settings).  <pre> internal   = internal_networks
 trusted    = internal_networks + trusted_networks
 all        = all above + all external
    </pre> <p>Setting &quot;all&quot; is safe only if your MX servers filter properly all incoming A-R headers, and you use authres_trusted_authserv to match your authserv-id. This is suitable for default OpenDKIM for example. These settings might also be required if your filters do not insert A-R header to correct position above the internal Received header (some known offenders: OpenDKIM, OpenDMARC, amavisd-milter).</p> </dd> 
<dt>authres_trusted_authserv authservid1 id2 ... (default: none)</dt> 
<dd>Trusted authentication server IDs (the domain-name-like first word of Authentication-Results field, also known as &quot;authserv-id&quot;). <p>Note that if set, ALL A-R headers are ignored unless a match is found.</p> <p>Use strongly recommended, possibly along with authres_networks all.</p> </dd> 
<dt>authres_ignored_authserv authservid1 id2 ... (default: none)</dt> 
<dd>Ignored authentication server IDs (the domain-name-like first word of Authentication-Results field, also known as &quot;authserv-id&quot;). <p>Any A-R header is ignored if match is found.</p> </dd>
</dl> <h2>METADATA</h2>
<p>Parsed headers are stored in $pms-&gt;{authres_parsed}, as a hash of array of hashes where results are collected by method. For example, the header field:</p>

<pre>  Authentication-Results: server.example.com;
    spf=pass smtp.mailfrom=bounce.example.org;
    dkim=pass header.i=@example.org;
    dkim=fail header.i=@another.signing.domain.example
</pre>
<p>Produces the following structure:</p>

<pre> $pms-&gt;{authres_parsed} = {
   'dkim' =&gt; [
     {
       'properties' =&gt; {
         'header' =&gt; {
           'i' =&gt; '@example.org'
         }
       },
       'authserv' =&gt; 'server.example.com',
       'result' =&gt; 'pass',
       'version' =&gt; 1,
       'reason' =&gt; ''
     },
     {
       'properties' =&gt; {
         'header' =&gt; {
           'i' =&gt; '@another.signing.domain.example'
         }
       },
       'result' =&gt; 'fail',
       'authserv' =&gt; 'server.example.com',
       'version' =&gt; 1,
       'reason' =&gt; ''
     },
   ],
 }
</pre>
<p>Within each array, the order of results is the original, which should be most recent results first.</p>
<p>For checking result of methods, $pms-&gt;{authres_result} is available:</p>

<pre> $pms-&gt;{authres_result} = {
   'dkim' =&gt; 'pass',
   'spf' =&gt; 'fail',
 }
</pre> <h2>EVAL FUNCTIONS</h2>
<dl> 
<dt>header RULENAME eval:check_authres_result(method, result)</dt> 
<dd>Can be used to check results. <p>Reference of valid result methods and values: &quot;https://www.iana.org/assignments/email-auth/email-auth.xhtml&quot;</p> <p>Additionally the result value of 'missing' can be used to check if there is no result at all.</p>  <pre>  ifplugin Mail::SpamAssassin::Plugin::AuthRes
  ifplugin !(Mail::SpamAssassin::Plugin::SPF)
    header  SPF_PASS      eval:check_authres_result('spf', 'pass')
    header  SPF_FAIL      eval:check_authres_result('spf', 'fail')
    header  SPF_SOFTFAIL  eval:check_authres_result('spf', 'softfail')
    header  SPF_TEMPFAIL  eval:check_authres_result('spf', 'tempfail')
  endif
  ifplugin !(Mail::SpamAssassin::Plugin::DKIM)
    header  DKIM_VERIFIED  eval:check_authres_result('dkim', 'pass')
    header  DKIM_INVALID   eval:check_authres_result('dkim', 'fail')
  endif
  endif
    </pre> </dd>
</dl>
