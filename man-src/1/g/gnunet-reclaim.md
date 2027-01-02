---
title: "gnunet-reclaim(1)"
name: "gnunet-reclaim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-reclaim/"
description: "gnunet-reclaim – Command-line tools for re:claimID subsystem"
---

<p><code>gnunet-reclaim</code> – Command-line tools for re:claimID subsystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-reclaim</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-e</code> <var>EGO</var> | <code>--ego=</code><var>EGO</var>] [<code>-a</code> <var>NAME</var> | <code>--add=</code><var>NAME</var>] [<code>-V</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var>] [<code>-d</code> <var>ID</var> | <code>--delete=</code><var>ID</var>] [<code>-r</code> <var>RP</var> | <code>--rp=</code><var>RP</var>] [<code>-D</code> | <code>--dump</code>] [<code>-A</code> | <code>--credentials</code>] [<code>-I</code> | <code>--credential-id</code><var>CREDENTIAL_ID</var>] [<code>-N</code> | <code>--credential-name</code>AR NAME] [<code>-i</code> <var>A1,A2,...</var> | <code>--issue=</code><var>A1,A2,...</var>] [<code>-C</code> <var>TICKET</var> | <code>--consume=</code><var>TICKET</var>] [<code>-R</code> <var>TICKET</var> | <code>--revoke=</code><var>TICKET</var>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-T</code> | <code>--tickets</code>] [<code>-E</code> <var>INTERVAL</var> | <code>--expiration=</code><var>INTERVAL</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-reclaim</code> allows you to manage identity attributes and manage authorizations.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to LOGFILE.</dd> 
<dt><code>-e</code> <var>EGO</var> | <code>--ego=</code><var>EGO</var></dt> 
<dd>Specify identity to use. Always required.</dd> 
<dt><code>-a</code> <var>NAME</var> | <code>--add=</code><var>NAME</var></dt> 
<dd>Add or update an attribute with NAME. Must be used in conjunction with -V</dd> 
<dt><code>-V</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var></dt> 
<dd>Specify value of attribute to add or update.</dd> 
<dt><code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var></dt> 
<dd>Specify type of attribute to add (Default: STRING)</dd> 
<dt><code>-d</code> <var>ID</var> | <code>--delete=</code><var>ID</var></dt> 
<dd>Delete an attribute with ID.</dd> 
<dt><code>-E</code> <var>INTERVAL</var> | <code>--expiration=</code><var>INTERVAL</var></dt> 
<dd>Specify relative expiration interval (freshness) of attribute.</dd> 
<dt><code>-D</code> | <code>--dump</code></dt> 
<dd>List all attributes for given identity.</dd> 
<dt><code>-A</code> | <code>--credentials</code></dt> 
<dd>List credentials for a given identity.</dd> 
<dt><code>-I</code> | <code>--credential-id=</code><var>CREDENTIAL_ID</var></dt> 
<dd>Credential ID to use when creating an attribute backed by a credential</dd> 
<dt><code>-N</code> | <code>--credential-name=</code><var>NAME</var></dt> 
<dd>The name of the credential to add.</dd> 
<dt><code>-i</code> <var>A1,A2,...</var> | <code>--issue=</code><var>A1,A2,...</var></dt> 
<dd>Authorize a relying party to access a set of attributes. Must be used in conjunction with -r. Returns a TICKET.</dd> 
<dt><code>-r</code> <var>RP</var> | <code>--rp=</code><var>RP</var></dt> 
<dd>The relying party to authorize (see -i). RP is a PKEY of the entity.</dd> 
<dt><code>-C</code> <var>TICKET</var> | <code>--consume=</code><var>TICKET</var></dt> 
<dd>Consume TICKET and retrieve shared attributes. To be used by RP.</dd> 
<dt><code>-R</code> <var>TICKET</var> | <code>--revoke=</code><var>TICKET</var></dt> 
<dd>Revoke TICKET. To be used by identity which issued TICKET.</dd> 
<dt><code>-T</code> | <code>--tickets</code></dt> 
<dd>List issued tickets.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
