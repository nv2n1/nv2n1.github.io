---
title: "inadyn(8)"
name: "inadyn"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inadyn/"
description: "inadyn – a client for open DNS servers."
---

<p>inadyn &#8211; a client for open DNS servers.</p>
<h2>Synopsis</h2>
<p><code>inadyn</code> [-h | --help] [-u | --username <i>username</i> ] [-p | &#8212; password <i>password</i> ] [-a | --alias[,hash] <i>alias,hash</i> [-a | --alias[,hash] <i>another_alias,the_other_hash </i> &nbsp;&#8230; ]] [--input_file <i>path/name</i> ] [--ip_server_name <i>server[:port] url</i> ] [--dyndns_server_name[:port] <i>server[:port]</i> ] [--dyndns_system <i>service</i> ] [--proxy_server[:port] <i>proxy[:port]</i> ] [--update_period <i>ms</i> ] [--update_period_sec <i>sec</i> ] [--forced_update_period <i>sec</i> ] [--log_file <i>path/name</i> ] [--background] [--verbose <i>level</i> ] [--iterations <i>iterations</i> ] [--syslog] ] [--change_persona <i>uid[:gid]</i> ]</p>
<h2>Description</h2>
<p><code>inadyn</code> is a client for `open&#8217; name servers. That is, it let the user have an Internet recognized name for his machine by transferring to him some control over a name server that he does not manage. Some of the services that are offered by those open name servers are free of charge, and work even when the client machine does not have a static IP. The name servers that are supported by <code>inayn</code> are: <a rel="nofollow" href="http://www.dyndns.org">http://www.dyndns.org</a> and <a rel="nofollow" href="http://freedns.afraid.org">http://freedns.afraid.org</a> Its basic operation is to periodically check whether the actual IP of the client machine is the same one that is recorded in the name server, and update the name server records when there is a mismatch.</p>
<h3>Options</h3>
<dl>
<dt><i>-h, --help</i></dt>
<dd>Print a summary of the options to <code>inadyn</code> and exit.</dd>
<dt><i>-u, --username</i></dt>
<dd>The username, if applicable. This might be referred to as hash.</dd>
<dt><i>-p, --password</i></dt>
<dd>The password, if applicable.</dd>
<dt><i>-a, --alias[,hash]</i></dt>
<dd>A host name alias. This option can appear multiple times, for each domain that has the same IP.</dd>
<dt><i>--input_file</i></dt>
<dd>The file name that contains inadyn command options exactly as specified in the command line syntax (adds to those already present in the cmd line). The default configuration file name is &#8216;/etc/inadyn.conf&#8217;. It is looked at automatically if <code>inadyn</code> is called without any command line options. The format is as expected for a **NIX config the hash character is used to comment entire lines. Spaces are ingored. The long options may be specified without &#8212; if placed at the beginning of the line.</dd>
<dt><i>--ip_server_name[:port] url</i></dt>
<dd>The client IP is detected by calling &#8216;url&#8217; from this &#8216;ip_server_name:port&#8217;. Defaults to checkip.dyndns.org:80 /.</dd>
<dt><i>--dyndns_server_name[:port]</i></dt>
<dd>The server that receives the update DNS requests. When no proxy is specified it is sufficient to set the dyndns_system so that the default servers will be taken. The option is useful for generic DynDNS services that support HTTP update.</dd>
<dt><i>--dyndns_server_url name</i></dt>
<dd>The update path inside the DynDNS server.</dd>
<dt><i>--dyndns_system</i></dt>
<dd>An optional DNS service. For <a rel="nofollow" href="http://www.dyndns.org">http://www.dyndns.org</a> the acceptable services are one of dyndns [at] dyndns.org, statdns [at] dyndns.org or custom [at] dyndns.org. There is only one acceptable service for <a rel="nofollow" href="http://freedns.afraid.org">http://freedns.afraid.org</a> , which is default [at] freedns.afraid.org. Other services are: default [at] zoneedit.com, custom [at] http_svr_basic_auth. The default service is dyndns [at] dyndns.org, which is believed to be used by most users, at least initially.</dd>
<dt><i>--proxy_server[:port]</i></dt>
<dd>An http proxy server name and port. The default is none.</dd>
<dt><i>--update_period</i></dt>
<dd>How often the IP is checked. This value denotes millisecond (There are 1000 milliseconds in one second). The default is about 1 minute. The maximum is 10 days.</dd>
<dt><i>--update_period_sec</i></dt>
<dd>How often the IP is checked. Here the value denotes seconds. The default is about 1 minute. The maximum value is 10 days.</dd>
<dt><i>--forced_update_period</i></dt>
<dd>How often the IP should be updated even if it is not changed. The time should be given in seconds.</dd>
<dt><i>--log_file</i></dt>
<dd>The name, including the full path, of a log file.</dd>
<dt><i>--background</i></dt>
<dd>run in background. Output is sent to the UNIX syslog facilities or to a log file, if one was specified.</dd>
<dt><i>--verbose</i></dt>
<dd>Set the debug level, which is an integer between 0 to 5.</dd>
<dt><i>--iterations</i></dt>
<dd>Set the number of DNS updates. The default is 0, which means infinity.</dd>
<dt><i>--syslog</i></dt>
<dd>Explicitly sending the output to a syslog like file, such as /var/log/messages.</dd>
<dt><i>--change_persona uid[:gid]</i></dt>
<dd>After init changes user ID and group ID to the provided ones. This allows dropping unneeded [root] privileges after startup. </dd>
<h2>Typical Usage</h2>
<h3></h3>
<p><a rel="nofollow" href="http://www.dyndns.org">http://www.dyndns.org</a></p>
<dl>
<dt><code>inadyn</code></dt>
<dd>&nbsp;-u username -p password -a my.registered.name</dd>
<dt><code>inadyn</code></dt>
<dd>--username test --password test --update_period 60000 --alias test.homeip.net --alias my.second.domain</dd>
<dt><code>inadyn</code></dt>
<dd>--background -u test -p test --update_period 60000 --alias inarcis.homeip.net --alias my.second.domain --log_file inadyn_srv.log</dd></dl>
<h3></h3>
<p><a rel="nofollow" href="http://freedns.afraid.org">http://freedns.afraid.org</a></p>
<dl>
<dt><code>inadyn</code></dt>
<dd>--dyndns_service default [at] freedns.afraid.org -a my.registrated.name,hash_from_freedns</dd>
<dt><code>inadyn</code></dt>
<dd>--update_period 60000 --alias test.homeip.net,hash_for_host1 -a my.second.domain,hash2 --dyndns_system default [at] freedns.afraid.org</dd></dl>
<p> The &#8216;hash&#8217; should be extracted from the grab url batch file that can be downloaded from the site. A single hashed (base64 encoded) string is preferred upon a username and password pair, apparently to reduce the computational resources that is required on their side. Unfortunately the hash can not be computed by inadyn because it requires the index to the username record in the freedns database, which is not known. The simplest solution seems to be a copy&amp;paste action from the grab url batch file offered on their website. When the batch file looks is like </p>
<p> graburl <a rel="nofollow" href="http://freedns.afraid.org/dynamic/update.php?YUGIUGSEIUFGOUIHEOIFEOIHJFEIO=">http://freedns.afraid.org/dynamic/update.php?YUGIUGSEIUFGOUIHEOIFEOIHJFEIO=</a> </p>
<p> the hash string, which is what the user should copy and paste, is the string that begins right after the &#8216;?&#8217; character and ends with the end of line. This string shell be used as the username in inadyn command. When the user has several names then each name should be followed with that name hash string.</p>
<h2>Output</h2>
<p><code>inadyn</code> prints a message when the IP is updated. If no update is needed then by default it prints a single &#8216;.&#8217; character, unless --verbose is set to 0. Therefore, unless --verbose is set to 0, the log file will contains lot of dots. When the connection goes down it could be that <code>inadyn</code> will print some error messages. Those are harmless and should be followed by &#8216;OK&#8217; messages after the connection is back up.</p>
<h2>Signals</h2>
<p>Any of the SIG_HUP, SIG_INT, SIG_QUIT will cause inadyn to terminate gracefully.</p>
<h2>See Also</h2>
<h3>Other manual pages</h3>
<p>The syntax of the optional configuration file is given by <code>inadyn.conf(5).</code></p>
<h3>Internet resources</h3>
<p><code>Inadyn</code> &#8216;s home page is <a rel="nofollow" href="http://inadyn.ina-tech.net.">http://inadyn.ina-tech.net.</a></p>
<h2>Author</h2>
<p><code>inadyn</code> was written by Narcis Ilisei, &lt;inarcis2002 [at] hotpop.com&gt;. </p>
<p> This manual page was written by Shaul Karl, &lt;shaul [at] debian.org&gt;, for the <code>Debian GNU/Linux</code> system, based on the readme.html file that is found in the source.</p>
</dl>