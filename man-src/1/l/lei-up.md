---
title: "lei-up(1)"
name: "lei-up"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-up/"
description: "lei-up – update a saved search"
---

<p>lei-up – update a saved search</p> <h2>SYNOPSIS</h2>
<p>lei up [OPTIONS] OUTPUT</p><p>lei up [OPTIONS] --all[=&lt;local|remote&gt;]</p><h2>DESCRIPTION</h2>
<p>Update the saved search at &quot;OUTPUT&quot; or all saved searches.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all[=&lt;local|remote&gt;]</dt> 
<dd>&quot;--all&quot; updates all saved searches (listed in <b>lei-ls-search</b>(1)). &quot;--all=local&quot; only updates local mailboxes, &quot;--all=remote&quot; only updates remote mailboxes (currently &quot;imap://&quot; and &quot;imaps://&quot;).</dd> 
<dt>--remote-fudge-time=INTERVAL</dt> 
<dd>Look for mail older than the time of the last successful query. Using a small interval will reduce bandwidth use. A larger interval reduces the likelihood of missing a result due to MTA delays or downtime. <p>The time(s) of the last successful queries are the &quot;lastresult&quot; values visible from <b>lei-edit-search</b>(1).</p> <p>Date formats understood by <b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1) may be used. e.g &quot;1.hour&quot; or &quot;3.days&quot;</p> <p>Default: 2.days</p> </dd> 
<dt>--no-external</dt> 
 
<dt>--no-local</dt> 
 
<dt>--no-remote</dt> 
<dd>These disable the use of all externals, local externals, or remote externals respectively. They are useful during temporary network or mount-point outages. <p>Unlike &quot;lei q&quot;, these switches override the original &quot;lei q --only&quot; options saved as &quot;lei.q.only&quot;.</p> <p>The combination &quot;--all=remote --no-remote&quot; is supported for offline use in case a user is updating an IMAP folder on localhost.</p> </dd> 
<dt>--exclude=LOCATION</dt> 
<dd>As with <b>lei-q</b>(1), but may also exclude externals originally specified via &quot;lei q --only&quot;.</dd> 
<dt>--lock=METHOD</dt> 
 
<dt>--alert=CMD</dt> 
 
<dt>--mua=CMD</dt> 
<dd>&quot;--lock&quot;, &quot;--alert&quot;, and &quot;--mua&quot; are all supported and documented in <b>lei-q</b>(1). <p>&quot;--mua&quot; is incompatible with &quot;--all&quot;.</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-q</b>(1), <b>lei-ls-search</b>(1), <b>lei-edit-search</b>(1), <b>lei-forget-search</b>(1)</p>
