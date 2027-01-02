---
title: "sfeedrc(5)"
name: "sfeedrc"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfeedrc/"
description: "sfeedrc – sfeed_update(1) configuration file"
---

<p><code>sfeedrc</code> – sfeed_update(1) configuration file</p> <h2>DESCRIPTION</h2>
<p><code>sfeedrc</code> is the configuration file for sfeed_update(1) and is evaluated as a shellscript.</p> <h2>VARIABLES</h2>
<dl> 
<dt><var>sfeedpath</var></dt> 
<dd>can be set for the directory to store the TAB-separated feed files. The default is $HOME/.sfeed/feeds.</dd> 
<dt><var>maxjobs</var></dt> 
<dd>can be used to change the amount of concurrent <code>feed</code>() jobs. The default is 16.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><code>feeds</code>()</dt> 
<dd>This function is the required &quot;main&quot; entry-point function called from sfeed_update(1).</dd> 
<dt><code>feed</code>(<var>name</var>, <var>feedurl</var>, <var>basesiteurl</var>, <var>encoding</var>)</dt> 
<dd>Inside the <code>feeds</code>() function feeds can be defined by calling the <code>feed</code>() function. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Name of the feed, this is also used as the filename for the TAB-separated feed file. The feed name cannot contain the '/' character because it is a path separator, they will be replaced with '_'. Each <var>name</var> should be unique.</dd> 
<dt><var>feedurl</var></dt> 
<dd>URL to fetch the RSS/Atom data from. This is usually a HTTP or HTTPS URL.</dd> 
<dt>[<var>basesiteurl</var>]</dt> 
<dd>Base URL of the feed links. This argument allows fixing relative item links. <p>According to the RSS and Atom specification, feeds should always have absolute URLs, but this is not always the case in practice.</p> </dd> 
<dt>[<var>encoding</var>]</dt> 
<dd>Feeds are converted from this <var>encoding</var> to UTF-8. The <var>encoding</var> should be a usable character-set name for the <a href="/docs/linux/man/1-iconv/">iconv</a>(1) tool.</dd> </dl> </dd>
</dl> <h2>OVERRIDE FUNCTIONS</h2>
<p>Because sfeed_update(1) is a shellscript each function can be overridden to change its behaviour. Notable functions are:</p>
<dl> 
<dt><code>fetch</code>(<var>name</var>, <var>url</var>, <var>feedfile</var>)</dt> 
<dd>Fetch feed from URL and write the data to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>url</var></dt> 
<dd>URL to fetch.</dd> 
<dt><var>feedfile</var></dt> 
<dd>Used feedfile (useful for comparing modification times).</dd> </dl> <p>By default the tool <a href="/docs/linux/man/1-curl/">curl</a>(1) is used.</p> </dd> 
<dt><code>convertencoding</code>(<var>name</var>, <var>from</var>, <var>to</var>)</dt> 
<dd>Convert data from stdin from one text-encoding to another and write it to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>from</var></dt> 
<dd>From text-encoding.</dd> 
<dt><var>to</var></dt> 
<dd>To text-encoding.</dd> </dl> <p>By default the tool <a href="/docs/linux/man/1-iconv/">iconv</a>(1) is used.</p> </dd> 
<dt><code>parse</code>(<var>name</var>, <var>feedurl</var>, <var>basesiteurl</var>)</dt> 
<dd>Read RSS/Atom XML data from stdin, convert and write it as sfeed(5) data to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>feedurl</var></dt> 
<dd>URL of the feed.</dd> 
<dt><var>basesiteurl</var></dt> 
<dd>Base URL of the feed links. This argument allows to fix relative item links.</dd> </dl> </dd> 
<dt><code>filter</code>(<var>name</var>, <var>url</var>)</dt> 
<dd>Filter sfeed(5) data from stdin and write it to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>url</var></dt> 
<dd>URL of the feed.</dd> </dl> </dd> 
<dt><code>merge</code>(<var>name</var>, <var>oldfile</var>, <var>newfile</var>)</dt> 
<dd>Merge sfeed(5) data of oldfile with newfile and write it to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>oldfile</var></dt> 
<dd>Old file.</dd> 
<dt><var>newfile</var></dt> 
<dd>New file.</dd> </dl> </dd> 
<dt><code>order</code>(<var>name</var>, <var>url</var>)</dt> 
<dd>Sort sfeed(5) data from stdin and write it to stdout. Its arguments are: <dl> 
<dt><var>name</var></dt> 
<dd>Feed name.</dd> 
<dt><var>url</var></dt> 
<dd>URL of the feed.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>An example configuration file is included named sfeedrc.example and also shown below:</p> <pre>#sfeedpath=&quot;$HOME/.sfeed/feeds&quot;

# list of feeds to fetch:
feeds() {
	# feed &lt;name&gt; &lt;feedurl&gt; [basesiteurl] [encoding]
	feed &quot;codemadness&quot; &quot;https://www.codemadness.org/atom_content.xml&quot;
	feed &quot;explosm&quot; &quot;http://feeds.feedburner.com/Explosm&quot;
	feed &quot;golang github releases&quot; &quot;https://github.com/golang/go/releases.atom&quot;
	feed &quot;linux kernel&quot; &quot;https://www.kernel.org/feeds/kdist.xml&quot; &quot;https://www.kernel.org&quot;
	feed &quot;reddit openbsd&quot; &quot;https://old.reddit.com/r/openbsd/.rss&quot;
	feed &quot;slashdot&quot; &quot;http://rss.slashdot.org/Slashdot/slashdot&quot; &quot;http://slashdot.org&quot;
	feed &quot;tweakers&quot; &quot;http://feeds.feedburner.com/tweakers/mixed&quot; &quot;http://tweakers.net&quot; &quot;iso-8859-1&quot;
	# get youtube Atom feed: curl -s -L 'https://www.youtube.com/user/gocoding/videos' | sfeed_web | cut -f 1
	feed &quot;youtube golang&quot; &quot;https://www.youtube.com/feeds/videos.xml?channel_id=UCO3LEtymiLrgvpb59cNsb8A&quot;
	feed &quot;xkcd&quot; &quot;https://xkcd.com/atom.xml&quot; &quot;https://xkcd.com&quot;
}</pre> <p>To change the default <a href="/docs/linux/man/1-curl/">curl</a>(1) options for fetching the data, the <code>fetch</code>() function can be overridden and added at the top of the <code>sfeedrc</code> file, for example:</p> <pre># fetch(name, url, feedfile)
fetch() {
	# allow for 1 redirect, set User-Agent, timeout is 15 seconds.
	curl -L --max-redirs 1 -H &quot;User-Agent: 007&quot; -f -s -m 15 \
		&quot;$2&quot; 2&gt;/dev/null
}</pre> <p>Caching, incremental data updates and bandwidth saving</p>
<p>For HTTP servers that support it some bandwidth saving can be done by changing some of the default curl options. These options can come at a cost of some privacy, because it exposes additional metadata from the previous request.</p>

<ul> <li>The curl ETag options (--etag-save and --etag-compare) can be used to store and send the previous ETag header value. curl version 7.73+ is recommended for it to work properly.</li> <li>The curl -z option can be used to send the modification date of a local file as a HTTP If-Modified-Since request header. The server can then respond if the data is modified or not or respond with only the incremental data.</li> <li>The curl --compressed option can be used to indicate the client supports decompression. Because RSS/Atom feeds are textual XML data this generally compresses very well.</li> <li>The example below also sets the User-Agent to sfeed, because some CDNs block HTTP clients based on the User-Agent request header.</li>
</ul>
<p>Example:</p> <pre>mkdir -p &quot;$HOME/.sfeed/etags&quot; &quot;$HOME/.sfeed/lastmod&quot;

# fetch(name, url, feedfile)
fetch() {
	basename=&quot;$(basename &quot;$3&quot;)&quot;
	etag=&quot;$HOME/.sfeed/etags/${basename}&quot;
	lastmod=&quot;$HOME/.sfeed/lastmod/${basename}&quot;
	output=&quot;${sfeedtmpdir}/feeds/${basename}.xml&quot;

	curl \
		-f -s -m 15 \
		-L --max-redirs 0 \
		-H &quot;User-Agent: sfeed&quot; \
		--compressed \
		--etag-save &quot;${etag}&quot; --etag-compare &quot;${etag}&quot; \
		-R -o &quot;${output}&quot; \
		-z &quot;${lastmod}&quot; \
		&quot;$2&quot; 2&gt;/dev/null || return 1

	# succesful, but no file written: assume it is OK and Not Modified.
	[ -e &quot;${output}&quot; ] || return 0

	# use server timestamp from curl -R to set Last-Modified.
	touch -r &quot;${output}&quot; &quot;${lastmod}&quot; 2&gt;/dev/null
	cat &quot;${output}&quot; 2&gt;/dev/null
	# use write output status, other errors are ignored here.
	fetchstatus=&quot;$?&quot;
	rm -f &quot;${output}&quot; 2&gt;/dev/null
	return &quot;${fetchstatus}&quot;
}</pre> <p>The README file has more examples.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-curl/">curl</a>(1), <a href="/docs/linux/man/1-iconv/">iconv</a>(1), sfeed_update(1), <a href="/docs/linux/man/1-sh/">sh</a>(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
