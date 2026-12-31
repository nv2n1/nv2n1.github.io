---

title: "net-snmp-config(1)"
name: "net-snmp-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-net-snmp-config/"
description: "net-snmp-config – returns information about installed net-snmp libraries and binaries"
---

<p>net-snmp-config – returns information about installed net-snmp libraries and binaries</p> <h2>SYNOPSIS</h2>
<pre><code>net-snmp-config [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>net-snmp-config</i> shell script is designed to retrieve the configuration information about the libraries and binaries dealing with the Simple Network Management Protocol (SNMP), built from the <b>net-snmp</b> source package. The information is particularly useful for applications that need to link against the SNMP libraries and hence must know about any other libraries that must be linked in as well.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>displays the net-snmp version number</dd> 
<dt><b>--indent-options</b></dt> 
<dd>displays the indent options from the Coding Style</dd> 
<dt><b>--debug-tokens</b></dt> 
<dd>displays a example command line to search to source code for a list of available debug tokens</dd>
</dl>
<p>SNMP Setup commands:</p>
<dl> 
<dt><b>--create-snmpv3-user</b> [-ro] [-a authpass] [-x privpass]</dt> 
<dd>[-X DES|AES] [-A MD5|SHA|SHA-512|SHA-384|SHA-256|SHA-224] [username]</dd>
</dl>
<p>These options produce the various compilation flags needed when building external SNMP applications:</p>
<dl> 
<dt><b>--base-cflags</b></dt> 
<dd>lists additional compilation flags needed for external applications (excludes <b>-I</b>. and extra developer warning flags, if any)</dd> 
<dt><b>--cflags</b></dt> 
<dd>lists additional compilation flags needed</dd> 
<dt><b>--libs</b></dt> 
<dd>lists libraries needed for building applications</dd> 
<dt><b>--agent-libs</b></dt> 
<dd>lists libraries needed for building subagents</dd> 
<dt><b>--netsnmp-libs</b></dt> 
<dd>lists netsnmp specific libraries</dd> 
<dt><b>--external-libs</b></dt> 
<dd>lists libraries needed by netsnmp libs</dd> 
<dt><b>--netsnmp-agent-libs</b></dt> 
<dd>lists netsnmp specific agent libraries</dd>
</dl>
<p><b>--external-agent-libs</b> lists libraries needed by netsnmp libs</p>
<p>Automated subagent building (produces an OUTPUTNAME binary file): [This feature has not been extensively tested, use at your own risk.]</p>
<dl> 
<dt><b>--compile-subagent</b> OUTPUTNAME [--norm] [--cflags flags]</dt> 
<dd>[--ldflags flags] mibmodule1.c [...]]</dd> 
<dt><b>--norm</b></dt> 
<dd>leave the generated .c file around to read.</dd> 
<dt><b>--cflags</b> flags</dt> 
<dd>extra cflags to use (e.g. <b>-I</b>...).</dd> 
<dt><b>--ldflags</b> flags</dt> 
<dd>extra ld flags to use (e.g. <b>-L</b>... <b>-l</b>...).</dd>
<dd>Details on how the net-nsmp package was compiled:</dd></dl>
<dl> 
<dt><b>--configure-options</b></dt> 
<dd>Display original configure arguments</dd> 
<dt><b>--snmpd-module-list</b></dt> 
<dd>Display the modules compiled into the agent</dd> 
<dt><b>--prefix</b></dt> 
<dd>Display the installation prefix</dd>
</dl>
