---

title: "ccze(1)"
name: "ccze"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccze/"
description: "ccze – A robust log colorizer"
---

<p>ccze – A robust log colorizer</p> <h2>SYNOPSIS</h2>
<pre><code>ccze [options] &lt;logfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ccze</b> utility, which is a drop-in replacement for <b>colorize</b>, but written in C, to be faster and less resource-hungry. The goal was to be fully backwards compatible, yet superior with respect to speed and features.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-a, --argument <i>PLUGIN=ARGUMENTS</i><b></b></b></dt> 
<dd>Use this option to pass <i>ARGUMENTS</i> to the specified <i>PLUGIN</i>. The argument list is whitespace separated.</dd> 
<dt><b>-A, --raw-ansi</b></dt> 
<dd>If one wants to enable raw ANSI color sequences instead of using curses, this option does just that.</dd> 
<dt><b>-c, --color <i>KEY=COLOR</i><b></b></b></dt> 
<dd>Set the color of the keyword <i>KEY</i> to <i>COLOR</i>, like one would do in one of the configuration files.</dd> 
<dt><b>-C, --convert-date</b></dt> 
<dd>Convert unix timestamp to readable date format (in oops and squid logs, for example).</dd> 
<dt><b>-F, --rcfile <i>rcfile</i><b></b></b></dt> 
<dd>Read <i>rcfile</i> as a configuration file upon startup, instead of the default ones.</dd> 
<dt><b>-h, --html</b></dt> 
<dd>Instead of colorising the input onto the console, output it in HTML format instead.</dd> 
<dt><b>-l, --list-plugins</b></dt> 
<dd>List all available (loaded) plugins, along with their type and a short description.</dd> 
<dt><b>-m, --mode <i>mode</i><b></b></b></dt> 
<dd>Change the output mode. Available modes are <i>curses</i>, <i>ansi</i> and <i>html</i>.</dd> 
<dt><b>-o, --options <i>OPTIONS...</i><b></b></b></dt> 
<dd><b>CCZE</b> is able to toggle some of its features with this option. You can toggle the <i>scroll</i>, <i>wordcolor</i>, <i>lookups</i>, and <i>transparent</i> features, or you can fiddle with <i>cssfile</i>. All of these are enabled by default, except <i>cssfile</i>. One can turn them off by prefixing the option with a &quot;no&quot;. <p>With <i>scroll</i>, one can enable or disable scrolling. If the output is not redirected, it is wise to leave it enabled.</p> <p>The <i>wordcolor</i> option makes <b>ccze</b> search for different keywords in unparsed input, and color those too. Since it is quite fast, and makes the output look better, it is recommended to leave this enabled.</p> <p>However, <i>lookups</i> is an option that might be better to disable. When on, <b>ccze</b> will try to look up usernames, service names, and lots of other stuff, which will slow down coloring a great deal. If one is piping a long log through <b>ccze</b>, this option might be turned off to speed up the process.</p> <p>With the <i>transparent</i> option, one can make CCZE treat black background colors as transparent - that means, a black background will appear transparent in a similar X terminal. If turned off, it will appear as black.</p> <p>If <i>cssfile</i> is set, then CCZE will not inline the Cascading Style Sheet information into the outputted HTML, but include a link to the external stylesheet given in this parameter.</p> </dd> 
<dt><b>-p, --plugin <i>PLUGIN</i></b></dt> 
<dd>While the default action is to load all plugins (see the <b>Plugins</b> section below), when this option is present, only the specified plugins will be loaded. If one knows what kind of log will be piped through <b>ccze</b>, using this option may result in a slight speedup.</dd> 
<dt><b>-r, --remove-facility</b></dt> 
<dd>Syslog-ng puts the facility level before log messages. With this switch, these can be cut off.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>PLUGINS</h2>
<p>Different programs have different kind of logs, and every kind of log <b>ccze</b> supports is implemented via a plug-in. They are by default located under <i>/usr/lib/aarch64-linux-gnu/ccze</i> and <i>$HOME/.ccze</i> (so they can be overridden by the user easily).</p>
<p>At the moment, the following modules are bundled with the official release:</p>
<dl> 
<dt><i>apm</i></dt> 
<dd>For coloring apmd's logs.</dd> 
<dt><i>distcc</i></dt> 
<dd>For coloring distccd's logs. (See <i><a href="/docs/linux/man/1-distccd/">distccd</a></i>(1))</dd> 
<dt><i>exim</i></dt> 
<dd>For coloring exim's <i>main.log</i>. (See <i><a href="/docs/linux/man/8-exim/">exim</a></i>(8))</dd> 
<dt><i>fetchmail</i></dt> 
<dd>For coloring fetchmail's log files. (See <i><a href="/docs/linux/man/1-fetchmail/">fetchmail</a></i>(1))</dd> 
<dt><i>ftpstats</i></dt> 
<dd>For coloring ftpStats compatible log files, such as Pure-FTPD's <i>Stats</i> log format.</dd> 
<dt><i>httpd</i></dt> 
<dd>For coloring apache-style <i>access.log</i> and <i>error.log</i> files. (See <i>apache</i>(8)) <p>As a side-effect, all compatible formats, like <i><a href="/docs/linux/man/8-pure-ftpd/">pure-ftpd</a></i>(8)'s common-log format is also supported by this plugin.</p> </dd> 
<dt><i>icecast</i></dt> 
<dd>For coloring <i>icecast/icecast.log</i> and <i>icecast/usage.log</i> files. (See <i>icecast</i>(8))</dd> 
<dt><i>oops</i></dt> 
<dd>For coloring <i>oops/oops.log</i> files.</dd> 
<dt><i>php</i></dt> 
<dd>For coloring <i>php.log</i> files.</dd> 
<dt><i>postfix</i></dt> 
<dd>For coloring postfix logs. (See <i><a href="/docs/linux/man/1-postfix/">postfix</a></i>(1))</dd> 
<dt><i>procmail</i></dt> 
<dd>For coloring procmail's log file. (See <i><a href="/docs/linux/man/1-procmail/">procmail</a></i>(1))</dd> 
<dt><i>proftpd</i></dt> 
<dd>For coloring proftpd's <i>access.log</i> and <i>auth.log</i> files. (See <i><a href="/docs/linux/man/8-proftpd/">proftpd</a></i>(8))</dd> 
<dt><i>squid</i></dt> 
<dd>For coloring squid's <i>access.log</i>, <i>store.log</i> and <i>cache.log</i> files. (See <i><a href="/docs/linux/man/8-squid/">squid</a></i>(8))</dd> 
<dt><i>sulog</i></dt> 
<dd>For coloring <i>sulog</i> files. (See <i><a href="/docs/linux/man/1-su/">su</a></i>(1))</dd> 
<dt><i>super</i></dt> 
<dd>For coloring <i>super.log</i> files. (See <i>super</i>(1))</dd> 
<dt><i>syslog</i></dt> 
<dd>For coloring generic syslog messages. (See <i>syslogd</i>(8))</dd> 
<dt><i>ulogd</i></dt> 
<dd>For coloring ulogd logs.</dd> 
<dt><i>vsftpd</i></dt> 
<dd>For coloring <i>vsftpd.log</i> files. (See <i><a href="/docs/linux/man/8-vsftpd/">vsftpd</a></i>(8))</dd> 
<dt><i>xferlog</i></dt> 
<dd>For coloring <i>xferlog</i> files. (See <i><a href="/docs/linux/man/5-xferlog/">xferlog</a></i>(5))</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/colorizerc</i>, <i>$HOME/.colorizerc</i></dt> 

</dl>
<p>These files are the default configuration files for <b>colorize</b>, and are parsed by <b>ccze</b> for the sake of full compatibility.</p>
<p><i>/etc/cczerc</i>, <i>$HOME/.cczerc</i></p>
<p>This two are the main configuration files, in which one can change the colors used by the program to his liking. See the comments in the beginning of <i>/etc/cczerc</i> for a description on the files' structure.</p><p>If neither of these files exist on your system, consider using the <b>ccze-dump</b> utility in the source tree, which dumps the default color set to standard output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-colorize/">colorize</a></b>(1)</p> <h2>AUTHOR</h2>
<p>ccze was written by Gergely Nagy &lt;algernon@bonehunter.rulez.org&gt;, based on colorize by Istvan Karaszi &lt;colorize@spam.raszi.hu&gt;.</p>
