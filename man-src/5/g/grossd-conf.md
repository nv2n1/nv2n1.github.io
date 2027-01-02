---
title: "grossd.conf(5)"
name: "grossd-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-grossd-conf/"
description: "grossd.conf – Greylisting of Suspicious Sources daemon configuration file"
---

<p><b>grossd.conf</b> - Greylisting of Suspicious Sources daemon configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/grossd.conf</code></pre><h2>DESCRIPTION</h2>
<p><i>grossd</i>(8) reads configuration data from <i>/etc/grossd.conf</i> (or the file specified with <b>-f</b> on the command line). An example configuration file is installed by default. You have to set some configuration options in order to get <i>grossd</i>(8) running in your environment. The format is as follows:</p>
<p> <br/> name = value [ ; param ] ...</p>
<p>Not all options accept parameters - refer to individual descriptions. The comment separator is `#', everything after it is ignored by the config file parser.</p> <h3>Network configuration options</h3>
<dl> 
<dt><b>host</b></dt> 
<dd>is the address the server should listen for queries. Default is `localhost'.</dd> 
<dt><b>port</b></dt> 
<dd>is the port the server should listen for queries. Default is 5525.</dd> 
<dt><b>sync_listen</b></dt> 
<dd>is the address to listen for communication with the peer. It defaults to the <b>host</b> setting.</dd> 
<dt><b>sync_peer</b></dt> 
<dd>is the address of the peer used when running in clustered mode.</dd> 
<dt><b>sync_port</b></dt> 
<dd>is the tcp port number to listen to and connect to in communication with the peer. Default is 5524.</dd> 
<dt><b>status_host</b></dt> 
<dd>is the address <i>grossd</i>(8) listens for status queries. Default is `localhost'.</dd> 
<dt><b>status_port</b></dt> 
<dd>is the port number <i>grossd</i>(8) listens for status queries. Default is 5522.</dd> 
<dt><b>protocol</b></dt> 
<dd>activates the server protocols <i>grossd</i>(8) will support. Valid settings are `sjsms', `postfix' and `milter'.</dd> 
<dt><b>milter_listen</b></dt> 
<dd>is the socket address for the Milter service. The format is `proto:port@host'. Refer to Milter documentation for the specifics.</dd>
</dl> <h3>Core server options</h3>
<p>You can probably leave the default values for these settings. If your daily mail flow exceeds millions of messages per day you may want to tweak <b>query_timelimit</b> and/or <b>pool_maxthreads</b>. If you run <i>grossd</i>(8) in a server with limited memory you may want to adjust <b>filter_bits</b>.</p>
<dl> 
<dt><b>filter_bits</b></dt> 
<dd>is the size of the Bloom filter. The size will be 2^<b>filter_bits</b>. Lowering this value will increase the probability of false matches in each individual filter. Default is 24.</dd> 
<dt><b>number_buffers</b></dt> 
<dd>is the number of Bloom filters used in the ring queue. Raising this value will cause an entry to stay in the server's memory longer. Default is 8.</dd> 
<dt><b>rotate_interval</b></dt> 
<dd>is the number of seconds between Bloom filter rotations. Let <b>N := number_buffers</b> and <b>I := rotate_interval</b>. An entry will stay in the server's memory for <b>N - 0.5 * I</b> seconds on average. Defaults to 3600 seconds (one hour).</dd> 
<dt><b>update</b></dt> 
<dd>is the way server updates the database. Valid options are `grey' and `always'. If set to `grey', which is the default, <i>grossd</i>(8) will update the database only if the response is `STATUS_GREY'. Setting it to `always' may reduce the impact on DNS servers.</dd> 
<dt><b>grey_mask</b></dt> 
<dd>is the mask for <i>grossd</i>(8) to use when matching the `smtp-client-ip' against the database. Default is 24, which makes <i>grossd</i>(8) to treat addresses like <i>a.b.c.d</i> as <i>a.b.c.0</i>. Setting <b>grey_mask</b> to 32 makes <i>grossd</i>(8) to require that consecutive attempts are made from the same `smtp-client-ip'.</dd> 
<dt><b>grey_mask6</b></dt> 
<dd>is the same as <b>grey_mask</b> but for IPv6 addresses. Default is 64.</dd> 
<dt><b>statefile</b></dt> 
<dd>is the full path of the file that the server uses to store the state information. Default is not to have a statefile. You may want to configure a <b>statefile</b> especially if you do not configure replication.</dd> 
<dt><b>pidfile</b></dt> 
<dd>is the full path of the file <i>grossd</i>(8) writes its pid into. You can set parameter `check', if you want to keep <i>grossd</i>(8) from starting should pidfile already exist.</dd>
</dl> <h2>Query constraints</h2>
<dl> 
<dt><b>grey_delay</b></dt> 
<dd>is the time in seconds new triplets are kept on the greylist. Default is 180.</dd> 
<dt><b>query_timelimit</b></dt> 
<dd>is the query timeout in milliseconds. You may have to adjust this if you exceed millions of queries a day.</dd> 
<dt><b>pool_maxthreads</b></dt> 
<dd>is the maximum threadcount per pool. You may have to raise the limit from the default if you get more than 100 queries per second and/or have slow DNS servers. The rule of thumb is to decide how many queries you want <i>grossd</i>(8) to be able to handle per second, and multiply that with <b>query_timelimit</b> (in seconds, of course). It defaults to 100.</dd>
</dl> <h3>Configuring server responses</h3>
<dl> 
<dt><b>block_threshold</b></dt> 
<dd>is the threshold after which <i>grossd</i>(8) sends a permanent error to the client. Every check that considers `smtp-client-ip' as suspicious returns a value (check weight). When sum of these values gets equivalent or greater than <b>block_threshold</b> <i>grossd</i>(8) sends a STATUS_BLOCK response. Default is 0 which disables this functionality.</dd> 
<dt><b>block_reason</b></dt> 
<dd>is the reason given when client is too suspicious, see <b>block_threshold</b>. Default is “Bad reputation”.</dd> 
<dt><b>grey_threshold</b></dt> 
<dd>is analogous to <b>block_threshold</b>, except at the threshold <i>grossd</i>(8) sends a STATUS_GREY response. Default is 1. If set to 0 <i>grossd</i>(8) will greylist by default. This makes it possible to combine a traditional greylister and rbl checks.</dd> 
<dt><b>grey_reason</b></dt> 
<dd>is the reason given when client is suspicious enough to be greylisted, see <b>grey_threshold</b>. Default is “Please try again later.”.</dd>
</dl> <h3>Logging options</h3>
<dl> 
<dt><b>log_method</b></dt> 
<dd>is used to choose the logging method. Currently the only implemented method is `syslog', which is the default.</dd> 
<dt><b>log_level</b></dt> 
<dd>sets the logging verbosity. Possible values in the order of increasing verbosity are `error', `warning', `notice', `info' and `debug'. <b>log_level</b> defaults to `info'.</dd> 
<dt><b>syslog_facility</b></dt> 
<dd>is the facility syslog sends log messages with. It defaults to `mail'.</dd> 
<dt><b>stat_type</b></dt> 
<dd>is the name of the requested statistic. It is of multivalued type. The valid options are:</dd>
</dl> <dl> 
<dt>`full'</dt> 
<dd>log all possible statistics,</dd> 
<dt>`none'</dt> 
<dd>no statistics logging,</dd> 
<dt>`status'</dt> 
<dd>basic set of statistics,</dd> 
<dt>`since_startup'</dt> 
<dd>basic set since the startup and</dd> 
<dt>`delay'</dt> 
<dd>log processing delay statistics.</dd>
</dl> 
<p>Default is `none'. Setting both `none' and `full' is undefined.</p>
<dl> 
<dt><b>stat_interval</b></dt> 
<dd>is the number of seconds between status log entries. Default is 3600.</dd>
</dl> <h3>Configuring checks</h3>
<dl> 
<dt><b>check</b></dt> 
<dd>is a multivalued option, that is, you can configure multiple checks by setting <b>check</b> option multiple times. Currently implemented checks are `dnsbl', `dnswl', `rhsbl' and `blocker'. Refer to sections describing the checks below. If you don't configure any checks <i>grossd</i>(8) will act as a traditional greylisting server.</dd> 
<dt><b>dnsbl</b></dt> 
<dd>is a DNS domain name of the dnsbl that `dnsbl' <b>check</b> will query. There are no defaults, but the default configuration file lists a few as an example. If you have any locally administered block lists then you should be aware that <i>grossd</i>(8) makes all queries as fully qualified. You may assign different weights for the dnsbls, default weight is 1. Refer to <b>grey_threshold</b> and <b>block_threshold</b> about the weights. <b>dnsbl</b> is a multivalued option.</dd> 
<dt><b>dnswl</b></dt> 
<dd>is analogous to <b>dnsbl</b>. Remember that <b>dnswl</b> is a <i>definitive</i> check, that is <i>grossd</i>(8) waits for the check to complete before deciding how to respond. This may cause unwanted latency, although you can adjust the maximum latency by <b>query_timelimit</b> option. <b>dnswl</b> is highly recommended if you use <i>grossd</i>(8) as a traditional greylister. This is a multivalued option.</dd> 
<dt><b>rhsbl</b></dt> 
<dd>is analogous to <b>dnsbl</b>, but the check is made with the right hand side of the sender address (the email domain) instead of the IP address. This is a multivalued option.</dd> 
<dt><b>blocker_host</b></dt> 
<dd>is the host name of the Sophos blocker server. This is used only if <b>check</b> = `blocker' is set.</dd> 
<dt><b>blocker_port</b></dt> 
<dd>is the TCP port of the Sophos blocker service. Default is 4466.</dd> 
<dt><b>blocker_weight</b></dt> 
<dd>is the weight of the blocker check. See description of <b>grey_threshold</b> and <b>block_threshold</b> regarding the weights.</dd>
</dl> <h3>Sun Java System Messaging Server specific options</h3>
<p>You may configure the responses <i>grossd</i>(8) sends over to grosscheck library.</p>
<dl> 
<dt><b>sjsms_response_grey</b></dt> 
<dd>is the mapping result template <i>grossd</i>(8) uses for a STATUS_GREY result. Default is `$X4.4.3|$N%reason%', where `%reason%' is the template for the reason string.</dd> 
<dt><b>sjsms_response_match</b></dt> 
<dd>is the mapping result template <i>grossd</i>(8) uses for a STATUS_MATCH result. Default is `$Y'.</dd> 
<dt><b>sjsms_response_trust</b></dt> 
<dd>is the mapping result template <i>grossd</i>(8) uses for a STATUS_TRUST result. Default is `$Y'.</dd> 
<dt><b>sjsms_response_block</b></dt> 
<dd>is the mapping result template <i>grossd</i>(8) uses for a STATUS_BLOCK result. Default is `$N%reason%', where `%reason%' is the template for the reason string.</dd>
</dl> <h3>Postfix specific options</h3>
<dl> 
<dt><b>postfix_response_grey</b></dt> 
<dd>is the response template <i>grossd</i>(8) uses for a STATUS_GREY result. Default is `action=defer_if_permit %reason%', where `%reason' is the template for the reason string.</dd> 
<dt><b>postfix_response_block</b></dt> 
<dd>is the response template <i>grossd</i>(8) uses for a STATUS_BLOCK result. Default is `action=reject %reason%', where `%reason' is the template for the reason string.</dd>
</dl> <h2>MTA CONFIGURATION</h2> <h3>Sun Java System Messaging Server</h3>
<p>You have to add a mapping entry to set <b>SJSMS</b> to query <i>grossd</i>(8). It's also a good idea to exclude postmaster and abuse addresses before querying <i>grossd</i>(8).</p>
<p>Here is an example:</p>
<p> <br/> ORIG_MAIL_ACCESS</p>
<p> <br/> ! allow all DSNs and MDNs <br/> TCP|*|*|*|*|*|*|tcp_local||*|* $Y$E <br/> ! allow all incoming mail to postmaster and abuse <br/> TCP|*|*|*|*|*|*|tcp_local|*|*|postmaster@* $Y$E <br/> TCP|*|*|*|*|*|*|tcp_local|*|*|abuse@* $Y$E <br/> ! use gross to check all triplets (client_ip,sender,recipient) <br/> TCP|*|*|*|*|SMTP/*|*|tcp_local|*|*|* $[/usr/lib/aarch64-linux-gnu/grosscheck.so,grosscheck,10.10.13.1,10.10.13.2,5525,$2,$=$8$_,$=$6$_,$=$4$_]</p>
<p>Mapping call parameters are as follows:</p> <dl> 
<dt>1. full path of the <i>grosscheck.so</i></dt> 
 
<dt>2. function name to call (always <i>grosscheck</i>)</dt> 
 
<dt>3. first server's IP address,</dt> 
 
<dt>4. second server's IP address,</dt> 
 
<dt>5. UDP port for server connections,</dt> 
 
<dt>6. SMTP client's IP address,</dt> 
 
<dt>7. envelope sender's email address,</dt> 
 
<dt>8. envelope recipient's email address,</dt> 
 
<dt>9. HELO/EHLO string.</dt> 

</dl> <h3>Postfix</h3>
<p>Grossd implements native Postfix policy delegation protocol. Just specify grossd server address at the `smtpd_recipient_restrictions' in the main configuration file</p>
<p>main.cf :</p>
<p> <br/> /etc/postfix/main.cf: <br/> smtpd_recipient_restrictions = <br/> ... <br/> reject_unauth_destination <br/> check_policy_service inet:host:port <br/> ...</p>
<p>Refer to Postfix documentation at &lt;http://www.postfix.org&gt; for specifics.</p> <h3>Exim</h3>
<p>Exim can be configured to query <i>grossd</i>(8) via Postfix policy delegation protocol.</p>
<p>Main section:</p>
<p> <br/> GROSS_QUERY = sender=$sender_address\\n\\ <br/> recipient=$local_part@$domain\\n\\ <br/> client_address=$sender_host_address\\n\\ <br/> grossd_mode=single\\n\\n</p>
<p>Acl section:</p>
<p> <br/> # gross <br/> warn <br/> set acl_c0 = ${readsocket{inet:127.0.0.1:5525}{GROSS_QUERY}}</p>
<p> <br/> defer <br/> message = Please try again later. <br/> condition = ${if match {$acl_c0}{action=defer_if_permit}}</p>
<p> <br/> deny <br/> message = ${if match {$acl_c0}{action=reject (.*)}{$1}\\ <br/> {Rejected by Gross.}} <br/> condition = ${if match {$acl_c0}{action=reject}}</p> <h3>Sendmail</h3>
<p>Sendmail can query grossd via milter protocol. Insert this in sendmail.mc and configure <b>milter_listen</b> accordingly:</p>
<p> <br/> INPUT_MAIL_FILTER(`Gross', `S=inet:5523@localhost, T=R:20s')</p>
<p>You can check if your version of Sendmail has Milter support compiled in by issuing the following command:</p>
<p> <br/> sendmail -bt -d0.1</p> <h2>SEE ALSO</h2>
<p><i>grossd</i>(8)</p>
<p>Gross project site: &lt;https://codeberg.org/bizdelnick/gross&gt;</p>
<p>Bloom filters: &lt;http://en.wikipedia.org/wiki/Bloom_filter&gt;</p> <h2>AUTHORS</h2>
<p>Eino Tuominen and Antti Siira</p>
