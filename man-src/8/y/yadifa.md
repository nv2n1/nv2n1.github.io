---
title: "yadifa(8)"
name: "yadifa"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yadifa/"
description: "YADIFA is an utility for controlling YADIFAD"
---

<p>YADIFA is an utility for controlling YADIFAD </p>
<h2>Synopsis</h2>
<p>yadifa [<code>--config|-c</code><i> configfile</i>] [<code>-s</code><i> host</i>] [<code>@host </code>] [<code>-K</code><i> key-name</i>] [<code>--version|-V</code>] [<code>-h</code>] [<code>--verbose|-v</code>] <code>[-t]</code><i> command</i> [<code>[-q]</code><i> zone</i>] </p>
<h2>Description</h2>
<p>yadifa controls the operation of yadifad. yadifa communicates with a name server over a TCP connection. The protocol used between client &#8211; server is an extension of the DNS protocol. The authentication is done by a mutual key between client and server. This key has the same format as a TSIG. Authentication is not needed, but provides more secure communication if used. Several algorithms can be used for creating a TSIG:</p>
<dl>
<dt><code>*</code></dt>
<dd>HMAC-MD5</dd>
<dt><code>*</code></dt>
<dd>HMAC-SHA1</dd></dl>
<h2>Options</h2>
<dl>
<dt>[<code>--config|-c </code><i>configfile</i>]</dt>
<dd>&nbsp;Another config file will be used.&nbsp;</dd>
<dt>[<code>--server|-s </code><i>host</i>] | [<code> @host </code>]</dt>
<dd>&nbsp;Host is the remote server to operate.&nbsp; If used with a different port: e.g.: ./yadifa &#8211;server &quot;192.0.2.1 port 5353&quot;</dd>
<dt>[<code>-k </code><i>key-name</i>]</dt>
<dd>&nbsp;Name of the key to be used for the controller.&nbsp;</dd>
<dt>[<code>--verbose|-v</code>]</dt>
<dd>&nbsp;verbose output.&nbsp;</dd>
<dt>[<code>--version|-V</code>]</dt>
<dd>&nbsp;Show version information.&nbsp;</dd>
<dt>[<code>--help|-h</code>]</dt>
<dd>&nbsp;Show a help text&nbsp;</dd></dl>
<h2>Commands</h2>
<dl>
<dt>[<code>-t</code>] freeze [<code>-q</code>] zone</dt>
<dd>&nbsp;disables updates to a zone.&nbsp;</dd></dl>
<dl>
<dt>[<code>-t</code>] unfreeze [<code>-q</code>] zone</dt>
<dd>&nbsp;enables updates to a zone.&nbsp;</dd></dl>
<dl>
<dt>[<code>-t</code>] reload [<code>-q</code>] zone</dt>
<dd>&nbsp;triggers the loading of the zone file(s)&nbsp;if the serial number is incremented.&nbsp;</dd>
<dt>[<code>-t</code>] cfgreload</dt>
<dd>&nbsp;reload the settings from the configuration file.&nbsp;</dd></dl>
<dl>
<dt>[<code>-t</code>] zonecfgreload</dt>
<dd>[<code>-q </code><i>zone</i>]<br/>
&nbsp;reload the zone information in the configuration file and reload the zone file(s)&nbsp;with increased serial number.&nbsp; If a zone is specified only that zone section is reloaded.</dd>
<dt>[<code>-t</code>] sync [<code>-q</code>] zone [<code>--clean</code>]</dt>
<dd>&nbsp;write the zone to disk and optionally removes the journal.&nbsp; The extra [&#8211;clean] option will remove the journal.</dd>
<dt>[<code>-t</code>] querylog &#8211;enable|&#8211;disable</dt>
<dd>&nbsp;sets the log for queries on or off.&nbsp;</dd>
<dt>[<code>-t</code>] loglevel {&#8211;level|-l} level</dt>
<dd>&nbsp;sets the log level to the given value&nbsp;(0-15).&nbsp;</dd>
<dt>[<code>-t</code>] logreopen</dt>
<dd>&nbsp;close all log files and reopens them.&nbsp;</dd>
<dt>[<code>-t</code>] shutdown</dt>
<dd>&nbsp;shuts down the server.&nbsp;</dd></dl>
<h2>Files</h2>
<dl>
<dt>yadifa</dt>
<dd>&nbsp;The name server remote client.&nbsp;</dd>
<dt>SYSCONFDIR/yadifa.conf</dt>
<dd>&nbsp;The default yadifa configuration file.&nbsp;</dd>
<dt>$HOME/.yadifa.rc</dt>
<dd>&nbsp;default rcfile.&nbsp;</dd></dl>
<dl>
<dt>yadifa.rc.5</dt>
<dd>&nbsp;Configuration man page for yadifa.</dd>
<dt>yadifa.8</dt>
<dd>&nbsp;This man page.&nbsp;</dd></dl>
<h2>See Also</h2>
<p><i><a href="/docs/linux/man/5-yadifa-rc/">yadifa.rc</a></i>(5) <i><a href="/docs/linux/man/8-yadifad/">yadifad</a></i>(8) </p>
<h2>Requirements</h2>
<dl>
<dt>OpenSSL</dt>
<dd>yadifad requires OpenSSL version 0.9.8 or later.</dd></dl>
<h2>Changes</h2>
<p>Please check the ChangeLog file from the sources code.</p>
<h2>Version</h2>
<p>Version: 2.2.5 of 2017-04-20.</p>
<h2>Mailinglist</h2>
<p>There is a mailinglist for questions relating to any program in the yadifa package: </p>
<dl>
<dt><code>*</code></dt>
<dd><code>yadifa-users [at] mailinglists.yadifa.eu</code><br/>
 for submitting questions/answers.</dd></dl>
<dl>
<dt><code>*</code></dt>
<dd><code><a rel="nofollow" href="http://www.yadifa.eu/mailing-list-users">http://www.yadifa.eu/mailing-list-users</a></code><br/>
 for subscription requests.</dd></dl>
<p> If you would like to stay informed about new versions and official patches send a subscription request to via:</p>
<dl>
<dt><code>*</code></dt>
<dd><code><a rel="nofollow" href="http://www.yadifa.eu/mailing-list-announcements">http://www.yadifa.eu/mailing-list-announcements</a></code></dd></dl>
<p> (this is a read-only list).</p>
<h2>License And Copyright</h2>
<dl>
<dt>Copyright</dt>
<dd>(C)2011-2017, EURid<br/>
 B-1831 Diegem, Belgium<br/>
 <code>info [at] yadifa.eu</code></dd></dl>
<h2>Authors</h2>
<p>Gery Van Emelen<br/>
 Email: <code>Gery.VanEmelen [at] EURid.eu</code><br/>
 Eric Diaz Fernandez<br/>
 Email: <code>Eric.DiazFernandez [at] EURid.eu</code> </p>
<p> WWW: <code><a rel="nofollow" href="http://www.EURid.eu">http://www.EURid.eu</a></code></p>
