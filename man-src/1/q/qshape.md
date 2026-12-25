---

title: "qshape(1)"
name: "qshape"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qshape/"
description: "qshape – Print Postfix queue domain and age distribution"
---

<p>qshape – Print Postfix queue domain and age distribution</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>qshape [-s] [-p] [-m min_subdomains] [-b bucket_count] [-t bucket_time] [-l] [-w terminal_width] [-N batch_msg_count] [-n batch_top_domains] [-c config_directory] [queue_name ...]</p><h2>DESCRIPTION</h2><p>The <b>qshape</b> program helps the administrator understand the Postfix queue message distribution in time and by sender domain or recipient domain. The program needs read access to the queue directories and queue files, so it must run as the superuser or the <b>mail_owner</b> specified in <b>main.cf</b> (typically <b>postfix</b>).</p>
<p>Options:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Display the sender domain distribution instead of the recipient domain distribution. By default the recipient distribution is displayed. There can be more recipients than messages, but as each message has only one sender, the sender distribution is a message distribution.</dd> 
<dt><b>-p</b></dt> 
<dd>Generate aggregate statistics for parent domains. Top level domains are not shown, nor are domains with fewer than <i>min_subdomains</i> subdomains. The names of parent domains are shown with a leading dot, (e.g. <i>.example.com</i>).</dd> 
<dt><b>-m </b><i>min_subdomains</i></dt> 
<dd>When used with the <b>-p</b> option, sets the minimum subdomain count needed to show a separate line for a parent domain. The default is 5.</dd> 
<dt><b>-b </b><i>bucket_count</i></dt> 
<dd>The age distribution is broken up into a sequence of geometrically increasing intervals. This option sets the number of intervals or &quot;buckets&quot;. Each bucket has a maximum queue age that is twice as large as that of the previous bucket. The last bucket has no age limit.</dd> 
<dt><b>-t </b><i>bucket_time</i></dt> 
<dd>The age limit in minutes for the first time bucket. The default value is 5, meaning that the first bucket counts messages between 0 and 5 minutes old.</dd> 
<dt><b>-l</b></dt> 
<dd>Instead of using a geometric age sequence, use a linear age sequence, in other words simple multiples of <b>bucket_time</b>. <p>This feature is available in Postfix 2.2 and later.</p> </dd> 
<dt><b>-w </b><i>terminal_width</i></dt> 
<dd>The output is right justified, with the counts for the last bucket shown on the 80th column, the <i>terminal_width</i> can be adjusted for wider screens allowing more buckets to be displayed without truncating the domain names on the left. When a row for a full domain name and its counters does not fit in the specified number of columns, only the last 17 bytes of the domain name are shown with the prefix replaced by a '+' character. Truncated parent domain rows are shown as '.+' followed by the last 16 bytes of the domain name. If this is still too narrow to show the domain name and all the counters, the terminal_width limit is violated.</dd> 
<dt><b>-N </b><i>batch_msg_count</i></dt> 
<dd>When the output device is a terminal, intermediate results are shown each &quot;batch_msg_count&quot; messages. This produces usable results in a reasonable time even when the deferred queue is large. The default is to show intermediate results every 1000 messages.</dd> 
<dt><b>-n </b><i>batch_top_domains</i></dt> 
<dd>When reporting intermediate or final results to a termainal, report only the top &quot;batch_top_domains&quot; domains. The default limit is 20 domains.</dd> 
<dt><b>-c </b><i>config_directory</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory.</dd>
</dl>
<p>Arguments:</p>
<dl> 
<dt><i>queue_name</i></dt> 
<dd>By default <b>qshape</b> displays the combined distribution of the incoming and active queues. To display a different set of queues, just list their directory names on the command line. Absolute paths are used as is, other paths are taken relative to the <b>main.cf</b> <b>queue_directory</b> parameter setting. While <b>main.cf</b> supports the use of <i>$variable</i> expansion in the definition of the <b>queue_directory</b> parameter, the <b>qshape</b> program does not. If you must use variable expansions in the <b>queue_directory</b> setting, you must specify an explicit absolute path for each queue subdirectory even if you want the default incoming and active queue distribution.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>mailq(1), List all messages in the queue.
QSHAPE_README Examples and background material.</pre> <h2>FILES</h2>
<pre>$config_directory/main.cf, Postfix installation parameters.
$queue_directory/maildrop/, local submission directory.
$queue_directory/incoming/, new message queue.
$queue_directory/hold/, messages waiting for tech support.
$queue_directory/active/, messages scheduled for delivery.
$queue_directory/deferred/, messages postponed for later delivery.</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Victor Duchovni
Morgan Stanley</pre>
