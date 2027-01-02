---
title: "filtergen(8)"
name: "filtergen"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filtergen/"
description: "filtergen – packet filter compiler"
---

<p>filtergen – packet filter compiler</p>
 <h2>SYNOPSIS</h2>
<p>filtergen [ -h | --help ] [ -V | --version ] [ -c | --compile ] [ -t target | --target=target ] [ -o outfile | --output=outfile ] infile</p><p>filtergen [ -h | --help ] [ -V | --version ] [ -c | --compile ] [ -t target | --target=target ] [ -o outfile | --output=outfile ] [ -F policy | --flush=policy ]</p><h2>DESCRIPTION</h2>
<p><b>filtergen</b> compiles a high-level filtering description language into a variety of target formats.</p>
 <h2>USAGE</h2>
<p><b>filtergen</b> reads the ruleset from the <i>infile</i> specified on the command line (or standard input if <i>infile</i> is &quot;-&quot;) and outputs to standard output (or <i>outfile</i>) via an optionally specified backend.</p>

<p>Both short and GNU-style long option options are accepted:</p>

<dl> 
<dt><b>-c, --compile</b></dt> 
<dd>Only try to &quot;compile&quot; the input, and do not generate any output. This may be useful to check that an input file has no syntax errors in it before one attempts to use the result on a live server.  </dd> 
<dt><b>-t </b><i>target-filter</i><b>, --target=</b><i>target-filter</i><b></b></dt> 
<dd>If specified, <i>target-filter</i> will be used to select an output filter type, otherwise the default of <b>iptables</b> will be used. Supported backends are <b>iptables</b>, <b>ip6tables</b>, <b>iptables-restore</b>, <b>ip6tables-restore</b>, <b>ipchains</b>, <b>ipfilter</b> and <b>cisco</b> (for Cisco IOS access-lists).  </dd> 
<dt><b>-F </b><i>policy</i><b>, --flush=</b><i>policy</i><b></b></dt> 
<dd>Flush mode. Generate a set of rules for clearing all rules from the packet filter. Useful for firewall scripts that need to `shutdown' the firewall. You can supply a <i>policy</i> argument in place of the usual filename, to specify whether the flushed filter should default to <b>accept</b>, <b>reject</b>, or <b>drop</b>. It defaults to <b>accept</b>, equivalent to having no filter loaded at all. It is not necessary to specify an <i>infile</i> when using flush mode.  </dd> 
<dt><b>-o </b><i>outfile</i><b>, --output=</b><i>outfile</i><b></b></dt> 
<dd>Write output to <i>outfile</i> instead of standard output.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show command help.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show program version.  </dd>
</dl> <h2>BUGS</h2>
<p>Not all backends implement all features.</p>
<p>The packet filter is not optimised.</p>
 <h2>SEE ALSO</h2>
<p><b>fgadm</b>(8), <b>filter_syntax</b>(5), <b>filter_backends</b>(7)</p>
 <h2>AUTHOR</h2>
<p><b>filtergen</b> was originally written by Matthew Kirkwood. Jamie Wilkinson &lt;jaq@spacepants.org&gt; then rewrote a lot of the internals, added some features, and took on maintenance of the project.</p>
