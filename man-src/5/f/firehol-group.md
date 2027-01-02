---
title: "firehol-group(5)"
name: "firehol-group"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-group/"
description: "firehol-group – group commands with common options"
---

<p>firehol-group – group commands with common options</p> <h2>SYNOPSIS</h2>
<p>group with rule-params</p><p>group end</p><h2>DESCRIPTION</h2>
<p>The group command allows you to group together multiple client and server commands.</p>
<p>Grouping commands with common options (see firehol-params(5)) allows the option values to be checked only once in the generated firewall rather than once per service, making it more efficient.</p>
<p>Nested groups may be used.</p> <h2>EXAMPLES</h2>
<p>This:</p>
<dl> 
 
<dd> <pre>interface any world
  client all accept
  server http accept
  # Provide these services to trusted hosts only
  server &quot;ssh telnet&quot; accept src &quot;192.0.2.1 192.0.2.2&quot;
    </pre> </dd>
</dl>
<p>can be replaced to produce a more efficient firewall by this:</p>
<dl> 
 
<dd> <pre>interface any world
  client all accept
  server http accept
  # Provide these services to trusted hosts only
  group with src &quot;192.0.2.1 192.0.2.2&quot;
    server telnet accept
    server ssh accept
  group end
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
