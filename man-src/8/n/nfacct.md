---
title: "nfacct(8)"
name: "nfacct"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfacct/"
description: "nfacct – command line tool to create/retrieve/delete accounting objects"
---

<p>nfacct – command line tool to create/retrieve/delete accounting objects</p> <h2>SYNOPSIS</h2>
<pre><code>nfacct command [name] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfacct</b> is the command line tool that allows to manipulate the Netfilter's extended accounting infrastructure.</p> <h2>COMMANDS</h2>
<p>These commands specify the action that nfacct performs. Only one of them can be specified at any given time.</p>
<dl> 
<dt><b>list </b></dt> 
<dd>List the existing accounting object in table.</dd> 
<dt><b>restore </b></dt> 
<dd>Restore accounting object table by reading from stdin. Input format is the one used as output by the list command.</dd> 
<dt><b>add </b></dt> 
<dd>Add new accounting object.</dd> 
<dt><b>delete </b></dt> 
<dd>Delete accounting object.</dd> 
<dt><b>get </b></dt> 
<dd>Get existing accounting object.</dd> 
<dt><b>flush </b></dt> 
<dd>Delete all unused accounting objects.</dd> 
<dt><b>version </b></dt> 
<dd>Displays the version information.</dd> 
<dt><b>help </b></dt> 
<dd>Displays the help message.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>This tool also allows a couple of options with the get and list commands that are:</dt> 
 
<dt><b>reset </b></dt> 
<dd>That atomically obtains and resets the counters.</dd> 
<dt><b>xml </b></dt> 
<dd>That displays the output in XML format. <b>json </b> That displays the output in JSON format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p> <h2>BUGS</h2>
<p>Please, report them to netfilter-devel@vger.kernel.org or file a bug in Netfilter's bugzilla (https://bugzilla.netfilter.org).</p> <h2>AUTHORS</h2>
<p>Pablo Neira Ayuso wrote and maintains the nfacct tool.</p>
<p>Man page written by Pablo Neira Ayuso &lt;pablo@netfilter.org&gt;.</p>
