---
title: "delayer(8)"
name: "delayer"
section: "8"
letter: "d"
url: "/docs/linux/man/8-delayer/"
description: "delayer – A pipe to delay line-based input by a given time"
---

<p>delayer – A pipe to delay line-based input by a given time</p> <h2>SYNOPSIS</h2>
<p>some-program | delayer [--[no-]buffered] [--delay seconds] [--store filename] -- some-other-program [args ...]</p><p>Legacy calling convention:</p><p>some-program | delayer seconds some-other-program [args ...]</p><h2>DESCRIPTION</h2>
<p>The <b>delayer</b> program implements a delaying pipe. Lines sent to the standard input of the process are spooled, and only printed to the standard input of <i>some-other-program</i> after a certain delay time has passed.</p>
<p>The main use case is for a news feed that deliberately should not distribute articles as soon as possible. One reason is giving NoCeM messages time to arrive so that <b>innd</b> remembers the Message-IDs of those cancelled articles before they actually arrive. It permits cancelling articles before they are locally stored and spread to other peers. The delay can be set up for outgoing feeds wanting that or, even better for not slowing the propagation of articles, internally between a frontend instance of <b>innd</b> receiving the articles from all your peers and another local instance of <b>innd</b> fed by your frontend with a delay except for NoCeM articles.</p>
<p>Another use case is using a link only as a backup.</p> <h2>CONFIGURATION</h2>
<p>The steps to set up a delayed feed using <b>delayer</b> and <b>innfeed</b> are:</p>
<ul> <li>Choose a name for that feed, e.g. &quot;innfeed-delayed&quot;.</li> <li>In <i>pathetc</i>, copy <i>innfeed.conf</i> to <i>innfeed-delayed.conf</i>.</li> <li>Edit <i>innfeed-delayed.conf</i> in <i>pathetc</i>, and change the occurrences of &quot;innfeed&quot; to &quot;innfeed-delayed&quot;, typically in the <i>log-file</i>, <i>pid-file</i> and <i>status-file</i> parameters. If these parameters are not set, you should explicitly set them in <i>innfeed-delayed.conf</i> so that their default values do not conflict with a running instance in parallel of a real-time feed using <b>innfeed</b>. For instance:  <pre>    log-file:    innfeed-delayed.log
    pid-file:    innfeed-delayed.pid
    status-file: innfeed-delayed.status
    </pre> <p>Using the same value for <i>backlog-directory</i> in both <i>innfeed.conf</i> and <i>innfeed-delayed.conf</i> is fine because the site names in <i>newsfeeds</i> are unique (see below with &quot;news.uu.net&quot; and &quot;news.uu.net-delayed&quot;).</p> </li> <li>Possibly limit <i>max-connections</i> to &quot;1&quot;.</li> <li>Only keep in <i>innfeed-delayed.conf</i> the configuration of the peers which should receive a delayed feed.</li> <li>Add a new entry to <i>newsfeeds</i> in <i>pathetc</i> like:  <pre>    innfeed-delayed!\
        :!*\
        :Tc,Wnm*,S16384:&lt;pathbin&gt;/delayer --delay 300 -- \
            &lt;pathbin&gt;/innfeed -c innfeed-delayed.conf
    </pre> <p>This will delay articles via that feed for 300 seconds. If the intent is to give NoCeM messages time to arrive, the delay should match the frequency at which they are sent in the news.lists.filters newsgroup.</p> </li> <li>Use &quot;innfeed-delayed!&quot; instead of &quot;innfeed!&quot; in the <i>newsfeeds</i> entries for peers which should receive a delayed feed. If you wish, you can also set up two entries for each peer, keeping a real-time feed through &quot;innfeed!&quot; for NoCeM messages, and delaying the feed of other articles through &quot;innfeed-delayed!&quot;.  <pre>    news.uu.net/uunet\
        :!*,news.lists.filters\
        :Tm:innfeed!
    news.uu.net-delayed/uunet\
        :*,@news.lists.filters\
        :Tm:innfeed-delayed!
    </pre> <p>Cancel articles should also be delayed so that they arrive after the article they cancel. Otherwise INN cannot authenticate them (using Cancel-Lock). Unauthenticated cancels are not processed by default (see <i>docancels</i> in <i>inn.conf</i>) but if you decide to process them, you can also send the control.cancel pseudo-newsgroup as a real-time feed.</p> <p>Be sure to use the same &quot;news.uu.net-delayed&quot; peer name in <i>innfeed-delayed.conf</i>. Note that you should only configure a delayed feed for a remote peer if its news administrator agrees with that (he may want a real-time feed, or already have locally implemented a delay on his incoming feeds).</p> </li> <li>Reload the <i>newsfeeds</i> configuration file:  <pre>    ctlinnd reload newsfeeds 'setting delayed feeds'
    </pre> </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>--buffered</b>, <b>--no-buffered</b></dt> 
<dd>By default, output is buffered. This increases the time until an article is actually sent if the number of articles is small. Disable buffering to have a more accurate delay, at a price of a (possibly neglectable) performance overhead.</dd> 
<dt><b>--delay</b> <i>seconds</i></dt> 
<dd>Delay articles by the given amount of seconds. Default is &quot;60&quot;.</dd> 
<dt><b>--store</b> <i>filename</i></dt> 
<dd>By default, all buffered lines are written out if the input is closed, even if the configured delay has not been reached yet. <p>When this flag is used, these lines will be written to the given file instead, to be used upon next startup. Using an absolute path name is recommended.</p> </dd> 
<dt><b>--</b> <i>some-other-program</i> [<i>args</i> ...]</dt> 
<dd><b>--</b> separates the options to <b>delayer</b> from the program the output is written to: <i>some-other-program</i> is the full path to the program, optionally followed with some <i>args</i> parameters.</dd>
</dl> <h2>LEGACY OPTIONS</h2>
<p>This interface is considered legacy and will be removed some day.</p>
<dl> 
<dt><i>delay</i></dt> 
<dd>Delay articles by the given amount of seconds.</dd> 
<dt><i>some-other-program</i> [<i>args</i> ...]</dt> 
<dd>The full path to the program the output is written to, optionally followed with some <i>args</i> parameters.</dd>
</dl> <h2>BUGS</h2>
<p>If the standard input is closed (when for instance the feed is closed or restarted), all lines in the store are printed immediately, breaking the contract of delaying them, unless the <b>--store</b> option is used.</p>
<p>If the number of articles in that feed is rather low (just a few articles per delay time or less), some effects of buffering will delay the transmission even further. See the <b>--no-buffering</b> option to alleviate this.</p> <h2>HISTORY</h2>
<p>Initial version written in July 1998 by Christian Mock &lt;cm@tahina.priv.at&gt;.</p>
<p>Improved and documented by Christoph Biedl in January 2024.</p> <h2>SEE ALSO</h2>
<p>delay(1), <a href="/docs/linux/man/5-innfeed-conf/">innfeed.conf</a>(5), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</p>
