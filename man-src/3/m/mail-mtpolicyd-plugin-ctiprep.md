---
title: "Mail::MtPolicyd::Plugin::CtIpRep(3)"
name: "mail-mtpolicyd-plugin-ctiprep"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-ctiprep/"
description: "Mail::MtPolicyd::Plugin::CtIpRep – mtpolicyd plugin for the Commtouch IP reputation service (ctipd)"
---

<p>Mail::MtPolicyd::Plugin::CtIpRep – mtpolicyd plugin for the Commtouch IP reputation service (ctipd)</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin will query the Commtouch IP Reputation service (ctipd).</p>
<p>The used protocol is HTTP.</p>
<p>The services will return a status permfail or tempfail.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable the plugin.</dd> 
<dt>url (default: http://localhost:8080/ctipd/iprep)</dt> 
<dd>The URL to access the ctipd daemon.</dd> 
<dt>key (default: empty)</dt> 
<dd>If an authentication key is required by the ctipd.</dd> 
<dt>reject_message (default: 550 delivery from %IP% is rejected. Check at http://www.commtouch.com/Site/Resources/Check_IP_Reputation.asp. Reference code: %REFID%)</dt> 
<dd>This parameter could be used to specify a custom reject message if message is rejected.</dd> 
<dt>defer_message (default: 450 delivery from %IP% is deferred,repeatedly. Send again or check at http://www.commtouch.com/Site/Resources/Check_IP_Reputation.asp. Reference code: %REFID%)</dt> 
<dd>This parameter could be used to specify a custom message is a message is to be deferred.</dd> 
<dt>(uc_)permfail_mode, (uc_)tempfail_mode (default: reject, defer)</dt> 
<dd>Action to take when the service return permfail/tempfail status:</dd>
</dl> <dl> 
<dt>reject</dt> 
 
<dt>defer</dt> 
 
<dt>passive</dt> 

</dl> 
<dl> 
<dt>permfail_score, tempfail_score (default: empty)</dt> 
<dd>Apply the specified score.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
