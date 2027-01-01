---
title: "yadifa(8)"
name: "yadifa"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yadifa/"
description: "yadifa – utility for controlling yadifad(8)"
---

<p>yadifa – utility for controlling <i><a href="/docs/linux/man/8-yadifad/">yadifad</a></i>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>yadifa module [--config|-c configfile] [--server|-s host] [@host ] [--port|-p port] [-K key-name] [--version|-V] [-h] [--verbose|-v] [-t] command [[-q] zone]</code></pre><h2>DESCRIPTION</h2>
<p>yadifa controls the operation of yadifad with its control module (ctrl), part of the YADIFA distribution from EURid vzw/asbl. The latest version of YADIFA can be found on: <br/> <br/> <b>http://www.yadifa.eu/download</b> <br/> <br/>
</p>

<p>yadifa communicates with a name server over a TCP connection. Messages are authenticated using a TSIG signature. The key is a secret shared between client and server. The key can be defined using a &lt;key&gt; section both in the client and the server. Additionally, the client accepts a full definition as a command line option. Note that using authentication is mandatory when using the control module.</p>
<p>For details about the key, see the manual or the TSIG section below.</p> <h2>MODULES</h2>
<dl> 
<dt><b>*</b></dt> 
<dd><b>ctrl</b> <i>command</i> Controls yadifad.</dd>
</dl> <h2>SIMPLE USAGE</h2>
<p>For controlling yadifad a command can be:</p> <h3>NORMAL USE CASE</h3>
<p>yadifa ctrl @server -t command -q argument</p> <h3>FRIENDLIER USE CASE</h3>
<p>yadifa ctrl @server command argument</p>
<dl> 
<dt><b>ctrl</b> Module used for controlling yadifad</dt> 
 
<dt><b>server</b> Is the IP address of the name server to control. If no &quot;server&quot; argument is given yadifa.rc will be checked.</dt> 
 
<dt><b>command</b> Is the command to be invoked</dt> 
 
<dt><i>argument</i> Depending the command this can be e.g. a domain name.</dt> 

</dl> <h3>EXAMPLE</h3>
<p>yadifa ctrl @127.0.0.1 freeze somedomain.eu</p> <h2>OPTIONS</h2>
<dl> 
<dt>[<b>--config|-c </b><i>configfile</i>]</dt> 
<dd>Another config file will be used.</dd> 
<dt>[<b>--server|-s </b><i>host</i>] | [<b> @host </b>]</dt> 
<dd>Host is the remote server to operate. <p>e.g.:</p>  </dd>
</dl> <dl> 
<dt>yadifa --server 192.0.2.1</dt> 
 
<dt>yadifa @192.0.2.1</dt> 

</dl> <p>By default the DNS port is used. A port can be specified along with the IP address:</p>
<p>e.g.:</p>

<dl> 
<dt>yadifa --server &quot;192.0.2.1 port 5353&quot;</dt> 
 
<dt>yadifa @&quot;192.0.2.1 port 5353&quot;</dt> 

</dl> 
<dl> 
<dt>[<b>--port|-p </b><i>port</i>]</dt> 
<dd>Changes the DNS port. (default: 53)</dd> 
<dt>[<b>-K </b><i>key-name</i>]</dt> 
<dd>Name of the key to be used for the controller. It needs to have been defined using a &lt;key&gt; section. (default: 'ctrl-key')</dd> 
<dt>[<b>-y </b><i>hmac-algorithm:key-name:base64-key</i>]</dt> 
<dd>Definition of the key to be used for the controller.</dd>
</dl> <dl> 
<dt><i>hmac-algorithm</i></dt> 
<dd>Optional, can be: hmac-md5, hmac-sha1, hmac-sha224, hmac-256, hmac-384, hmac-512. (default: hmac-md5)</dd> 
<dt><i>key-name</i></dt> 
<dd>is the fqdn of the key.</dd> 
<dt><i>base64-key</i></dt> 
<dd>is a base64 encoding of the key bytes.</dd>
</dl> <p>e.g.:</p>

<dl> 
<dt>-y hmac-sha1:our-shared-secret:ThisIsASecretShared=</dt> 
 
<dt>-y our-shared-secret:ThisIsASecretShared=</dt> 

</dl> 
<dl> 
<dt>[<b>--verbose|-v</b>]</dt> 
<dd>Verbose output.</dd> 
<dt>[<b>--version|-V</b>]</dt> 
<dd>Show version information.</dd> 
<dt>[<b>--help|-h</b>]</dt> 
<dd>Show a help text</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt>[<b>-t</b>] <b>cfgreload</b></dt> 
<dd>Reload the settings from the configuration file on disk.</dd> 
<dt>[<b>-t</b>] <b>freeze</b> [<b>-q</b>] zone</dt> 
<dd>Disables dynamic updates to a zone.</dd> 
<dt>[<b>-t</b>] <b>freezeall</b> [<b>-q</b>] zone</dt> 
<dd>Disables dynamic updates to every zone currently loaded.</dd> 
<dt>[<b>-t</b>] <b>loglevel</b> <i>level</i></dt> 
<dd>Sets the log level to the given value (0-15), 6 = INFO, 15 = ALL.</dd> 
<dt>[<b>-t</b>] <b>logreopen</b></dt> 
<dd>Close all log files and reopens them.</dd> 
<dt>[<b>-t</b>] <b>notify</b></dt> 
<dd>Sends notifies to slaves of these zones.</dd> 
<dt>[<b>-t</b>] <b>querylog</b> [<i>enable|disable</i>]</dt> 
<dd>Sets the log for queries on or off (default: enable).</dd> 
<dt>[<b>-t</b>] <b>reload</b> [<b>-q</b>] zone</dt> 
<dd>Triggers the loading of the zone file(s) if the serial number is incremented.</dd> 
<dt>[<b>-t</b>] <b>shutdown</b></dt> 
<dd>Shuts down the server.</dd> 
<dt>[<b>-t</b>] <b>sync</b> [<b>-q</b>] [<i>zone</i>] [<b>clean</b>]</dt> 
<dd>Write the zone to disk and optionally cleans up the journal.</dd> 
<dt>[<b>-t</b>] <b>thaw</b> [<b>-q</b>] [<i>zone</i>]</dt> 
<dd>Enables dynamic updates to a zone.</dd> 
<dt>[<b>-t</b>] <b>thawall</b></dt> 
<dd>Enables dynamic updates to every zone.</dd> 
<dt>[<b>-t</b>] <b>unfreeze</b> [<b>-q</b>] [<i>zone</i>]</dt> 
<dd>Enables dynamic updates to a zone.</dd> 
<dt>[<b>-t</b>] <b>unfreezeall</b></dt> 
<dd>Enables dynamic updates to every zone.</dd> 
<dt>[<b>-t</b>] <b>zonecfgreload</b></dt> 
<dd>[<b>-q </b><i>zone</i>] <br/> Reload the zone information in the configuration file and reload the zone file(s) with increased serial number.</dd>
</dl> <h2>TSIG KEYS</h2>
<p>TSIG keys are used for authentication of messages. <br/> Their use is mandatory in the controller module. <br/>
</p>
<p>Several digest algorithms are supported for the TSIG key:</p> <dl> 
<dt><b>*</b></dt> 
<dd>hmac-md5</dd> 
<dt><b>*</b></dt> 
<dd>hmac-sha1</dd> 
<dt><b>*</b></dt> 
<dd>hmac-sha224</dd> 
<dt><b>*</b></dt> 
<dd>hmac-sha256</dd> 
<dt><b>*</b></dt> 
<dd>hmac-sha384</dd> 
<dt><b>*</b></dt> 
<dd>hmac-sha512</dd>
</dl> 
<p>Several methods can be used to generate the base64-encoded sequence of bytes for the secret:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>%openssl rand -base64 32</dd> 
<dt><b>*</b></dt> 
<dd>%dd if=/dev/random count=1 bs=32 2&gt;/dev/null|base64</dd> 
<dt><b>*</b></dt> 
<dd>%dd if=/dev/urandom count=1 bs=32 2&gt;/dev/null|base64</dd>
</dl>
<p>e.g.: <br/>
</p>

<pre>#!/bin/sh
# TSIG key generation example
# can a
key_algorithm=&quot;hmac-sha256&quot;
key_name=&quot;secretkey&quot;
key_secret=$(openssl rand -base64 32)
if [ ! &quot;x$1&quot; == &quot;x&quot; ]
then
	key_name=&quot;$1&quot;
fi
echo &quot;# Encoded for the yadifa command-line: -y $key_algorithm:$key_name:$key_secret&quot;
echo
echo &quot;&lt;key&gt;&quot;
echo &quot;algorithm $key_algorithm&quot;
echo &quot;name $key_name&quot;
echo &quot;secret $key_secret&quot;
echo &quot;&lt;/key&gt;&quot;
</pre> <h2>FILES</h2>
<dl> 
<dt>yadifa</dt> 
<dd>The name server remote client.</dd> 
<dt>${SYSCONFDIR}/yadifa.conf</dt> 
<dd>default yadifa configuration file.</dd> 
<dt>${HOME}/.yadifa.rc</dt> 
<dd>default rcfile.</dd> 
<dt>yadifa.conf.5</dt> 
<dd>Configuration man page for yadifa.</dd> 
<dt>yadifa.rc.5</dt> 
<dd>Configuration man page for yadifa.</dd> 
<dt>yadifa.8</dt> 
<dd>This man page.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>yadifa.conf</i>(5) <i><a href="/docs/linux/man/5-yadifa-rc/">yadifa.rc</a></i>(5) <i><a href="/docs/linux/man/8-yadifad/">yadifad</a></i>(8)</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>OpenSSL</dt> 
<dd>yadifad requires OpenSSL version 1.1.1 or later.</dd>
</dl> <h2>CHANGES</h2>
<p>Please check the ChangeLog file from the sources code.</p> <h2>VERSION</h2>
<p>Version: 3.0.9 of 2026-03-24.</p> <h2>MAILINGLIST</h2>
<p>There is a mailinglist for questions relating to any program in the yadifa package: <br/>
</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>yadifa-users@mailinglists.yadifa.eu</b> <br/> for submitting questions/answers.</dd> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-users</b> <br/> for subscription requests.</dd>
</dl>
<p>If you would like to stay informed about new versions and official patches send a subscription request to via:</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-announcements</b></dd>
</dl>
<p>(this is a read-only list).</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)2011-2025, EURid <br/> B-1831 Diegem, Belgium <br/> <b>info@yadifa.eu</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Gery Van Emelen <br/> Email: <b>Gery.VanEmelen@EURid.eu</b> <br/> Eric Diaz Fernandez <br/> Email: <b>Eric.DiazFernandez@EURid.eu</b></p>
<p>WWW: <b>http://www.EURid.eu</b></p>
