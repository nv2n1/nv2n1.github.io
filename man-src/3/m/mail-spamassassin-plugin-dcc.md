---
title: "Mail::SpamAssassin::Plugin::DCC(3)"
name: "mail-spamassassin-plugin-dcc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-dcc/"
description: "Mail::SpamAssassin::Plugin::DCC – perform DCC check of messages"
---

<p>Mail::SpamAssassin::Plugin::DCC – perform DCC check of messages</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::DCC
  full DCC_CHECK        eval:check_dcc()
  full DCC_CHECK_50_79  eval:check_dcc_reputation_range('50','79')</code></pre><h2>DESCRIPTION</h2>
<p>The DCC or Distributed Checksum Clearinghouse is a system of servers collecting and counting checksums of millions of mail messages. The counts can be used by SpamAssassin to detect and filter spam.</p>
<p>See https://www.dcc-servers.net/dcc/ for more information about DCC.</p>
<p>Note that DCC is disabled by default in &quot;v310.pre&quot; because its use requires software that is not distributed with SpamAssassin and that has license restrictions for certain commercial uses. See the DCC license at https://www.dcc-servers.net/dcc/LICENSE for details.</p>
<p>Enable it by uncommenting the &quot;loadplugin Mail::SpamAssassin::Plugin::DCC&quot; confdir/v310.pre or by adding this line to your local.pre. It might also be necessary to install a DCC package, port, rpm, or equivalent from your operating system distributor or a tarball from the primary DCC source at https://www.dcc-servers.net/dcc/#download See also https://www.dcc-servers.net/dcc/INSTALL.html</p> <h2>TAGS</h2>
<p>The following tags are added to the set, available for use in reports, header fields, other plugins, etc.:</p>

<pre>  _DCCB_    DCC server ID in X-DCC-*-Metrics header field name
  _DCCR_    X-DCC-*-Metrics header field body
  _DCCREP_  DCC Reputation or percent bulk mail (0..100) from
              commercial DCC software
</pre> <h2>USER SETTINGS</h2>
<dl> 
<dt>use_dcc (0|1)		(default: 1)</dt> 
<dd>Whether to use DCC, if it is available.</dd> 
<dt>use_dcc_rep (0|1)		(default: 1)</dt> 
<dd>Whether to use the commercial DCC Reputation feature, if it is available. Note that reputation data is free for all starting from DCC 2.x version, where it's automatically used.</dd> 
<dt>dcc_body_max NUMBER</dt> 
 
<dt>dcc_fuz1_max NUMBER</dt> 
 
<dt>dcc_fuz2_max NUMBER</dt> 
<dd>Sets how often a message's body/fuz1/fuz2 checksum must have been reported to the DCC server before SpamAssassin will consider the DCC check hit. 999999 is DCC's MANY count. <p>The default is 999999 for all these options.</p> </dd> 
<dt>dcc_rep_percent NUMBER</dt> 
<dd>Only the commercial DCC software provides DCC Reputations (but starting from DCC 2.x version it is available for all). A DCC Reputation is the percentage of bulk mail received from the last untrusted relay in the path taken by a mail message as measured by all commercial DCC installations. See http://www.rhyolite.com/dcc/reputations.html You &quot;must&quot; whitelist your trusted relays or MX servers with MX or MXDCC lines in /var/dcc/whiteclnt as described in the main DCC man page to avoid seeing your own MX servers as sources of bulk mail. See https://www.dcc-servers.net/dcc/dcc-tree/dcc.html#White-and-Blacklists The default is 90.</dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>dcc_timeout n		(default: 5)</dt> 
<dd>How many seconds you wait for DCC to complete, before scanning continues without the DCC results. A numeric value is optionally suffixed by a time unit (s, m, h, d, w, indicating seconds (default), minutes, hours, days, weeks).</dd> 
<dt>dcc_home STRING</dt> 
<dd>This option tells SpamAssassin where to find the dcc homedir. If not specified, try to use the locally configured directory from the &quot;cdcc homedir&quot; command. Try /var/dcc if that command fails.</dd> 
<dt>dcc_dccifd_path STRING</dt> 
<dd>This option tells SpamAssassin where to find the dccifd socket instead of a local Unix socket named &quot;dccifd&quot; in the &quot;dcc_home&quot; directory. If a socket is specified or found, use it instead of &quot;dccproc&quot;. <p>If specified, &quot;dcc_dccifd_path&quot; is the absolute path of local Unix socket or an INET socket specified as &quot;[Host]:Port&quot; or &quot;Host:Port&quot;. Host can be an IPv4 or IPv6 address or a host name Port is a TCP port number. The brackets are required for an IPv6 address.</p> <p>The default is &quot;undef&quot;.</p> </dd> 
<dt>dcc_path STRING</dt> 
<dd>Where to find the &quot;dccproc&quot; client program instead of relying on SpamAssassin to find it in the current PATH or &quot;dcc_home/bin&quot;. This must often be set, because the current PATH is cleared by <i>taint mode</i> in the Perl interpreter, <p>If a &quot;dccifd&quot; socket is found in &quot;dcc_home&quot; or specified explicitly with &quot;dcc_dccifd_path&quot;, use the dccifd(8) interface instead of &quot;dccproc&quot;.</p> <p>The default is &quot;undef&quot;.</p> </dd> 
<dt>dcc_options options</dt> 
<dd>Specify additional options to the <b>dccproc</b>(8) command. Only characters in the range [0-9A-Za-z ,._/-] are allowed for security reasons. <p>The default is &quot;undef&quot;.</p> </dd> 
<dt>dccifd_options options</dt> 
<dd>Specify additional options to send to the dccifd daemon with the ASCII protocol described on the <b>dccifd</b>(8) man page. Only characters in the range [0-9A-Za-z ,._/-] are allowed for security reasons. <p>The default is &quot;undef&quot;.</p> </dd> 
<dt>dcc_learn_score n		(default: undef)</dt> 
<dd>Report messages with total scores this much larger than the SpamAssassin spam threshold to DCC as spam.</dd>
</dl>
