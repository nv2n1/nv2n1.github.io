---
title: "yadifad(8)"
name: "yadifad"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yadifad/"
description: "YADIFAD – an authoritative Internet domain name server."
---

<p>YADIFAD – an authoritative Internet domain name server.</p> <h2>SYNOPSIS</h2>
<pre><code>yadifad [--config|-c configfile] [--daemon|-d] [-u uid] [-g gid] [-V] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>yadifad is a Domain Name System (DNS) server, part of the YADIFA distribution from EURid vzw/asbl. The latest version of YADIFA can be found on: <br/> <br/> <b>http://www.yadifa.eu/download</b> <br/> <br/>
</p>

<p>yadifad reads the zone files from yadifad.conf, and starts up an authoritative name server. It listens to UDP and TCP DNS queries and returns answers from its own database.</p>
<p>yadifad knows the main DNS protocols:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>AXFR</dd> 
<dt><b>*</b></dt> 
<dd>IXFR</dd> 
<dt><b>*</b></dt> 
<dd>DNSSEC</dd> 
<dt><b>*</b></dt> 
<dd>DNS Update</dd> 
<dt><b>*</b></dt> 
<dd>NOTIFY</dd>
</dl>
<p>yadifad works only with 1 CLASS:</p>

<table> <tr> <td>Class </td> <td>Value </td> <td>Definition</td> </tr> <tr> <td></td> </tr> <tr> <td>IN</td> <td>1 </td> <td>Internet class</td> </tr>
</table>
<p>yadifad supports following TYPES:</p>

<table> <tr> <td>Type </td> <td>Value </td> <td>Defining RFC</td> </tr> <tr> <td></td> </tr> <tr> <td>A </td> <td>1 </td> <td>1035</td> </tr> <tr> <td>AAAA </td> <td>28 </td> <td>3596</td> </tr> <tr> <td>CNAME </td> <td>5 </td> <td>1035</td> </tr> <tr> <td>DNSKEY </td> <td>48 </td> <td>4034</td> </tr> <tr> <td>DS </td> <td>43 </td> <td>4034</td> </tr> <tr> <td>HINFO </td> <td>12 </td> <td>1035</td> </tr> <tr> <td>MX </td> <td>15 </td> <td>1035</td> </tr> <tr> <td>NAPTR </td> <td>35 </td> <td>3403</td> </tr> <tr> <td>NS </td> <td>2 </td> <td>1035</td> </tr> <tr> <td>NSEC </td> <td>47 </td> <td>4034</td> </tr> <tr> <td>NSEC3 </td> <td>50 </td> <td>5155</td> </tr> <tr> <td>NSEC3PARAM </td> <td>51 </td> <td>5155</td> </tr> <tr> <td>PTR </td> <td>12 </td> <td>1035</td> </tr> <tr> <td>RRSIG </td> <td>46 </td> <td>4034</td> </tr> <tr> <td>SOA </td> <td>6 </td> <td>1035</td> </tr> <tr> <td>SRV </td> <td>33 </td> <td>2782</td> </tr> <tr> <td>SSHFP </td> <td>44 </td> <td>4255</td> </tr> <tr> <td>TXT </td> <td>16 </td> <td>1035</td> </tr>
</table>
<p>Other tyes and pseudo resource records:</p>

<table> <tr> <td>Type </td> <td>Value </td> <td>Defining RFC</td> </tr> <tr> <td></td> </tr> <tr> <td>* </td> <td>255 </td> <td>1035</td> </tr> <tr> <td>AXFR </td> <td>252 </td> <td>1035</td> </tr> <tr> <td>IXFR </td> <td>251 </td> <td>1035</td> </tr> <tr> <td>OPT </td> <td>41 </td> <td>6891</td> </tr>
</table> <h2>OPTIONS</h2>
<dl> 
<dt>[<b>--config|-c</b><i> configfile</i>]</dt> 
<dd>Another config file will be used.</dd> 
<dt>[<b>--daemon|-d</b>]</dt> 
<dd>Starts the name server in daemon mode (default)</dd> 
<dt>[<b>--uid|-u</b><i> uid</i>]</dt> 
<dd>Starts the name server with the given uid.</dd> 
<dt>[<b>--gid|-g</b><i> gid</i>]</dt> 
<dd>Starts the name server with the given gid.</dd> 
<dt>[<b>-V</b>]</dt> 
<dd>Shows version information.</dd> 
<dt>[<b>--help|-h</b>]</dt> 
<dd>Shows a help text</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>reloads the zone and key sections in the configuration file and reloads the zone file(s) with incremented serial number, and close all log files and reopens them.</dd> 
<dt>SIGINT</dt> 
<dd>shutdowns the server</dd> 
<dt>SIGTERM</dt> 
<dd>(see SIGINT)</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The yadifad.conf itself is mandatory, but can be empty. No options is needed for using yadifad DNS name server.</p>
<p>The yadifad configuration options can be found in yadifad.conf.5 man page. A complete description is provided in the YADIFA 3.0.9 Reference Manual (YM26).</p> <h2>FILES</h2>
<dl> 
<dt>yadifad.conf</dt> 
<dd>The YADIFA configuration file.</dd> 
<dt>yadifad</dt> 
<dd>The name server binary.</dd> 
<dt>yadifad.8</dt> 
<dd>This man page.</dd> 
<dt>yadifad.conf.5</dt> 
<dd>Configuration man page for YADIFA.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-yadifad-conf/">yadifad.conf</a></i>(5)</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>OpenSSL</dt> 
<dd>yadifad requires OpenSSL version 1.1.1 or later.</dd>
</dl> <h2>CHANGES</h2>
<p>Please check the README file from the source code.</p> <h2>VERSION</h2>
<p>Version: 3.0.9 of 2026-03-24.</p> <h2>MAILING LISTS</h2>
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
<dd>(C)2011-2025, EURid vzw/asbl <br/> B-1831 Diegem, Belgium <br/> <b>info@yadifa.eu</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Gery Van Emelen <br/> Email: <b>Gery.VanEmelen@EURid.eu</b> <br/> Eric Diaz Fernandez <br/> Email: <b>Eric.DiazFernandez@EURid.eu</b></p>
<p>WWW: <b>http://www.EURid.eu</b></p>
