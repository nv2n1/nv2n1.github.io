---
title: "actsyncd(8)"
name: "actsyncd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-actsyncd/"
description: "actsync, actsyncd – Synchronize newsgroups"
---

<p>actsync, actsyncd – Synchronize newsgroups</p> <h2>SYNOPSIS</h2>
<p>actsync [-AkmT] [-b hostid] [-d hostid] [-g max] [-i ignore-file] [-I hostid] [-l hostid] [-n name] [-o format] [-p min-unchanged] [-q hostid] [-s size] [-t hostid] [-v verbosity] [-w seconds] [-z seconds] [host] host</p><p>actsyncd config [debug-level [debug-format]]</p><h2>IN A NUTSHELL</h2>
<p>These programs permit keeping the list of newsgroups carried by your news server synchronized with an external source.</p>
<p>For instance, you can decide to carry the same newsgroups as another news server or as listed in a file from an external FTP or web site, and then synchronize with the chosen source on a daily basis by running <b>actsyncd</b> in a cron job.</p>
<p>If you only want a subset of newsgroups from that source, it can be parameterized in the <i>actsync.ign</i> configuration file in the <i>pathetc</i> directory.</p>
<p>INN comes with a default configuration for fetching the list of newsgroups from &quot;downloads.isc.org&quot; (also known as &quot;ftp.isc.org&quot;). You can read about the policies used for maintaining that <i>active</i> file at &lt;https://downloads.isc.org/pub/usenet/CONFIG/README&gt;. Just make sure <i>actsync.cfg</i> (the configuration file) and <i>actsync.ign</i> (the synchronization rules) suit your needs, and run:</p>

<pre>    actsyncd &lt;pathetc&gt;/actsync.cfg
</pre>
<p>You'll find more detailed examples of use below in this manual page.</p> <h2>DESCRIPTION</h2>
<p><b>actsync</b> permits one to synchronize, compare, or merge two <i>active</i> files. With this utility one may add, change, or remove newsgroups on the local news server to make it similar to the list of the newsgroups found on another system or file. The synchronization need not be exact. Local differences in newsgroup lists may be maintained and preserved. Certain newsgroup errors may be detected and optionally corrected.</p>
<p>There are several reasons to run <b>actsync</b> (or <b>actsyncd</b>) on a periodic basis. Among the reasons are:</p>
<ul> <li>A control message to add, change or remove a newsgroup may fail to reach your site.</li> <li>Your <i>control.ctl</i> file may be out of date or incomplete.</li> <li>News articles for a new newsgroup may arrive ahead (sometimes days ahead) of the control message.</li> <li>Control messages may be forged, thus bypassing the restrictions found in <i>control.ctl</i> unless you set up PGP authentication (and even then, not all hierarchies use PGP authentication).</li> <li>Your <i>active</i> file may have been trashed.</li>
</ul>
<p>If either <i>host</i> argument begins with &quot;.&quot; or &quot;/&quot;, it is assumed to be the name of a file containing information in the <a href="/docs/linux/man/5-active/">active</a>(5) format. Newsgroup information from a file may be treated as if it was obtained from a host. In this manual page, the <i>host</i> arguments on the command line are called hosts, even though they may be file names.</p>
<p>If a host argument does not begin with &quot;.&quot; or &quot;/&quot;, it is assumed to be a hostname or Internet address. In this case, <b>actsync</b> will attempt to use the NNTP protocol to obtain a copy of the specified system's <i>active</i> file. If the host argument contains &quot;:&quot;, the right side will be considered the port to connect to on the remote system. If no port number is specified, <b>actsync</b> will connect to port &quot;119&quot;.</p>
<p>Regardless how the <i>active</i> file information is obtained, the actions of <b>actsync</b> remain the same.</p>
<p>The first host specified is taken to be the local host, the one where any changes would be made. The second host specified is the remote host that is being synchronized with. If only one host is specified, it is assumed to be the remote host to synchronize with, and the local host is assumed to be the default local NNTP server as specified by the NNTPSERVER environment variable or by the <i>server</i> value found in <i>inn.conf</i>.</p>
<p>If either host is specified as &quot;-&quot;, the default server will be used for that host, determined as described above.</p>
<p>The newsgroup synchronization, by default, involves all newsgroups found on both hosts. One may also synchronize a subset of newsgroups by directing <b>actsync</b> to ignore certain newsgroups from both systems. Only newsgroups with valid names will be synchronized. To be valid, a newsgroup name must consist only of alphanumeric characters, &quot;.&quot;, &quot;+&quot;, &quot;-&quot;, and &quot;_&quot;. One may not have two &quot;.&quot; characters in a row. The first character must be alphanumeric, as must any character following &quot;.&quot;. The name may not end in a &quot;.&quot; character.</p>
<p>The <b>actsyncd</b> daemon provides a convenient interface to configure and run <b>actsync</b>. If a host is not initially reachable, the daemon will retry up to 9 additional times, waiting 6 minutes before each retry. This daemon runs in the foreground, sending output to standard output and standard error. <b>actsyncd</b> runs the <a href="/docs/linux/man/1-getlist/">getlist</a>(1) utility to obtain a copy of a remote system's <i>active</i> file via its NNTP server, or runs an FTP or web client program (<b>wget</b> or <b>ncftpget</b> if installed and found at configure time, or the <a href="/docs/linux/man/1-simpleftp/">simpleftp</a>(1) program shipped with INN) to fetch a list of newsgroups from an external archive (such as &lt;https://downloads.isc.org/pub/usenet/CONFIG/active&gt;; see more about this below). It then uses <a href="/docs/linux/man/8-mod-active/">mod-active</a>(8) to update the <i>active</i> file if there are commands for <b>ctlinnd</b> in its output.</p>
<p>The configuration filename for the daemon is given as a command line argument, usually <i>actsync.cfg</i> in <i>pathetc</i>. This file can contain the following options:</p>

<pre>    host=&lt;host&gt;
    path=&lt;path-to-active&gt;
    protocol=&lt;protocol&gt;
    flags=&lt;actsync-options&gt;
    ignore_file=&lt;ignore-file&gt;
</pre>
<p>The &quot;host=&quot;, &quot;flags=&quot;, and &quot;ignore_file=&quot; lines are mandatory. Each keyword must start at the beginning of the line, and there may be no whitespace before the &quot;=&quot; character. Blank lines are ignored, as are comment lines that start with &quot;#&quot;. Any other lines may produce undefined results.</p>
<p>The &lt;host&gt; setting refers to the second (remote) <i>host</i> parameter to <b>actsync</b>. If &lt;path-to-active&gt; is not provided, &lt;protocol&gt; is considered to be &quot;nntp&quot;, and &lt;host&gt; is accessed as a remote NNTP server. If &lt;path-to-active&gt; is provided, &lt;host&gt; is accessed as an FTP or web server depending on the value of &lt;protocol&gt; (&quot;ftp&quot;, &quot;http&quot; or &quot;https&quot;, defaulting to &quot;ftp&quot; when unset), retrieving the <i>active</i> file at the &lt;path-to-active&gt; absolute path. If the filename ends in &quot;.bz2&quot;, &quot;.gz&quot; or &quot;.Z&quot;, it will be automatically uncompressed after retrieval. &lt;actsync-options&gt; contains any other flags that you wish to pass to <b>actsync</b>. &lt;ignore-file&gt; names the ignore file used by <b>actsync</b> (the <b>-i</b> option).</p>
<p>Note that one should not include <b>-i</b> or <b>-o</b> options in the &quot;flags=&quot; line; they are automatically taken care of by <b>actsyncd</b>.</p>
<p>One may produce a trial <b>actsyncd</b> run without changing anything on the server by supplying the <i>debug-level</i> argument:</p>

<pre>    actsyncd &lt;pathetc&gt;/actsync.cfg 2
</pre>
<p>The <i>debug-level</i> causes <b>actsyncd</b> to run <b>actsync</b> with a <b>-v</b> <i>debug-level</i> flag (overriding any <b>-v</b> flag on the &quot;flags=&quot; line), not make any changes to the <i>active</i> file, write a new <i>active</i> file to standard output, and write debug messages to standard error. Note that using <i>debug-level</i> is only supported when synchronizing with another news server, not with FTP or HTTP(S).</p>
<p>If the <i>debug-format</i> argument is also given to <b>actsyncd</b>, the data written to standard output will be in &quot;-o <i>debug-format</i>&quot; instead of in &quot;-o a1&quot; format.</p>
<p>INN comes with default values of &quot;downloads.isc.org&quot; for &lt;host&gt; and &quot;/pub/usenet/CONFIG/active.gz&quot; for &lt;path-to-active&gt;:</p>

<pre>    host=downloads.isc.org
    path=/pub/usenet/CONFIG/active.gz
    protocol=https
    flags=-v 0 -p 80
    ignore_file=actsync.ign
</pre>
<p>You can read about the policies used for maintaining that <i>active</i> file at &lt;https://downloads.isc.org/pub/usenet/CONFIG/README&gt;. Consider synchronizing from this file on a daily basis by using a cron job.</p> <h2>OPTIONS</h2>
<p><b>actsync</b> takes the following options.</p>
<p>In all of the following options, the <i>hostid</i> parameter takes one of the following values:</p>

<pre>    0    neither server
    1    local default server
    2    remote server
    12   both servers
    21   both servers
</pre>
<p>In other words, &quot;1&quot; refers to the local host (the first <i>host</i> argument on the <b>actsync</b> command line) and &quot;2&quot; refers to the remote host (the second <i>host</i> argument, or the only one if only one is given).</p>
<dl> 
<dt><b>-A</b></dt> 
<dd><b>actsync</b> tries to authenticate using the username and password information in <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5) before issuing the LIST command.</dd> 
<dt><b>-b</b> <i>hostid</i></dt> 
<dd>This flag causes <b>actsync</b> to ignore for synchronization purposes newsgroups with &quot;bork.bork.bork&quot;-style names (newsgroups whose last 3 components are identical). For example, the following newsgroups have bork-style names:  <pre>    alt.helms.dork.dork.dork
    alt.auto.accident.sue.sue.sue
    alt.election.vote.vote.vote
    </pre> <p>The default is &quot;-b 0&quot;; no newsgroups are ignored because of bork-style names.</p> </dd> 
<dt><b>-d</b> <i>hostid</i></dt> 
<dd>This flag causes <b>actsync</b> to ignore newsgroups that have all numeric path components. For example, the following newsgroups have numeric path components:  <pre>    alt.prime.chongo.23209
    391581.times.2.to_the.216193.power.-1
    99.bottles.of.treacle.on.the.wall
    linfield.class.envio_bio.101.d
    </pre> <p>The newsgroups directory of a newsgroup with a all numeric component could conflict with an article from another group if stored using the tradspool storage method; see <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5). For example, the directory for the first newsgroup listed above is the same path as article number 23209 from the newsgroup:</p>  <pre>    alt.prime.chongo
    </pre> <p>The default is &quot;-d 0&quot;; all numeric newsgroups from both hosts will be processed.</p> </dd> 
<dt><b>-g</b> <i>max</i></dt> 
<dd>Ignore any newsgroup with more than <i>max</i> levels. For example, &quot;-g 6&quot; would ignore:  <pre>    alt.feinstien.votes.to.trash.freedom.of.speech
    alt.senator.exon.enemy.of.the.internet
    alt.crypto.export.laws.dumb.dumb.dumb
    </pre> <p>but would not ignore:</p>  <pre>    alt.feinstien.acts.like.a.republican
    alt.exon.amendment
    alt.crypto.export.laws
    </pre> <p>If <i>max</i> is &quot;0&quot;, then the max level feature is disabled.</p> <p>By default, the max level feature is disabled.</p> </dd> 
<dt><b>-i</b> <i>ignore-file</i></dt> 
<dd>The <i>ignore-file</i>, usually <i>actsync.ign</i> in <i>pathetc</i>, allows one to have a fine degree of control over which newsgroups are ignored. It contains a set of rules that specifies which newsgroups will be checked and which will be ignored. <p>By default, these rules apply to both hosts. This can be modified by using the <b>-I</b> flag.</p> <p>Blank lines and text after a &quot;#&quot; are considered comments and are ignored.</p> <p>Rule lines consist of tokens separated by whitespace. Rule lines may be one of two forms:</p>  <pre>    c &lt;newsgroup&gt; [&lt;type&gt; ...]
    i &lt;newsgroup&gt; [&lt;type&gt; ...]
    </pre> <p>If the rule begins with a &quot;c&quot;, the rule requests certain newsgroups to be checked. If the rule begins with an &quot;i&quot;, the rule requests certain newsgroups to be ignored. The &lt;newsgroup&gt; field may be a specific newsgroup, or a <i>uwildmat</i> pattern.</p> <p>If one or more &lt;type&gt;s are specified, then the rule applies to the newsgroup only if it is of the specified type. Types refer to the 4th field of the <i>active</i> file; that is, a type may be one of:</p>  <pre>    y
    n
    m
    j
    x
    =group.name
    </pre> <p>Unlike <i>active</i> files, the &quot;group.name&quot; in an alias type may be a newsgroup name or a <i>uwildmat</i> pattern. Also, &quot;=&quot; is equivalent to &quot;=*&quot;.</p> <p>On each rule line, no pattern type may be repeated. For example, one may not have more than one type that begins with &quot;=&quot;, per line. However, one may achieve an effect equivalent to using multiple &quot;=&quot; types by using multiple rule lines affecting the same newsgroup.</p> <p>By default, all newsgroups are candidates to be checked. If no <i>ignore-file</i> is specified, or if the ignore file contains no rule lines, all newsgroups will be checked. If an ignore file is used, each newsgroup in turn is checked against the ignore file. If multiple lines match a given newsgroup, the last line in the ignore file is used.</p> <p>For example, consider the following ignore file lines:</p>  <pre>    i *.general
    c *.general m
    i nsa.general
    </pre> <p>The newsgroups ba.general and mod.general would be synchronized if moderated and ignored if not moderated. The newsgroup nsa.general would be ignored regardless of moderation status. All newsgroups not matching *.general would be synchronized by default.</p> </dd> 
<dt><b>-I</b> <i>hostid</i></dt> 
<dd>This flag restricts which hosts are affected by the ignore file. This flag may be useful in conjunction with the <b>-m</b> flag. For example:  <pre>    actsync -i actsync.ign -I 2 -m host1 host2
    </pre> <p>will keep all newsgroups currently on <i>host1</i>. It will also only compare <i>host1</i> groups with non-ignored newsgroups from <i>host2</i>.</p> <p>The default is &quot;-I 12&quot;; newsgroups from both hosts are ignored per the file specified with <b>-i</b>.</p> </dd> 
<dt><b>-k</b></dt> 
<dd>By default, any newsgroup on the local host that has an invalid name will be considered for removal. This causes <b>actsync</b> simply ignore such newsgroups. This flag, used in combination with <b>-m</b>, will prevent any newsgroup from being scheduled for removal.</dd> 
<dt><b>-l</b> <i>hostid</i></dt> 
<dd>This flag causes problem newsgroups of type &quot;=&quot; to be considered as errors. Newsgroups of type &quot;=&quot; are newsgroups <i>active</i> entries that have a fourth field that begins with &quot;=&quot;; i.e., newsgroups that are aliased to other newsgroups. A problem newsgroup is one for which one of the following is true:</dd>
</dl> <ul> <li>Aliased to itself.</li> <li>In an alias chain that loops around to itself.</li> <li>In an alias chain longer than 16 groups.</li> <li>Aliased to a non-existent newsgroup.</li> <li>Aliased to a newsgroup that has an error of some kind.</li>
</ul> <p>However, a newsgroup that is equivalent to an ignored newsgroup is not a problem.</p>
<p>The default is &quot;-l 12&quot;: problem newsgroups from both hosts are marked as errors.</p> <dl> 
<dt><b>-m</b></dt> 
<dd>Merge newsgroups instead of sync. By default, if a newsgroup exists on the local host but not the remote, it will be scheduled to be removed. This flag disables this process, permitting newsgroups unique to the local host to be kept.</dd> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>Depending on <b>-o</b>, the <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) command may be used to create newsgroups as necessary. When this is done, the default creator name used is &quot;actsync&quot;. This flag changes the creator name to <i>name</i>.</dd> 
<dt><b>-o</b> <i>format</i></dt> 
<dd>Determine the output or action format of this utility. <i>format</i> may be one of:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format.</dd> 
<dt>a1</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format and output non-error ignored groups from the local host.</dd> 
<dt>ak</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format, but use the high and low (2nd and 3rd active fields) values from the remote host for any newsgroup being created.</dd> 
<dt>aK</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format, but use the high and low (2nd and 3rd active fields) values from the remote host for all newsgroups found on that host.</dd> 
<dt>a1k</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format, but use the high and low (2nd and 3rd active fields) values from the remote host for any newsgroup being created and output non-error ignored groups from the local host.</dd> 
<dt>a1K</dt> 
<dd>Output in <a href="/docs/linux/man/5-active/">active</a>(5) format, but use the high and low (2nd and 3rd active fields) values from the remote host for all newsgroups found on that host and output non-error ignored groups from the local host.</dd> 
<dt>ak1</dt> 
<dd>Same as &quot;a1k&quot;.</dd> 
<dt>aK1</dt> 
<dd>Same as &quot;a1K&quot;.</dd> 
<dt>c</dt> 
<dd>Output as commands to <b>ctlinnd</b>.</dd> 
<dt>x</dt> 
<dd>No output. Instead, directly run <b>ctlinnd</b> commands.</dd> 
<dt>xi</dt> 
<dd>No output. Instead, directly run <b>ctlinnd</b> commands in an interactive mode.</dd>
</dl> <p>The &quot;a&quot;, &quot;a1&quot;, &quot;ak&quot;, &quot;aK&quot;, &quot;a1k&quot;, &quot;a1K&quot;, &quot;ak1&quot;, and &quot;aK1&quot; style formats allow one to format new <i>active</i> file instead of producing <b>ctlinnd</b> commands. They use high and low values of &quot;0000000000&quot; and &quot;0000000001&quot; respectively for newsgroups that are created unless otherwise specified. The &quot;ak&quot; and &quot;aK&quot; variants change the high and low values (2nd and 3rd <i>active</i> fields). In the case of &quot;ak&quot;, newsgroups created take their high and low values from the remote host. In the case of &quot;aK&quot;, all newsgroups found on the remote host take their high and low values from it.</p>
<p>The &quot;c&quot; format produces <b>ctlinnd</b> commands. No actions are taken because <b>actsync</b> simply prints <b>ctlinnd</b> commands on standard output. This output format is useful to let you see how the local host will be affected by the sync (or merge) with the remote host.</p>
<p>The sync (or merge) may be accomplished directly by use of the &quot;x&quot; or &quot;xi&quot; format. With this format, <b>actsync</b> uses the execl(2) system call to directly execute <b>ctlinnd</b> commands. The output of such exec calls may be seen if the verbosity level is at least &quot;2&quot;.</p>
<p>The <b>actsync</b> utility will pause for 4 seconds before each command is executed if &quot;-o x&quot; is selected. See the <b>-z</b> flag below for discussion of this delay and how to customize it.</p>
<p>The &quot;xi&quot; format interactively prompts on standard output and reads directives on standard input. One may pick and choose changes using this format.</p>
<p>Care should be taken when producing <a href="/docs/linux/man/5-active/">active</a>(5) formatted output. One should check to be sure that <b>actsync</b> exited with a zero status prior to using such output. Also one should realize that such output will not contain lines ignored due to <b>-i</b> even if &quot;-p 100&quot; is used.</p>
<p>By default, &quot;-o c&quot; is assumed.</p> <dl> 
<dt><b>-p</b> <i>min-unchanged</i></dt> 
<dd>By default, the <b>actsync</b> utility has safeguards against performing massive changes. If fewer than <i>min-unchanged</i> percent of the non-ignored lines from the local host remain unchanged, no actions (output, execution, etc.) are performed and <b>actsync</b> exits with a non-zero exit status. The <i>min-unchanged</i> value may be a floating point value such as &quot;66.667&quot;. <p>A change is a local newsgroup line that was removed, added, changed, or found to be in error. Changing the 2nd or 3rd <i>active</i> fields via &quot;-o ak&quot; or &quot;-o aK&quot; are not considered changes by <b>-p</b>.</p> <p>To force <b>actsync</b> to accept any amount of change, use the &quot;-p 0&quot; option. To force <b>actsync</b> to reject any changes, use the &quot;-p 100&quot; option.</p> <p>Care should be taken when producing <a href="/docs/linux/man/5-active/">active</a>(5) formatted output. One should check to be sure that <b>actsync</b> exited with a zero status prior to using such output. Also one should realize that such output will not contain lines ignored due to <b>-i</b> even if &quot;-p 100&quot; is used.</p> <p>By default, 96% of the lines not ignored in the first <i>host</i> argument on the <b>actsync</b> command line must be unchanged. That is, by default, &quot;-p 96&quot; is assumed.</p> </dd> 
<dt><b>-q</b> <i>hostid</i></dt> 
<dd>By default, all newsgroup errors are reported on standard error. This flag quiets errors from the specified <i>hostid</i>.</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd>If <i>size</i> is greater than 0, then ignore newsgroups with names longer than <i>size</i> and ignore newsgroups aliased (by following &quot;=&quot; chains) to names longer than <i>size</i>. Length checking is performed on both the local and remote hosts. <p>By default, <i>size</i> is &quot;0&quot; and thus no length checking is performed.</p> </dd> 
<dt><b>-t</b> <i>hostid</i></dt> 
<dd>Ignore improper newsgroups consisting of only a top component from the specified <i>hostid</i>. The following newsgroups are considered proper newsgroups despite top only names and therefore are exempt from this flag:  <pre>    control
    general
    junk
    test
    to
    </pre> <p>For example, the following newsgroup names are improper because they only contain a top level component:</p>  <pre>    dole_for_pres
    dos
    microsoft
    windows95
    </pre> <p>The default is &quot;-t 2&quot;; that is, all improper top-level-only newsgroups from the remote host are ignored.</p> </dd> 
<dt><b>-T</b></dt> 
<dd>This flag causes newsgroups on the remote host in new hierarchies to be ignored. Normally a newsgroup which only exists on the remote host, chongo.was.here for example, is created on the local host. However, if this flag is given and the local host does not have any other newsgroups in the same hierarchy (chongo.* in this case), the newsgroup in question will be ignored and will not be created on the local host.</dd> 
<dt><b>-v</b> <i>verbosity</i></dt> 
<dd>By default, <b>actsync</b> is not verbose. This flag controls the verbosity level as follows:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No debug or status reports (default).</dd> 
<dt>1</dt> 
<dd>Print summary, but only if work was needed or done.</dd> 
<dt>2</dt> 
<dd>Print actions, exec output, and summary, but only if work was needed or done.</dd> 
<dt>3</dt> 
<dd>Print actions, exec output, and summary.</dd> 
<dt>4</dt> 
<dd>Full debug output.</dd>
</dl> 
<dl> 
<dt><b>-w</b> <i>seconds</i></dt> 
<dd>If &quot;-o x&quot; or &quot;-o xi&quot; is selected, <b>ctlinnd</b> will wait <i>seconds</i> seconds before timing out. The default value is &quot;-w 30&quot;.</dd> 
<dt><b>-z</b> <i>seconds</i></dt> 
<dd>If &quot;-o x&quot; is selected, <b>actsync</b> will pause for <i>seconds</i> seconds before each command is executed. This helps prevent <b>innd</b> from being busied-out if a large number of <b>ctlinnd</b> commands are needed. One can entirely disable this sleeping by using &quot;-z 0&quot;. <p>By default, <b>actsync</b> will pause for &quot;4&quot; seconds before each command is executed if &quot;-o x&quot; is selected.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Determine the difference (but don't change anything) between your newsgroup set and the one of another news server:</p>

<pre>    actsync news.server.com
</pre>
<p>Same as above, with full debug and progress reports:</p>

<pre>    actsync -v 4 news.server.com
</pre>
<p>Force a site to have the same newsgroups as some other site:</p>

<pre>    actsync -o x master
</pre>
<p>This may be useful to sync a slave site to its master, or to sync internal site to a gateway.</p>
<p>Compare your site with news.server.com, disregarding local groups and certain local differences with it. Produce a report if any differences were encountered:</p>

<pre>    actsync -v 2 -i actsync.ign news.server.com
</pre>
<p>where <i>actsync.ign</i> contains:</p>

<pre>    # Don't compare to.* groups as they will differ.
    #
    i       to.*
    # These are our local groups that nobody else
    # (should) carry.  So ignore them for the sake
    # of the compare.
    #
    i       nsa.*
    # These groups are local favorites, so keep them
    # even if news.server.com does not carry them.
    #
    i       ca.dump.bob.dorman
    i       ca.keep.bob.dorman
    i       alt.tv.dinosaurs.barney.die.die.die
    i       alt.tv.dinosaurs.barney.love.love.love
    i       alt.sounds.*    =alt.binaries.sounds.*
</pre>
<p>To interactively sync against news.server.com, using the same ignore file:</p>

<pre>    actsync -o xi -v 2 -i actsync.ign news.server.com
</pre>
<p>Based on newsgroups that you decided to keep, one could make changes to the <i>actsync.ign</i> file:</p>

<pre>    # Don't compare to.* groups as they will differ.
    #
    i       to.*
    # These are our local groups that nobody else
    # (should) carry.  So ignore them for the sake
    # of the compare.
    #
    i       nsa.*
    # These groups are local favorites, so keep them
    # even if news.server.com does not carry them.
    #
    i       ca.dump.bob.dorman
    i       alt.tv.dinosaurs.barney.die.die.die
    i       alt.sounds.*    =alt.binaries.sounds.*
    # Don't sync test groups, except for ones that are
    # moderated or that are under the gnu hierarchy.
    #
    i       *.test
    c       *.test m        # check moderated test groups
    c       gnu.*.test
    c       gnu.test        # just in case it ever exists
</pre>
<p>Automatic processing may be set up by using the following <i>actsync.cfg</i> file:</p>

<pre>    # Host to sync off of (host2).
    host=news.server.com
    # Location of the ignore file.
    ignore_file=&lt;pathetc in inn.conf&gt;/actsync.ign
    # actsync(8) flags
    #
    # Automatic execs, report if something was done,
    # otherwise don't say anything, don't report
    # news.server.com active file problems, just ignore
    # the affected entries.
    flags=-o x -v 2 -q 2
</pre>
<p>and then by running <b>actsyncd</b> with the path to the config file:</p>

<pre>    actsyncd &lt;pathetc&gt;/actsync.cfg
</pre>
<p>The command</p>

<pre>    actsyncd &lt;pathetc&gt;/actsync.cfg 4 &gt;cmd.log 2&gt;dbg.log
</pre>
<p>will operate in debug mode, not change the <i>active</i> file, write <b>ctlinnd</b> style commands to <i>cmd.log</i>, and write debug statements to <i>dbg.log</i>. (Note that using <i>debug-level</i> is only supported when synchronizing with another news server, not with FTP or HTTP(S).)</p>
<p>To check only the major hierarchies against news.server.com, use the following <i>actsync.ign</i> file:</p>

<pre>    # By default, ignore everything.
    #
    i       *
    # Check the major groups.
    #
    c       alt.*
    c       comp.*
    c       gnu.*
    c       humanities.*
    c       misc.*
    c       news.*
    c       rec.*
    c       sci.*
    c       soc.*
    c       talk.*
</pre>
<p>and the command:</p>

<pre>    actsync -i actsync.ign news.server.com
</pre>
<p>To determine the differences between your old <i>active</i> and your current default server:</p>

<pre>    actsync &lt;pathetc&gt;/active.old -
</pre>
<p>To report but not fix any newsgroup problems with the current <i>active</i> file:</p>

<pre>    actsync - -
</pre>
<p>To detect any newsgroup errors on your local server, and to remove any *.bork.bork.bork-style silly newsgroup names:</p>

<pre>    actsync -b 2 - -
</pre>
<p>The <i>active</i> file produced by:</p>

<pre>    actsync &lt;flags&gt; -o x erehwon.honey.edu
</pre>
<p>is effectively the same as the <i>active</i> file produced by:</p>

<pre>    cd &lt;pathdb&gt;
    ctlinnd pause 'running actsync'
    rm -f active.new
    actsync &lt;flags&gt; -o a1 erehwon.honey.edu &gt; active.new
    rm -f active.old
    ln active active.old
    mv active.new active
    ctlinnd reload active 'running actsync'
    ctlinnd go 'running actsync'
</pre>
<p>It should be noted that the final method above, pausing the server and simply replacing the <i>active</i> file, may be faster if you are making lots of changes.</p> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/actsync</dt> 
<dd>The C program itself used to synchronize, compare, or merge two <i>active</i> files.</dd> 
<dt><i>pathbin</i>/actsyncd</dt> 
<dd>The Shell daemon which provides a convenient interface to configure and run <b>actsync</b>.</dd> 
<dt><i>pathetc</i>/actsync.cfg</dt> 
<dd>The configuration file which specifies the settings to use.</dd> 
<dt><i>pathetc</i>/actsync.ign</dt> 
<dd>The ignore file which contains a set of synchronization rules that specifies which newsgroups will be checked and which will be ignored.</dd>
</dl> <h2>CAUTION</h2>
<p>Careless use of this tool may result in the unintended addition, change, or removal of newsgroups. You should avoid using the &quot;x&quot; output format until you are sure it will do what you want.</p> <h2>BUGS</h2>
<p>If a newsgroup appears multiple times, <b>actsync</b> will treat all copies as errors. However, if the group is marked for removal, only one rmgroup will be issued.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; for InterNetNews. Updated to support FTP fetching by David Lawrence &lt;tale@isc.org&gt;, and to HTTP(S) fetching by Julien Élie. Converted to POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p>
<p>By Landon Curt Noll &lt;chongo@toad.com&gt; (chongo was here /\../\).</p>
<p>Copyright (c) Landon Curt Noll, 1993. All rights reserved.</p>
<p>Permission to use and modify is hereby granted so long as this notice remains. Use at your own risk. No warranty is implied.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/1-getlist/">getlist</a>(1), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_uwildmat(3), <a href="/docs/linux/man/8-mod-active/">mod-active</a>(8), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), <a href="/docs/linux/man/1-simpleftp/">simpleftp</a>(1).</p>
