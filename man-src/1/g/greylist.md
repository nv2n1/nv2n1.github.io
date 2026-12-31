---

title: "greylist(1)"
name: "greylist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-greylist/"
description: "greylist – command line interface to greylistd(8)"
---

<p>greylist – command line interface to <b><a href="/docs/linux/man/8-greylistd/">greylistd</a>(8)</b></p> <h2>SYNOPSIS</h2>
<pre><code>greylist { -h | --help | help }
greylist operation ...</code></pre><h2>DESCRIPTION</h2>
<p>This program provides a command line interface to <b><a href="/docs/linux/man/8-greylistd/">greylistd</a></b>(8); please refer to that manual page for more information on the purpose and functionality of this program.</p>

 <h2>USAGE</h2>
<p>In the following discussion, <i>data...</i> typically refers to the following <i>triplet</i> of information:</p>
<p> <br/> <i>&lt;sending host's IP address&gt; &lt;sender@address&gt; &lt;recipient@address&gt;</i></p>
<p>The following operations are available:</p>
<dl> 
<dt><b>add</b> [<b>--white</b>|<b>--grey</b>|<b>--black</b>] <i>data...</i></dt> 
<dd>Add <i>data</i> to the corresponding list (<b>white</b> if unspecified). If the <i>triplet</i> of a future mail deliveriy (subject to timeouts) matches this data, the idea is that the message would be accepted, temporarily rejected, or permanently rejected, respectively.</dd> 
<dt><b>delete</b> <i>data...</i></dt> 
<dd>Remove <i>data</i> from all lists. If the data exists in any list, the command returns an exit status of 0, otherwise -1. A message is printed on standard output indicating the action taken.</dd> 
<dt><b>check</b> [<b>--white</b>|<b>--grey</b>|<b>--black</b>] <i>data...</i></dt> 
<dd>Check the current status of <i>data</i>, i.e. if a message delivery would succeed if its <i>triplet</i> matched this data. If a list is specified, the word &quot;true&quot; or &quot;false&quot; is printed, indicating whether the data was in the corresponding list; the exit status is also set accordingly. Otherwise, one of the words &quot;white&quot;, &quot;grey&quot;, and &quot;black&quot; is written on standard output, and the exit status is 0, 1, or 2, respectively. <p>NOTE: This operation is non-intrusive, and thus does not update any of the greylist data. So, for instance, if the <i>data</i> is currently in the &quot;grey&quot; list, but its minimum retry time (<b>retryMin</b>) has elapsed, the text &quot;white&quot; would be printed. However, unless an <b>update</b> takes place prior to the <b>retryMax</b> timeout, the <i>data</i> would still expire from the &quot;grey&quot; list.</p> </dd> 
<dt><b>update</b> [<b>--white</b>|<b>--grey</b>|<b>--black</b>] <i>data...</i></dt> 
<dd>Same, but also update the greylist data accordingly. So if <i>data</i> is currently greylisted, but the minimum retry time <b>retryMin</b> has elapsed since it was first seen, <i>data</i> is moved to the &quot;white&quot; list. <p>This operation would normally be used by mail transport agents (MTAs).</p> </dd> 
<dt><b>stats</b></dt> 
<dd>Print some statistics on greylist utilization and hits.</dd> 
<dt><b>mrtg</b></dt> 
<dd>Print statistics on greylist and whitelist hits in a format that MRTG can use as an External Monitoring Script.</dd> 
<dt><b>list</b> [<b>--white</b>] [<b>--grey</b>] [<b>--black</b>]</dt> 
<dd>Print available (original/unhashed) data items from the corresponding list(s). <p>NOTE: Internally, <b><a href="/docs/linux/man/8-greylistd/">greylistd</a></b>(8) hashes the provided data into a single 32-bit value for efficiency. Prior to version 0.6, the original data was not retained; as of version 0.6, data is saved if the &quot;savetriplets&quot; setting in the [data] section of the configuration file is &quot;true&quot;. Only data items (i.e. triplets) that have been seen while this setting were enabled can be listed.</p> </dd> 
<dt><b>save</b></dt> 
<dd>Force greylist data to be immediately saved (synchronized) to the filesystem. <p>Data is also saved after any operation if a certain <i>update</i> <i>interval</i> (default is 300 seconds/5 minutes) has elapsed since the last save, and there are no pending requests to <b><a href="/docs/linux/man/8-greylistd/">greylistd</a></b>(8).</p>  </dd> 
<dt><b>reload</b></dt> 
<dd>Save greylist data to files, then reload configuration and data.  </dd> 
<dt><b>clear</b> [<b>--white</b>] [<b>--grey</b>] [<b>--black</b>]</dt> 
<dd>Clear all items in the specified list(s), or all lists if none is specified. <p>If the whitelist is cleared, <i>all</i> new data trilplets will initially be in a &quot;grey&quot; state.</p> <p>Use with caution!</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>greylist add --white 1.2.3.4 mailinglist@somewhere subscriber@yourhost</dt> 
<dd>Whitelists messages received from the IP address 1.2.3.4 on behalf of &lt;mailinglist@somewhere&gt; to &lt;subscriber@yourhost&gt;.</dd> 
<dt>greylist check --grey 1.2.3.4 mailinglist@somewhere subscriber@yourhost</dt> 
<dd>Prints &quot;true&quot; or &quot;false&quot; on standard output, depending on whether mail received from the IP address 1.2.3.4 on behalf of &lt;mailinglist@somewhere&gt; to &lt;subscriber@yourhost&gt; should be deferred or not, respectively. The data is neither recorded nor changed to a &quot;white&quot; state.</dd>
</dl> <h2>FILES</h2> <h3>/var/run/greylistd/socket</h3>
<p>The UNIX domain socket providing the main interface to &quot;greylistd&quot;.</p> <h2>AUTHOR</h2>
<p>This python script and manual page is written by Tor Slettnes, originally for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2005 Tor Slettnes.</p>
<dl> 
 
<dd>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. <p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> </dd>
</dl>
<p>On a Debian GNU/Linux system, the full text of the GPL is available in /usr/share/common-licenses/GPL. It is also available at: http://www.gnu.org/licenses/gpl.html</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/8-greylistd/">greylistd</a></b>(8)</dt> 
<dd>Greylisting daemon.</dd> 
<dt><b><a href="/docs/linux/man/8-greylistd-setup-exim4/">greylistd-setup-exim4</a></b>(8)</dt> 
<dd>Utility to add/remove support for greylistd in Exim 4 configuration files.</dd>
</dl>
