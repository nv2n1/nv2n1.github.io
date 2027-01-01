---
title: "send-ihave(8)"
name: "send-ihave"
section: "8"
letter: "s"
url: "/docs/linux/man/8-send-ihave/"
description: "send-uucp – Send Usenet articles via UUCP"
---

<p>send-uucp – Send Usenet articles via UUCP</p> <h2>SYNOPSIS</h2>
<pre><code>send-uucp [site ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>send-uucp</b> program processes batch files written by <a href="/docs/linux/man/8-innd/">innd</a>(8) to send Usenet articles to UUCP sites. It reads a configuration file to control how it behaves with various sites. Normally, it is run periodically out of cron to put together batches and send them to remote UUCP sites.</p>
<p>It makes it possible to reduce bandwidth usage and to send news to remote UUCP sites which cannot receive a real-time feed (for instance if they are over dial-up connections).</p> <h2>OPTIONS</h2>
<p>Any arguments provided to the program are interpreted as a list of sites specified in <i>send-uucp.cf</i> for which batches should be generated. If no arguments are supplied, then batches will be generated for all sites listed in that configuration file.</p> <h2>CONFIGURATION</h2>
<p>The sites to which articles are to be sent must be configured in the configuration file <i>send-uucp.cf</i> in <i>pathetc</i> as set in <i>inn.conf</i>. Each site is specified with a line of the form:</p>

<pre>    site[:host[:funnel]] [compressor [maxsize [batchtime]]]
</pre>
<dl> 
<dt><i>site</i></dt> 
<dd>The news site name being configured. This must match a site name from <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</dd> 
<dt><i>host</i></dt> 
<dd>The UUCP host name to which batches should be sent for this site. If omitted, the news site name will be used as the UUCP host name.</dd> 
<dt><i>funnel</i></dt> 
<dd>In the case of a site configured as a funnel, <b>send-uucp</b> needs to flush the channel (or exploder) being used as the target of the funnel instead of flushing the site. This is the way to tell <b>send-uucp</b> the name of the channel or exploder to flush for this site. If not specified, default to flushing the site.</dd> 
<dt><i>compressor</i></dt> 
<dd>The compression method to use for batches. This should be one of &quot;bzip2&quot;, &quot;compress&quot;, &quot;gzip&quot; or &quot;none&quot;. Arguments for the compression command may be specified by using &quot;_&quot; instead of spaces. For example, &quot;gzip_-9&quot;. The default value is &quot;gzip&quot;.</dd> 
<dt><i>maxsize</i></dt> 
<dd>The maximum size in bytes of a single batch <i>before</i> compression. The default value is &quot;500000&quot; bytes.</dd> 
<dt><i>batchtime</i></dt> 
<dd>A comma separated list of hours during which batches should be generated for a given site. When <b>send-uucp</b> runs, a site will only be processed if the current hour matches one of the hours in <i>batchtime</i>. The default is no limitation on when to generate batches.</dd>
</dl>
<p>Fields are separated by spaces and only the site name needs to be specified, with defaults being used for unspecified values. If the first character on a line is a hash sign (&quot;#&quot;) then the rest of the line is ignored.</p> <h2>EXAMPLE</h2>
<p>Here is an example for the <i>send-uucp.cf</i> configuration file:</p>

<pre>    zoetermeer      gzip            1048576         5,18,22
    hoofddorp       gzip            1048576         5,18,22
    pa3ebv          gzip            1048576         5,18,22
    drinkel         bzip2           1048576         5,6,18,20,22,0,2
    manhole         compress        1048576         5,18,22
    owl             compress        1048576
    able
    pern::MYFUNNEL!
</pre>
<p>This defines eight UUCP sites. The first three and the last two use &quot;gzip&quot; compression, the fourth site (&quot;drinkel&quot;) uses &quot;bzip2&quot; and the remaining sites (&quot;manhole&quot; and &quot;owl&quot;) use &quot;compress&quot;. The first six use a batch size of 1 MB, and the two last sites (&quot;able&quot; and &quot;pern&quot;) use the default of 500,000 bytes. The &quot;zoetermeer&quot;, &quot;hoofddorp&quot;, &quot;pa3ebv&quot;, and &quot;manhole&quot; sites will only have batches generated for them during the hours of 05:00, 18:00, and 22:00, and the &quot;drinkel&quot; site will only have batches generated during those hours and 06:00, 20:00, 00:00, and 02:00. There are no restrictions on when batches will be generated for &quot;owl&quot;, &quot;able&quot; and &quot;pern&quot;.</p>
<p>The &quot;pern&quot; site is configured as a funnel into &quot;MYFUNNEL!&quot;. <b>send-uucp</b> will issue &quot;ctlinnd flush MYFUNNEL!&quot; instead of &quot;ctlinnd flush pern&quot;.</p>
<p>As for the <i>newsfeeds</i> file, the usual flags used for a UUCP feed are &quot;Tf,Wnb&quot;. Here is a typical entry for &quot;zoetermeer&quot;, where the batching is kept between 4 KB and 1 KB:</p>

<pre>    zoetermeer\
        :*,!junk,!control,!control.*/!foo\
        :Tf,Wnb,B4096/1024:
</pre> <h2>SETTING UP UUCP FEEDS</h2>
<p>Here are the steps to follow to set up a UUCP feed over SSH between two news servers, using the UUCP implementation available in Debian as the &quot;uucp&quot; package. The mechanisms described below should be transposed if you use another UUCP implementation. (And if you do, please inform the INN maintainers about how to set up a feed with another UUCP implementation, so that it can be added to this documentation.)</p>
<dl> 
<dt>1.</dt> 
<dd>First of all, make sure <b>rnews</b> is correctly installed setuid &quot;news&quot;, owned by group &quot;uucp&quot;, and mode &quot;4550&quot;. This will allow the UUCP subsystem to run <b>rnews</b> to process UUCP batches of news articles. The &quot;configure&quot; flag <b>--enable-uucp-rnews</b> takes care of it when installing INN. Otherwise, you'll have to manually change the permissions on <b>rnews</b>.</dd> 
<dt>2.</dt> 
<dd>Install the &quot;uucp&quot; package. It will notably provide <a href="/docs/linux/man/8-uucico/">uucico</a>(8) and <a href="/docs/linux/man/1-uux/">uux</a>(1).</dd> 
<dt>3.</dt> 
<dd>Configure in <i>/etc/uucp/Poll</i> the remote news servers to poll, and the hours during which they are to be polled. For instance, if you send to &quot;news.server.to.feed&quot; UUCP batches every 4 hours, you can use:  <pre>    schedule news.server.to.feed 00
    poll news.server.to.feed 00 04 08 12 16 20
    </pre> <p>If sending is hourly, just list all the hours.</p> </dd> 
<dt>4.</dt> 
<dd>Configure in <i>/etc/uucp/call</i> the credentials (usernames and passwords) to use when authenticating against remote news servers, one per line. For instance:  <pre>    news.server.to.feed login password
    </pre> </dd> 
<dt>5.</dt> 
<dd>Configure in <i>/etc/uucp/config</i> the UUCP name of the local news server. For instance:  <pre>    nodename my.news.server
    </pre> </dd> 
<dt>6.</dt> 
<dd>Check that <i>/etc/uucp/expire</i> fits your needs as for the number of days batches are retained as well as the configuration of daily reports. Default values are normally fine, though you may want to receive a daily report only if unusual things happen (and in that case, just set &quot;$important_only&quot; to &quot;1&quot;).</dd> 
<dt>7.</dt> 
<dd>Configure in <i>/etc/uucp/passwd</i> the credentials (usernames and passwords separated by a tabulation) remote news servers use when authenticating against the local news server, one per line. For instance:  <pre>    login&lt;TAB&gt;password
    </pre> </dd> 
<dt>8.</dt> 
<dd>Configure in <i>/etc/uucp/sys</i> how remote news servers connect to the local news server. A typical entry to set an SSH connection is the following one where <i>pathbin</i> should be changed to the real path to <b>rnews</b>:  <pre>    system news.server.to.feed
    call-login *
    call-password *
    commands &lt;pathbin&gt;/rnews
    time any
    chat &quot;&quot; \d\d\r\c ogin: \d\L word: \P
    chat-timeout 120
    protocol i
    port ssh.news.server.to.feed
    </pre> </dd> 
<dt>9.</dt> 
<dd>Configure in <i>/etc/uucp/port</i> how to connect to remote news servers. A typical entry to set an SSH connection using a private key is:  <pre>    port ssh.news.server.to.feed
    type pipe
    command /bin/ssh -a -x -q -i &lt;key&gt; -l uucp news.server.to.feed
    reliable true
    protocol etyig
    </pre> <p>where <i>key</i> is the path to the private key to use for the SSH connection, like for instance <i>/var/spool/uucp/.ssh/id_private_key</i>.</p> </dd> 
<dt>10.</dt> 
<dd>Make sure the administrators of remote news servers have added the public key related to <i>id_private_key</i> for connections to the &quot;uucp&quot; user of the remote news servers.</dd> 
<dt>11.</dt> 
<dd>Supposing the home directory of the &quot;uucp&quot; user is <i>/var/spool/uucp</i>, you need to configure the SSH keys in the <i>.ssh</i> subdirectory. First, add the public keys of all remote news servers in <i>authorized_keys</i>. A typical entry is the following one, which should be in 1 line (it is wrapped here for a proper display in man page):  <pre>    no-port-forwarding,no-X11-forwarding,no-agent-forwarding,
    command=&quot;/usr/sbin/uucico -l&quot;,from=&quot;news.server.to.feed&quot;
    ssh-rsa xxxyyyzzz uucp@news.server.to.feed
    </pre> <p>This ensures the SSH connection will not be used for another goal than exchanging UUCP batches.</p> </dd> 
<dt>12.</dt> 
<dd>Make sure <i>id_private_key</i> is correctly present, as set in <i>/etc/uucp/port</i>, and only readable by the &quot;uucp&quot; user.</dd> 
<dt>13.</dt> 
<dd>Manually run as the &quot;uucp&quot; user the command set in <i>/etc/uucp/port</i> so as to create the <i>known_hosts</i> file to make sure the SSH setting is fine.  <pre>   /bin/ssh -a -x -q -i &lt;key&gt; -l uucp news.server.to.feed
    </pre> </dd> 
<dt>14.</dt> 
<dd>Parameterize the feed to send to the remote servers. A typical entry in <i>newsfeeds</i> to generate batches in <i>pathoutgoing</i> is:  <pre>    news.server.to.feed/pathname:*:Tf,Wnb,B4096/1024:
    </pre> </dd> 
<dt>15.</dt> 
<dd>Set up the compression method, batch sizes and when to generate them in <i>send-uucp.cf</i> located in <i>pathetc</i>, as described earlier in this documentation.  <pre>    news.server.to.feed   bzip2      1048576   3,7,11,15,19,23
    </pre> </dd> 
<dt>16.</dt> 
<dd>Check that <b>send-uucp</b> is started hourly in crontab by the &quot;news&quot; user. For instance in <i>/etc/cron.d/inn2</i>:  <pre>    52 * * * * news &lt;pathbin&gt;/send-uucp
    </pre> <p>It can be useful to set up a different launch time than your remote servers. For instance, if you generate batches every hour at minute 52, a remote peer may do the same at minute 22. This way, you may exchange articles more frequently, depending on when each other connects.</p> </dd> 
<dt>17.</dt> 
<dd>Check that UUCP programs are automatically started in crontab (usually, <b>uudemon.hr</b> is called hourly in <i>/etc/cron.d/uucp</i> to poll remote news servers, and <b>uudemon.day</b> daily in <i>/etc/cron.daily/uucp</i>). <p>Like for <b>send-uucp</b>, adjust the launch time to maximize the number and the freshness of batches to exchanges.</p> </dd> 
<dt>18.</dt> 
<dd>Check the logs in <i>/var/log/uucp</i> to ensure everything works fine, both polling and sending. <p>You will see that <b>send-uucp</b> prepares <b>rnews</b> batches named like <i>D.0I8Y</i>, that are queued by <b>uux</b>. When <b>uucico</b> is afterwards started from cron to transfer these batches, <b>uucico</b> takes available batches from the remote sites at the same time. These received batches are then processed by <b>uuxqt</b> which calls <b>rnews</b> to inject them.</p> <p>That's all!</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/send-uucp</dt> 
<dd>The Perl script itself used to create news batches from the outgoing files.</dd> 
<dt><i>pathetc</i>/send-uucp.cf</dt> 
<dd>The configuration file which specifies a list of sites to be processed.</dd> 
<dt><i>pathlog</i>/send-uucp.log</dt> 
<dd>The log file used if the syslog facility is not available.</dd>
</dl> <h2>HISTORY</h2>
<p>This program was originally written by Edvard Tuinder &lt;ed@elm.net&gt; and then maintained and extended by Miquel van Smoorenburg &lt;miquels@cistron.nl&gt;. Marco d'Itri &lt;md@linux.it&gt; cleaned up the code for inclusion in INN. This manual page was originally written by Mark Brown &lt;broonie@sirena.org.uk&gt;, and the detailed procedure to set up a UUCP feed added by Julien Élie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), uucp(8).</p>
