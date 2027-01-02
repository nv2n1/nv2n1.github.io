---
title: "feed2exec(1)"
name: "feed2exec"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feed2exec/"
description: "feed2exec – The programmable feed reader"
---

<p>feed2exec – The programmable feed reader</p> <h2>SYNOPSIS</h2>
<pre><code>feed2exec {add,ls,rm,fetch,import,export}</code></pre><h2>DESCRIPTION</h2>
<p>This command will take a configured set of feeds and fire specific plugin for every new item found in the feed.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--loglevel</b></dt> 
<dd>choose specific log level [default: WARNING]</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>show what is happening (loglevel: VERBOSE)</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>show debugging information (loglevel: DEBUG)</dd> 
<dt><b>--syslog</b><i> LEVEL</i></dt> 
<dd>send LEVEL logs to syslog</dd> 
<dt><b>--config</b><i> TEXT</i></dt> 
<dd>use a different configuration file</dd> 
<dt><b>--database</b><i> DB</i></dt> 
<dd>use a different database</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show this message and exit.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Simple run with no side effects:</p> 
<pre>feed2exec parse https://www.nasa.gov/rss/dyn/breaking_news.rss --output echo --args '{item.title}'
</pre>
<p>Saving feed items to a Maildir folder:</p> 
<pre>feed2exec add &quot;NASA breaking news&quot; https://www.nasa.gov/rss/dyn/breaking_news.rss --folder nasa
feed2exec fetch
</pre>
<p>This creates the equivalent of this configuration file in <b>~/.config/feed2exec.ini</b>:</p> 
<pre>[DEFAULT]
output = feed2exec.plugins.maildir
mailbox = ~/Maildir
[NASA breaking news]
folder = nasa
url = https://www.nasa.gov/rss/dyn/breaking_news.rss
</pre>
<p>Send new feed items to Transmission:</p> 
<pre>feed2exec add &quot;Example torrent list&quot; http://example.com/torrents/feed --output transmission --folder /srv/incoming
</pre>
<p>Send new feed items to Mastodon, using the toot &lt;https://github.com/ihabunek/toot/&gt; commandline client:</p> 
<pre>feed2exec add &quot;My site&quot; http://example.com/blog/feed --output exec --args 'toot post &quot;{item.title} {item.link}&quot;'
</pre>
<p>Send new feed items to Twitter, using the tweet commandline client from python-twitter &lt;https://github.com/bear/python-twitter&gt;:</p> 
<pre>feed2exec add &quot;My site on twitter&quot; http://example.com/blog/feed --output exec --args 'tweet &quot;{item.title:.40s} {item.link:.100s}&quot;'
</pre>
<p>Show feed contents:</p> 
<pre>feed2exec add &quot;NASA breaking news&quot; https://www.nasa.gov/rss/dyn/breaking_news.rss --output echo --args &quot;{item.title} {item.link}&quot;
feed2exec fetch
</pre>
<h2>COMMANDS</h2> <ul> <li>parse</li> <li>fetch</li> <li>add</li> <li>ls</li> <li>rm</li> <li>import</li> <li>export</li>
</ul><h3>parse</h3>
<p>Usage:</p> 
<pre>parse URL
    [--output PLUGIN [--args ARG [ARG [...]]]
    [--filter PLUGIN] [--filter_args ARG [ARG [...]]]
    [--mailbox PATH] [--folder PATH]
</pre>
<p>The parse command loads and parses a single feed, without touching the database. This is similar to calling <i>add</i> then <i>fetch</i> on a single feed, but the feed is not kept in the configuration. This is designed to make quick tests with a new feed. The arguments are the same as the <i>add</i> command.</p> <h3>fetch</h3>
<p>Usage:</p> 
<pre>fetch [--parallel | -p | --jobs N | -j N] [--force | -f] [--pattern pattern]
</pre>
<p>The fetch command iterates through all the configured feeds or those matching the <b>pattern</b> substring if provided.</p>
<p>Options:</p> <dl> 
<dt><b>--pattern</b><i> TEXT</i></dt> 
<dd>only fetch feeds matching name or URL</dd> 
<dt><b>--parallel</b></dt> 
<dd>parse feeds in the background to improve performance</dd> 
<dt><b>-j<b>,</b><b></b></b><i><b>--jobs</b></i><b><b> N</b></b></dt> 
<dd>start N jobs in parallel, implies <b>--parallel</b> which defaults to the number of CPUs detected on the machine</dd> 
<dt><b>-f<b>,</b><b> --force</b></b></dt> 
<dd>skip reading and writing the cache and will consider all entries as new</dd> 
<dt><b>-n<b>,</b><b> --catchup</b></b></dt> 
<dd>tell output plugins plugins to simulate their actions</dd>
</dl>
<h3>add</h3>
<p>Usage:</p> 
<pre>add NAME URL
    [--output PLUGIN [--args ARG [ARG [...]]]
    [--filter PLUGIN] [--filter_args ARG [ARG [...]]]
    [--mailbox PATH] [--folder PATH]
</pre>
<p>The add command adds the given feed <b>NAME</b> that will be fetched from the provided <b>URL</b>.</p>
<p>Options:</p> <dl> 
<dt><b>--output</b><i> PLUGIN</i></dt> 
<dd>use PLUGIN as an output module. defaults to <b>maildir</b> to store in a mailbox. use <b>null</b> or <b>echo</b> to just fetch the feed without doing anything. Modules are searched in the <i>feed2exec.plugins</i> package unless the name contains a dot in which case the whole Python search path is used.</dd> 
<dt><b>--args</b><i> ARGS</i></dt> 
<dd>pass arguments ARGS to the output plugin. supports interpolation of feed parameters using, for example <b>{title}</b></dd> 
<dt><b>--filter</b><i> PLUGIN</i></dt> 
<dd>filter feed items through the PLUGIN filter plugin</dd> 
<dt><b>--filter_args</b><i> ARGS</i></dt> 
<dd>arguments passed to the filter plugin</dd> 
<dt><b>--mailbox</b><i> PATH</i></dt> 
<dd>folder to store email into, defaults to <b>~/Maildir</b>.</dd> 
<dt><b>--folder</b><i> PATH</i></dt> 
<dd>subfolder to store the email into</dd>
</dl>
<p>Those parameters are documented more extensively in their equivalent settings in the configuration file, see below.</p> <h3>ls</h3>
<p>The <b>ls</b> command lists all configured feeds as JSON packets.</p> <h3>rm</h3>
<p>Usage:</p> 
<pre>rm NAME
</pre>
<p>Remove the feed named <b>NAME</b> from the configuration.</p> <h3>import</h3>
<p>Usage:</p> 
<pre>import PATH
</pre>
<p>Import feeds from the file named PATH. The file is expected to have <b>outline</b> elements and only the <b>title</b> and <b>xmlUrl</b> elements are imported, as <b>NAME</b> and <b>URL</b> parameters, respectively.</p> <h3>export</h3>
<p>Usage:</p> 
<pre>export PATH
</pre>
<p>Export feeds into the file named PATH. The file will use the feed NAME elements as <b>title</b> and the URL as <b>xmlUrl</b>.</p> <h2>FILES</h2> <h3>Configuration file</h3>
<p>The configuration file is loaded from (and written to, by <b>add</b>) <b>~/.config/feed2exec.ini</b> or <b>$XDG_CONFIG_HOME/feed2exec.ini</b>. It can also be specified with the <b>--config</b> commandline parameter. This is an example configuration snippet:</p> 
<pre>[NASA breaking news]
url = https://www.nasa.gov/rss/dyn/breaking_news.rss
output = feed2exec.plugins.echo
args = {title} {link}
</pre>
<p>Naturally, those settings can be changed directly in the config file. Note that there is a <b>[DEFAULT]</b> section that can be used to apply settings to all feeds. For example, this will make all feeds store new items in a maildir subfolder:</p> 
<pre>[DEFAULT]
output = feed2exec.plugins.maildir
folder = feeds
</pre>
<p>This way individual feeds do not need to be individually configured.</p>
<p><b>Note:</b></p> <p>feed2exec does not take care of adding the folder to “subscriptions” in the mailbox. it is assumed that folders are auto-susbcribed or the user ignores subscription. if that is a problem, you should subscribe to the folder by hand in your email client when you add a new config. you can also subscribe to a folder (say <b>feeds</b> above) directly using the <b>doveadm mailbox subscribe feeds</b> command in Dovecot, for example.</p><p>The following configuration parameters are supported:</p> <dl> 
<dt><b>name</b></dt> 
<dd>Human readable name for the feed. Equivalent to the <b>NAME</b> argument in the <b>add</b> command.</dd> 
<dt><b>url</b></dt> 
<dd>Address to fetch the feed from. Can be HTTP or HTTPS, but also <b>file://</b> resources for test purposes.</dd> 
<dt><b>output</b></dt> 
<dd>Output plugin to use. Equivalent to the <b>--output</b> option in the <b>add</b> command.</dd> 
<dt><b>args</b></dt> 
<dd>Arguments to pass to the output plugin. Equivalent to the <b>--args</b> option in the <b>add</b> command.</dd> 
<dt><b>filter</b></dt> 
<dd>Filter plugin to use. Equivalent to the <b>--filter</b> option in the <b>add</b> command.</dd> 
<dt><b>mailbox</b></dt> 
<dd>Store emails in that mailbox prefix. Defaults to <b>~/Maildir</b>.</dd> 
<dt><b>folder</b></dt> 
<dd>Subfolder to use when writing to a mailbox. By default, a <i>slugified</i> version of the feed name (where spaces and special character are replaced by <b>-</b>) is used. For example, the feed named “NASA breaking news” would be stored in <b>~/Maildir/nasa-breaking-news/</b>. Note that the <b>mailbox</b> prefix is used <b>only</b> if the <b>folder</b> path is relative.</dd> 
<dt><b>catchup</b></dt> 
<dd>Skip to the latest feed items. The feed is still read and parsed, and new feed items are added to the database, but output plugins are never called.</dd> 
<dt><b>pause</b></dt> 
<dd>Completely skip feed during fetch or parse. Similar to catchup, but doesn’t fetch the feed at all and doesn’t touch the cache.</dd>
</dl>
<p>Here is a more complete example configuration with all the settings used:</p> 
<pre># this section will apply to all feeds
[DEFAULT]
# special folder location for maildir. I use this when I have multiple
# accounts synchronized with Offlineimap
mailbox = ~/Maildir/Remote/
# a feed to store NASA breaking news entry in a &quot;nasa&quot; subfolder
# this also demonstrates the droptitle filter
[NASA breaking news]
url = https://www.nasa.gov/rss/dyn/breaking_news.rss
folder = nasa
filter = feed2exec.plugins.droptitle
filter_args = trump
# some maildir storage require dots to get subfolders. for example,
# this will store messages in INBOX/feeds/images/ on Dovecot
[NASA image of the day]
url = https://www.nasa.gov/rss/dyn/lg_image_of_the_day.rss
folder = .feeds.images
# same feed, but save to wayback machine
[NASA IOTD wayback]
url = https://www.nasa.gov/rss/dyn/lg_image_of_the_day.rss
output = feed2exec.plugins.wayback
# this demonstrates the emptysummary filter, which fixes GitHub feeds
# that lack a proper summary
[restic]
url = https://github.com/restic/restic/tags.atom
filter = feed2exec.plugins.emptysummary
# saving to a mbox folder, one file per feed instead of one file per item
[International Space Station Reports]
url = http://blogs.nasa.gov/stationreport/feed/
mailbox = ~/Mail/
folder = stationreport.mbx
# simple generic exec call example: check for broken links using linkchecker
[NASA linkchecker]
url = https://www.nasa.gov/rss/dyn/breaking_news.rss
output = feed2exec.plugins.exec
args = linkchecker --check-extern --no-robots --recursion-level 1 --quiet '{item.link}'
# same, but with a Ikiwiki RSS feed, which needs fixing
[Ikiwiki linkchecker]
url = http://ikiwiki.info/recentchanges/index.rss
output = feed2exec.plugins.exec
filter = feed2exec.plugins.ikiwiki_recentchanges
args = linkchecker --check-extern --no-robots --recursion-level 1 --quiet '{item.link}'
# retweet hurricane news
[NASA Hurricane breaking news]
url = https://www.nasa.gov/rss/dyn/hurricaneupdate.rss
output = feed2exec.plugins.exec
args = tweet &quot;{item.title:.40s} {item.link:.100s}&quot;
# same, but on the mastodon network
#
# we can have multiple entries with the same URL without problems, as
# long as the feed name is different. it does mean that the feed will
# be fetched and parsed multiple times, unfortunately.
#
# this could be improved to include the '{item.summary}' and extra markup,
# for example.
[NASA Hurricane breaking news - Mastodon]
url = https://www.nasa.gov/rss/dyn/hurricaneupdate.rss
output = feed2exec.plugins.exec
# unfortunately, this will noisily report the URL of the posted link,
# which you may not want. to avoid that, encourage upstream to do the
# right thing: https://github.com/ihabunek/toot/issues/46 ... or use
# another tool listed here:
# https://github.com/tootsuite/documentation/blob/master/Using-Mastodon/Apps.md
args = toot post &quot;{item.title} {item.link}&quot;
# output is disabled here. feed will be fetched and parsed, but no
# toot will be sent
catchup = True
# same, but on the Pump.io network
[NASA Hurricane breaking news - Pump]
url = https://www.nasa.gov/rss/dyn/hurricaneupdate.rss
output = feed2exec.plugins.exec
args = p post note &quot;{item.title} {item.link}&quot;
# crude podcast client
[NASA What up?]
url = https://www.nasa.gov/rss/dyn/whats_up.rss
output = feed2exec.plugins.exec
# XXX: this doesn't handle errors properly: if there is a feed without
# enclosures, the whole thing will crash.
args = wget -P /srv/podcasts/nasa/ &quot;{item.enclosures[0].href}&quot;
# feed is paused here. feed will not be fetched and parsed at all and
# no post will be sent.
pause = True
# download torrents linked from a RSS feed
[torrents]
url = http://example.com/torrents.rss
output = feed2exec.plugins.exec
args = transmission-remote -a '{item.link}' -w '/srv/incoming'
# same thing with an actual plugin
[torrents]
url = http://example.com/torrents.rss
output = feed2exec.plugins.transmission
args = seedbox.example.com
folder = /srv/incoming
</pre>
<h3>Cache database</h3>
<p>The feeds cache is stored in a <b>feed2exec.db</b> file. It is a SQLite database and can be inspected using standard sqlite tools. It is used to keep track of which feed and items have been processed. To clear the cache, you can simply remove the file, which will make the program process all feeds items from scratch again. In this case, you should use the <b>--catchup</b> argument to avoid duplicate processing. You can also use the <b>null</b> output plugin to the same effect.</p> <h2>LIMITATIONS</h2>
<p>Feed support is only as good as <b>feedparser</b> library which isn’t as solid as I expected. In particular, I had issues with feeds without dates &lt;https://github.com/kurtmckee/feedparser/issues/113&gt; and without guid &lt;https://github.com/kurtmckee/feedparser/issues/112&gt;.</p> <p>Unit test coverage is incomplete, but still pretty decent, above 90%.</p>
<p>The <b>exec</b> plugin itself is not well tested and may have serious security issues.</p>
<p>API, commandline interface, configuration file syntax and database format can be changed until the 1.0 release is published, at which point normal Semantic Versioning &lt;http://semver.org&gt; semantics apply.</p>
<p>The program is written mainly targeting Python 3.5 and 3.7, but should support later releases as well. See the <b>setup.py</b> classification for an authoritative reference. Python 2.7 is not supported anymore.</p>
<p>The SQL storage layer is badly written and is known to trigger locking issues with SQLite when doing multiprocessing. The global LOCK object could be used to work around this issue but that could mean pretty bad coupling. A good inspiration may be the beets story about this problem &lt;http://beets.io/blog/sqlite-nightmare.html&gt;. And of course, another alternative would be to considering something like SQLalchemy instead of rolling our own ORM. There has, however, been some improvements to the locking recently, although that has been done with <i>thread</i> instead of <i>process</i>-specific locks.</p>
<p>Older feed items are not purged from the database when they disappear from the feed, which may lead to database bloat in the long term. Similarly, there is no way for plugins to remove old entry that expire from the feed.</p> <h2>SEE ALSO</h2>
<p><b>feed2exec-plugins(1)</b>, <b><a href="/docs/linux/man/1-feed2imap/">feed2imap</a>(1)</b>, <b>rss2email(1)</b></p> <h2>Author</h2>
<p>Antoine Beaupré</p> <h2>Copyright</h2>
<p>Copyright (C) 2016-2019 Antoine Beaupré</p>
