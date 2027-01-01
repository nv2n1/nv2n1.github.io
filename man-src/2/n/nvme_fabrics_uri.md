---
title: "nvme_fabrics_uri(2)"
name: "nvme_fabrics_uri"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fabrics_uri/"
description: "struct nvme_fabrics_uri – Parsed URI structure"
---

<p>struct nvme_fabrics_uri – Parsed URI structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fabrics_uri {
char *scheme;
char *protocol;
char *userinfo;
char *host;
int port;
char **path_segments;
char *query;
char *fragment;
};</code></pre><h2>Members</h2>
<dl> 
<dt>scheme</dt> 
<dd>Scheme name (typically 'nvme')</dd> 
<dt>protocol</dt> 
<dd>Optional protocol/transport (e.g. 'tcp')</dd> 
<dt>userinfo</dt> 
<dd>Optional user information component of the URI authority</dd> 
<dt>host</dt> 
<dd>Host transport address</dd> 
<dt>port</dt> 
<dd>The port subcomponent or 0 if not specified</dd> 
<dt>path_segments</dt> 
<dd>NULL-terminated array of path segments</dd> 
<dt>query</dt> 
<dd>Optional query string component (separated by '?')</dd> 
<dt>fragment</dt> 
<dd>Optional fragment identifier component (separated by '#')</dd>
</dl>
