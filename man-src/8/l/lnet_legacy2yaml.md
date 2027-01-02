---
title: "lnet_legacy2yaml(8)"
name: "lnet_legacy2yaml"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lnet_legacy2yaml/"
description: "lnet_legacy2yaml – convert legacy LNet module parameters to YAML"
---

<p>lnet_legacy2yaml – convert legacy LNet module parameters to YAML</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lnet_legacy2yaml</code></td> <td>[<i>options</i>] [<i>inline-legacy-string</i>]</td> </tr>
</table><table> <tr> <td><code>lnet_legacy2yaml</code></td> <td>[<i>-i</i> <i>ip2nets_file</i>] [<i>-r</i> <i>routes_file</i>] [<i>-n</i> <i>networks_file</i>] [<i>-m</i> <i>modprobe_file</i>] [<i>-o</i> <i>output_file</i>] [<i>--default-hop</i> [<i>HOP</i>]] [<i>inline-legacy-string</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>lnet_legacy2yaml</b> utility parses deprecated Lustre LNet module parameter syntaxes (<b>ip2nets=</b>, <b>routes=</b>, and <b>networks=</b>) and emits an equivalent YAML document usable by <b>lnetctl</b>(8) via</p>
<dl> 
 
<dd>lnetctl import &lt; output.yaml</dd>
</dl>
<p>Kernel parsing of ip2nets was deprecated in Lustre 2.10; user space now resolves interface patterns. This tool facilitates migration from legacy module configuration files (e.g. <b>modprobe.conf</b> / <b>lustre.conf</b>) to the YAML form consumed by modern LNet configuration workflows.</p>
<p>Input may be supplied through any combination of positional inline argument, file options, or standard input. If no positional inline argument is provided and stdin is not a TTY, data is read from stdin. Multiple sources accumulate: ip2nets files first, route files, then inline/stdin content.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--ip2nets</b> <i>FILE</i></dt> 
<dd>File containing one or more ip2nets rules separated by semicolons (;) or newlines. May be specified multiple times.</dd> 
<dt><b>-r</b>, <b>--routes</b> <i>FILE</i></dt> 
<dd>File containing one or more routes entries separated by semicolons (;) or newlines. May be specified multiple times.</dd> 
<dt><b>-n</b>, <b>--networks</b> <i>FILE</i></dt> 
<dd>File containing one or more networks entries separated by commas (,) or newlines. May be specified multiple times.</dd> 
<dt><b>-m</b>, <b>--modprobe</b> <i>FILE</i></dt> 
<dd>Modprobe configuration file (e.g. <b>/etc/modprobe.d/lnet.conf</b>) to parse for lnet module parameters. The tool extracts <b>ip2nets= ,</b> <b>routes= ,</b> and <b>networks=</b> values from lines matching</dd>
<dd><b>options lnet ip2nets=&quot;...&quot; routes=&quot;...&quot; networks=&quot;...&quot;</b></dd> 
 
<dd>May be specified multiple times. Line continuations (backslash-newline) are supported.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>FILE</i></dt> 
<dd>Write YAML to FILE instead of stdout.</dd> 
<dt><b>--default-hop [<i>HOP</i>]</b></dt> 
<dd>Assign a default hopcount to routes lacking an explicit hop token. If HOP is omitted, 1 is used. Range: 1-255. Explicit hopcounts in input are never overridden.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage summary.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>Usage error or no data provided.</dd> 
<dt><b>2</b></dt> 
<dd>Parsing error or file I/O error (message on stderr).</dd>
</dl> <h2>NOTES</h2> <h3>Legacy networks Syntax</h3>
<p>Comma-separated list of network specifications:</p>
<dl> 
 
<dd><i>nettype</i> [<i>id</i>] [<i>(</i>iface-list<i>)</i>]</dd>
</dl>
<p>Examples:</p>
<dl> 
 
<dd><b>tcp</b> <br/> <b>tcp0(eth0)</b> <br/> <b>tcp0(eth0),o2ib(ib0)</b></dd>
</dl> <h3>Legacy ip2nets Syntax</h3>
<p>Each rule: <i>net-spec ip-pattern</i> { <i>ip-pattern</i> }</p>
<p>Net spec: <i>nettype id</i> optionally followed by interface list in parentheses, e.g.:</p>
<dl> 
 
<dd><b>tcp0(eth0,eth1) 192.168.0.*</b></dd>
</dl>
<p>IP patterns support wildcards (<b>*</b>) and bracket expressions for sets/ranges, e.g.:</p>
<dl> 
 
<dd>132.6.[1-3].[2-8/2]</dd>
</dl>
<p>Rules are separated by semicolons or newlines. The first matching rule for a given network wins.</p> <h3>Legacy routes Syntax</h3>
<p>Two route formats are supported:</p>
<p><b>Legacy format:</b></p>
<dl> 
 
<dd><i>netspec</i> [<i>hopcount</i>] <i>gateway</i> { <i>gateway</i> ... }</dd>
</dl>
<p>Gateway NIDs may end with an optional priority suffix: <b>gateway:PRIORITY</b> (e.g. <b>10.0.0.1@o2ib0:5</b>). The first numeric token (1-255) after the network spec is treated as hopcount. If omitted and <b>--default-hop</b> is not used, hop is left unspecified in YAML.</p>
<p><b>Alternative format (lustre_routes_config syntax):</b></p>
<dl> 
 
<dd><i>network</i> <b>: { gateway: </b>gateway<b>@</b>exitnet [ , <i>hop: </i>hopcount<i>]</i> [ , <i>priority: </i>priority<i> ] }</i></dd>
</dl>
<p>This format explicitly names parameters and allows them in any order. Parameters are separated by commas. The <b>gateway</b> parameter is mandatory; hop and priority are optional.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>tcp1: { gateway: 10.1.1.2@tcp0, priority: 3 }
tcp4: { gateway: 10.3.3.4@tcp }
tcp6: { gateway: 10.3.3.6@tcp, hop: 2, priority: 5 }
tcp7: { gateway: 10.3.3.[6-12]@tcp, priority: 20, hop: 8 }</pre> </dd>
</dl>
<p>Both formats may be mixed freely in the same input file or stream. The tool automatically detects which format each line uses.</p> <h3>YAML Output Format</h3>
<p>The tool emits up to three top-level sequences:</p>
<dl> 
 
<dd>net: <br/> ip2nets: <br/> route:</dd>
</dl>
<p>Example:</p>
<pre>net:
  - net type: tcp0
    local NI(s):
    -     interfaces:
              0: eth0
ip2nets:
  - net-spec: tcp0
    interfaces:
         0: eth0
    ip-range:
         0: 192.168.0.[2,4]
  - net-spec: o2ib0
    ip-range:
         0: 192.168.0.*
route:
  - net: tcp0
    gateway: 10.0.0.[1-2]@o2ib0
    hop: 2
    priority: 5
  - net: tcp0
    gateway: 10.0.0.[3-4]@o2ib0
    hop: 2
    priority: 10</pre>
<p>Any IP pattern beginning with an asterisk (e.g. *.*.*.*) is automatically wrapped in double quotes to avoid YAML alias semantics.</p> <h3>Behavior Notes</h3>
<ul> <li>Rule / entry separators: semicolon (;) or newline.</li> <li>Comments initiated by '#' are stripped (not valid inside bracket expressions).</li> <li>IP patterns are preserved verbatim (no expansion of bracket/range expressions).</li> <li>Interfaces are listed in the order provided.</li> <li>Multiple ip2nets/routes/networks files are concatenated in given order.</li> <li>Gateway priority parsed only when final colon + digits suffix present (naive IPv6 avoidance). This limitation does not apply to the alternative route format where priority is explicitly named.</li> <li>Both legacy and alternative route formats may be freely mixed in the same file. Each line is automatically detected and parsed according to its format.</li> <li>Modprobe files are processed first, followed by explicit ip2nets files, routes files, networks files, then inline/stdin content.</li> <li>Line continuations in modprobe files (backslash-newline) are handled automatically.</li>
</ul> <h2>CAVEATS</h2>
<ul> <li>Does not expand bracket/range expressions to concrete addresses.</li> <li>Simple validation only; malformed nested bracket constructs may not produce intuitive errors.</li> <li>Priority parsing does not support IPv6 literal addresses with trailing numeric segments separated by colons.</li>
</ul> <h2>EXAMPLES</h2>
<p>Convert networks parameter:</p>
<dl> 
 
<dd> <pre><b>$ lnet_legacy2yaml 'options lnet networks=&quot;tcp0(eth0),o2ib(ib0)&quot;'</b>
net:
  - net type: tcp0
    local NI(s):
    -     interfaces:
              0: eth0
  - net type: o2ib
    local NI(s):
    -     interfaces:
              0: ib0</pre> </dd>
</dl>
<p>Convert simple ip2nets string:</p>
<dl> 
 
<dd> <pre><b>$ lnet_legacy2yaml \</b>
<b>   'tcp0(eth0,eth1) 10.0.0.*; o2ib0 192.168.[1-2].*'</b></pre> </dd>
</dl>
<p>Extract both parameters from an options line:</p>
<dl> 
 
<dd> <pre><b>$ lnet_legacy2yaml \</b>
<b>   'options lnet ip2nets=&quot;tcp0 10.0.0.*&quot; \</b>
<b>   routes=&quot;tcp0 1 10.0.0.1@o2ib0&quot;'</b></pre> </dd>
</dl>
<p>Parse modprobe configuration file:</p>
<dl> 
 
<dd> <pre><b>$ lnet_legacy2yaml -m /etc/modprobe.d/lnet.conf \</b>
<b>   -o lnet.yaml</b></pre> </dd>
</dl>
<p>Convert routes using alternative format:</p>
<dl> 
 
<dd> <pre><b>$ cat routes.conf</b>
tcp1: { gateway: 10.1.1.2@tcp0, priority: 3 }
tcp4: { gateway: 10.3.3.4@tcp }
tcp6: { gateway: 10.3.3.6@tcp, hop: 2, priority: 5 }
tcp7: { gateway: 10.3.3.[6-12]@tcp, priority: 20, hop: 8 }
<b>$ lnet_legacy2yaml -r routes.conf</b>
route:
  - net: tcp1
    gateway: 10.1.1.2@tcp0
    priority: 3
  - net: tcp4
    gateway: 10.3.3.4@tcp
  - net: tcp6
    gateway: 10.3.3.6@tcp
    hop: 2
    priority: 5
  - net: tcp7
    gateway: 10.3.3.[6-12]@tcp
    hop: 8
    priority: 20</pre> </dd>
</dl>
<p>Files plus default hop:</p>
<dl> 
 
<dd> <pre><b>$ lnet_legacy2yaml -i ip.rules -r routes.rules \</b>
<b>   --default-hop 2 -o lnet.yaml</b></pre> </dd>
</dl>
<p>Import into LNet:</p>
<dl> 
 
<dd> <pre><b>$ lnetctl import &lt; lnet.yaml</b></pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Generated with assistance from automated tooling; further maintained by Lustre contributors.</p> <h2>AVAILABILITY</h2>
<p><b>lnet_legacy2yaml</b> is part of the <b>lustre</b>(7) filesystem package since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lnetctl</b>(8)</p>
