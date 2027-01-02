---
title: "hypothesis-client-groups-list(1)"
name: "hypothesis-client-groups-list"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis-client-groups-list/"
description: "hypothesis-client groups list – Retrieve a list of applicable Groups, filtered by authority and target document (document_uri). Also retrieve user's private Groups"
---

<p>hypothesis-client groups list – Retrieve a list of applicable Groups, filtered by authority and target document (document_uri). Also retrieve user's private Groups</p> <h2>SYNOPSIS</h2>
<pre><code>hypothesis-client groups list [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve a list of applicable Groups, filtered by authority and target document (document_uri). Also retrieve user's private Groups</p> <h2>OPTIONS</h2>
<p><b>--authority</b> &lt;AUTHORITY&gt;</p>
<dl> 
 
<dd>Filter returned groups to this authority. For authenticated requests, the user's associated authority will supersede any provided value.</dd> 
 
<dd>Default: &quot;hypothes.is&quot;</dd> 
 
<dd>[default: hypothes.is]</dd>
</dl>
<p><b>--document-uri</b> &lt;DOCUMENT_URI&gt;</p>
<dl> 
 
<dd>Only retrieve public (i.e. non-private) groups that apply to a given document URI (i.e. the target document being annotated)</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--expand</b> &lt;EXPAND&gt;</p>
<dl> 
 
<dd>One or more relations to expand for a group resource. Possible values: organization, scopes</dd> 
 
<dd>Possible values: - organization: Expand `organization` field to `Org` - scopes: Expand `scopes` field to `Scope`</dd>
</dl>
<p><b>-o</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>json file to write filtered groups to, writes to stdout if not given</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
