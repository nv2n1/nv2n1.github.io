---
title: "Mail::MtPolicyd::Plugin::SPF(3)"
name: "mail-mtpolicyd-plugin-spf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-spf/"
description: "Mail::MtPolicyd::Plugin::SPF – mtpolicyd plugin to apply SPF checks"
---

<p>Mail::MtPolicyd::Plugin::SPF – mtpolicyd plugin to apply SPF checks</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin applies Sender Policy Framework(SPF) checks.</p>
<p>Checks are implemented using the Mail::SPF perl module.</p>
<p>Actions based on the SPF result can be applied for:</p>
<dl> 
<dt>pass (pass_mode, default: passive)</dt> 
 
<dt>softfail (softfail_mode, default: passive)</dt> 
 
<dt>fail (fail_mode, default: reject)</dt> 
 
<dt>temperror (temperror_mode, default: defer)</dt> 
 
<dt>permerror (permerror_mode, default: reject)</dt> 

</dl>
<p>For status 'neutral' no action or score is applied.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable the plugin.</dd> 
<dt>(uc_)pass_mode (default: passive)</dt> 
<dd>How to behave if the SPF checks passed successfully:</dd>
</dl> <dl> 
<dt>passive</dt> 
<dd>Just apply score. Do not return an action.</dd> 
<dt>accept, dunno</dt> 
<dd>Will return an 'dunno' action.</dd>
</dl> 
<dl> 
<dt>pass_score (default: empty)</dt> 
<dd>Score to apply when the sender has been successfully checked against SPF.</dd> 
<dt>(uc_)softfail_mode (default: passive)</dt> 
<dd>How to behave if the SPF checks returned a softfail status.</dd>
</dl> <dl> 
<dt>passive</dt> 
<dd>Just apply score. Do not return an action.</dd> 
<dt>accept, dunno</dt> 
<dd>Will return an 'dunno' action.</dd> 
<dt>reject</dt> 
<dd>Return an reject action.</dd>
</dl> 
<dl> 
<dt>softfail_score (default: empty)</dt> 
<dd>Score to apply when the SPF check returns an softfail status.</dd> 
<dt>(uc_)fail_mode (default: reject)</dt> 

</dl> <dl> 
<dt>reject</dt> 
<dd>Return an reject action.</dd> 
<dt>passive</dt> 
<dd>Just apply score and do not return an action.</dd>
</dl> 
<dl> 
<dt>temperror_mode (default: defer)</dt> 
<dd>Action to apply on a temperror SPF result. <p>Possible values: passive, dunno, defer, reject</p> </dd> 
<dt>temperror_score (default: empty)</dt> 
<dd>Score to apply on a temperror SPF result. <p>By default no score is applied.</p> </dd> 
<dt>permerror_mode (default: reject)</dt> 
<dd>Action to apply on a permerror SPF result. <p>Possible values: passive, dunno, defer, reject</p> </dd> 
<dt>permerror_score (default: empty)</dt> 
<dd>Score to apply on a permerror SPF result. <p>By default no score is applied.</p> </dd> 
<dt>reject_message (default: )</dt> 
<dd>If fail_mode is set to 'reject' this message is used in the reject. <p>The following pattern will be replaced in the string:</p> </dd>
</dl> <dl> 
<dt>%LOCAL_EXPL%</dt> 
<dd>Will be replaced with a (local) explanation of the check result.</dd> 
<dt>%AUTH_EXPL%</dt> 
<dd>Will be replaced with a URL to the explanation of the result. <p>This URL could be configured with 'default_authority_explanation'.</p> </dd>
</dl> 
<dl> 
<dt>fail_score (default: empty)</dt> 
<dd>Score to apply if the sender failed the SPF checks.</dd> 
<dt>default_authority_explanation (default: See http://www.%{d}/why/id=%{S};ip=%{I};r=%{R})</dt> 
<dd>String to return as an URL pointing to an explanation of the SPF check result. <p>See Mail::SPF::Server for details.</p> </dd> 
<dt>hostname (default: empty)</dt> 
<dd>An hostname to show in the default_authority_explanation as generating server.</dd> 
<dt>whitelist (default: '')</dt> 
<dd>A comma separated list of IP addresses to skip.</dd> 
<dt>check_helo (default: &quot;on&quot;)</dt> 
<dd>Set to 'off' to disable SPF check on helo.</dd> 
<dt>max_dns_interactive_terms (default: 10)</dt> 
<dd>Maximum number of terms using DNS lookup in a SPF record to evaluate. <p>Exceeding this limit will cause a permanent error as specified by RFC7208.</p> <p>The default of 10 is also specified in by RFC7208.</p> </dd> 
<dt>max_name_lookups_per_term (default: 10)</dt> 
<dd>Maximum number of DNS lookups per SPF term.</dd> 
<dt>max_void_dns_lookups (default: 2)</dt> 
<dd>Maximum number of void DNS lookups.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin spf&gt;
    module = &quot;SPF&quot;
    pass_mode = passive
    pass_score = -10
    fail_mode = reject
    #fail_score = 10
  &lt;/Plugin&gt;
</pre> <h2>SEE ALSO</h2>
<p>Mail::SPF, OpenSPF &quot;&quot; in www.openspf.org, RFC 7208 &lt;https://tools.ietf.org/html/rfc7208&gt;</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
