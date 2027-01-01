---
title: "incus.list(1)"
name: "incus-list"
section: "1"
letter: "i"
url: "/docs/linux/man/1-incus-list/"
description: "incus-list – List instances"
---

<p>incus-list – List instances</p>

 <h2>SYNOPSIS</h2>
<pre><code>incus list [:] [...] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Description: <br/> List instances</p>

<p>Default column layout: ns46tS <br/> Fast column layout: nsacPt</p>

<p>A single keyword like &quot;web&quot; which will list any instance with a name starting by &quot;web&quot;. <br/> A regular expression on the instance name. (e.g. .*web.*01$). <br/> A key/value pair referring to a configuration item. For those, the <br/> namespace can be abbreviated to the smallest unambiguous identifier. <br/> A key/value pair where the key is a shorthand. Multiple values must be delimited by ','. Available shorthands: <br/> - type={instance type} <br/> - status={instance current lifecycle status} <br/> - architecture={instance architecture} <br/> - location={location name} <br/> - ipv4={ip or CIDR} <br/> - ipv6={ip or CIDR}</p>

<p>Examples: <br/> - &quot;user.blah=abc&quot; will list all instances with the &quot;blah&quot; user property set to &quot;abc&quot;. <br/> - &quot;u.blah=abc&quot; will do the same <br/> - &quot;security.privileged=true&quot; will list all privileged instances <br/> - &quot;s.privileged=true&quot; will do the same <br/> - &quot;type=container&quot; will list all container instances <br/> - &quot;type=container status=running&quot; will list all running container instances</p>

<p>A regular expression matching a configuration item or its value. (e.g. volatile.eth0.hwaddr=10:66:6a:.*).</p>

<p>When multiple filters are passed, they are added one on top of the other, <br/> selecting instances which satisfy them all.</p>

<p>== Columns == <br/> The -c option takes a comma separated list of arguments that control <br/> which instance attributes to output when displaying in table or csv <br/> format.</p>

<p>Column arguments are either pre-defined shorthand chars (see below), <br/> or (extended) config keys.</p>

<p>Commas between consecutive shorthand chars are optional.</p>

<p>Pre-defined column shorthand chars: <br/> 4 - IPv4 address <br/> 6 - IPv6 address <br/> a - Architecture <br/> b - Storage pool <br/> c - Creation date <br/> d - Description <br/> D - disk usage <br/> e - Project name <br/> l - Last used date <br/> m - Memory usage <br/> M - Memory usage (%) <br/> n - Name <br/> N - Number of Processes <br/> p - PID of the instance's init process <br/> P - Profiles <br/> s - State <br/> S - Number of snapshots <br/> t - Type (persistent or ephemeral) <br/> u - CPU usage (in seconds) <br/> U - Started date <br/> L - Location of the instance (e.g. its cluster member) <br/> f - Base Image Fingerprint (short) <br/> F - Base Image Fingerprint (long)</p>

<p>Custom columns are defined with &quot;[config:|devices:]key[:name][:maxWidth]&quot;: <br/> KEY: The (extended) config or devices key to display. If [config:|devices:] is omitted then it defaults to config key. <br/> NAME: Name to display in the column header. <br/> Defaults to the key if not specified or empty.</p>

<pre>MAXWIDTH: Max width of the column (longer results are truncated).
Defaults to -1 (unlimited). Use 0 to limit to the column header size.
</pre>

 <h2>OPTIONS</h2>
<p><b>--all-projects</b>[=false] 	``Display instances from all projects</p>

<p><b>-c</b>, <b>--columns</b>=&quot;ns46tSL&quot; 	``Columns</p>

<p><b>--fast</b>[=false] 	``Fast mode (same as --columns=nsacPt)</p>

<p><b>-f</b>, <b>--format</b>=&quot;table&quot; 	``Format (csv|json|table|yaml|compact|markdown), use suffix &quot;,noheader&quot; to disable headers and &quot;,header&quot; to enable it if missing, e.g. csv,header</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--debug</b>[=false] 	Show all debug messages</p>

<p><b>--explain</b>[=false] 	If the command is valid, explain its parsed arguments instead of running it</p>

<p><b>--force-local</b>[=false] 	Force using the local unix socket</p>

<p><b>-h</b>, <b>--help</b>[=false] 	Print help</p>

<p><b>--project</b>=&quot;&quot; 	Override the source project``</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Don't show progress information</p>

<p><b>--sub-commands</b>[=false] 	Use with help or --help to view sub-commands</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	Show all information messages</p>

<p><b>--version</b>[=false] 	Print version number</p>

 <h2>EXAMPLE</h2>
<pre>  incus list -c nFs46,volatile.eth0.hwaddr:MAC,config:image.os,devices:eth0.parent:ETHP
    Show instances using the &quot;NAME&quot;, &quot;BASE IMAGE&quot;, &quot;STATE&quot;, &quot;IPV4&quot;, &quot;IPV6&quot; and &quot;MAC&quot; columns.
    &quot;BASE IMAGE&quot;, &quot;MAC&quot; and &quot;IMAGE OS&quot; are custom columns generated from instance configuration keys.
    &quot;ETHP&quot; is a custom column generated from a device key.
  incus list -c ns,user.comment:comment
    List instances with their running state and user comment.
</pre>

 <h2>SEE ALSO</h2>
<p><b>incus(1)</b></p>

 <h2>HISTORY</h2>
<p>24-Sep-2026 Auto generated by spf13/cobra</p>
