---
title: "Mail::MtPolicyd::Plugin::GeoIPAction(3)"
name: "mail-mtpolicyd-plugin-geoipaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-geoipaction/"
description: "Mail::MtPolicyd::Plugin::GeoIPAction – mtpolicyd plugin for checking geo information of an ip"
---

<p>Mail::MtPolicyd::Plugin::GeoIPAction – mtpolicyd plugin for checking geo information of an ip</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin will execute an action or score based on a previous lookup done with GeoIPLookup plugin.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>result_from (required)</dt> 
<dd>Take the GeoIP information from the result of this plugin. <p>The plugin in must be executed before this plugin.</p> </dd> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this plugin.</dd> 
<dt>country_codes (required)</dt> 
<dd>A comma separated list of 2 letter country codes to match.</dd> 
<dt>(uc_)mode (default: reject)</dt> 
<dd>If set to 'passive' no action will be returned.</dd> 
<dt>reject_message (default: 'delivery from %CC% (%IP%) rejected)</dt> 
<dd>Could be used to specify an custom reject message.</dd> 
<dt>score (default: empty)</dt> 
<dd>A score to apply to the message.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
