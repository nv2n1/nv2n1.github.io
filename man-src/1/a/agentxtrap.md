---

title: "agentxtrap(1)"
name: "agentxtrap"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agentxtrap/"
description: "agentxtrap – send an AgentX NotifyPDU to an AgentX master agent"
---

<p>agentxtrap – send an AgentX NotifyPDU to an AgentX master agent</p> <h2>SYNOPSIS</h2>
<pre><code>agentxtrap [OPTIONS] trap-oid [OID TYPE VALUE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>agentxtrap</b> issues an AgentX NotifyPDU to a master agent. One or more object identifiers (OIDs) can be given as arguments on the command line. A type and a value must accompany each object identifier. Each variable name is given in the format specified in <i><a href="/docs/linux/man/5-variables/">variables</a>(5)</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> contextName</i></dt> 
<dd>if the <b>-c</b> option is present then the notification is sent in the nondefault name context.</dd> 
<dt><b>-U</b><i> uptime</i></dt> 
<dd>if the <b>-U</b> option is present then that value, parsed as centiseconds, is taken to be the sysUpTime field of the application.</dd> 
<dt><b>-x</b><i> ADDRESS</i></dt> 
<dd>if the <b>-x</b> option is present then contact the AgentX master at ADDRESS and not the default one.</dd>
</dl>
<p>Additionally all the options described in <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> under the <b>MIB PARSING OPTIONS</b>, <b>LOGGING OPTIONS</b> and <b>INPUT OPTIONS</b> headers as well as the <b>-d</b>, <b>-D</b>, <b>-m</b> and <b>-M</b> options are supported.</p>
<p>In <i>OID TYPE VALUE</i> the parsing of the <i>VALUE</i> field is controlled by the <i>TYPE</i> field. The possible values for the <i>TYPE</i> field is one of the following characters:</p> <dl> 
<dt><b>=</b></dt> 
<dd>Let <i>OID</i> decide how <i>VALUE</i> should be interpreted</dd> 
<dt><b>i</b></dt> 
<dd>INTEGER</dd> 
<dt><b>u</b></dt> 
<dd>Unsigned</dd> 
<dt><b>c</b></dt> 
<dd>Counter32</dd> 
<dt><b>s</b></dt> 
<dd>OCTET STRING of characters</dd> 
<dt><b>x</b></dt> 
<dd>OCTET STRING, entered as a sequence of optionally space separated hexadecimal digit pairs</dd> 
<dt><b>d</b></dt> 
<dd>OCTET STRING, entered as a sequence of space-separated decimal digits in the range 0 - 255</dd> 
<dt><b>n</b></dt> 
<dd>NULL</dd> 
<dt><b>o</b></dt> 
<dd>OBJECT IDENTIFIER</dd> 
<dt><b>t</b></dt> 
<dd>TimeTicks</dd> 
<dt><b>a</b></dt> 
<dd>IpAddress</dd> 
<dt><b>b</b></dt> 
<dd>BITS</dd>
</dl><p>which are handled in the same way as the <b>snmpset</b> command.</p><h2>EXAMPLES</h2>
<p>To send a generic linkUp trap to the manager for interface 1 the following command can be used:</p>
<p>agentxtrap netSnmp.0.3 ifindex.1 i 1</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/1-snmpset/">snmpset</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5), RFC 2741</p>
