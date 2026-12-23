---

title: "iptables-xml(1)"
name: "iptables-xml"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iptables-xml/"
description: "iptables-xml – Convert iptables-save format to XML"
---

<p>iptables-xml – Convert iptables-save format to XML</p> <h2>SYNOPSIS</h2>
<pre><code>iptables-xml [-c] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>iptables-xml</b> is used to convert the output of iptables-save into an easily manipulatable XML format to STDOUT. Use I/O-redirection provided by your shell to write to a file.</p>
<dl> 
<dt><b>-c</b>, <b>--combine</b></dt> 
<dd>combine consecutive rules with the same matches but different targets. iptables does not currently support more than one target per match, so this simulates that by collecting the targets from consecutive iptables rules into one action tag, but only when the rule matches are identical. Terminating actions like RETURN, DROP, ACCEPT and QUEUE are not combined with subsequent targets.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output xml comments containing the iptables line from which the XML is derived  </dd>
</dl>
<p>iptables-xml does a mechanistic conversion to a very expressive xml format; the only semantic considerations are for -g and -j targets in order to discriminate between &lt;call&gt; &lt;goto&gt; and &lt;nane-of-target&gt; as it helps xml processing scripts if they can tell the difference between a target like SNAT and another chain.</p>
<p>Some sample output is:</p>
<p>&lt;iptables-rules&gt; <br/> &lt;table name=&quot;mangle&quot;&gt; <br/> &lt;chain name=&quot;PREROUTING&quot; policy=&quot;ACCEPT&quot; packet-count=&quot;63436&quot; byte-count=&quot;7137573&quot;&gt; <br/> &lt;rule&gt; <br/> &lt;conditions&gt; <br/> &lt;match&gt; <br/> &lt;p&gt;tcp&lt;/p&gt; <br/> &lt;/match&gt; <br/> &lt;tcp&gt; <br/> &lt;sport&gt;8443&lt;/sport&gt; <br/> &lt;/tcp&gt; <br/> &lt;/conditions&gt; <br/> &lt;actions&gt; <br/> &lt;call&gt; <br/> &lt;check_ip/&gt; <br/> &lt;/call&gt; <br/> &lt;ACCEPT/&gt; <br/> &lt;/actions&gt; <br/> &lt;/rule&gt; <br/> &lt;/chain&gt; <br/> &lt;/table&gt; &lt;/iptables-rules&gt;</p>

<p>Conversion from XML to iptables-save format may be done using the iptables.xslt script and xsltproc, or a custom program using libxsltproc or similar; in this fashion:</p>
<p>xsltproc iptables.xslt my-iptables.xml | iptables-restore</p>
 <h2>BUGS</h2>
<p>None known as of iptables-1.3.7 release</p> <h2>AUTHOR</h2>
<p>Sam Liddicott &lt;azez@ufomechanic.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables-save/">iptables-save</a></b>(8), <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p>
