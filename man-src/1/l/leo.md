---
title: "leo(1)"
name: "leo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-leo/"
description: "leo – commandline interface to http://dict.leo.org/."
---

<p>leo – commandline interface to http://dict.leo.org/.</p> <h2>SYNOPSIS</h2>
<pre><code> leo [-slmcfuphdv] [&lt;term&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>leo</b> is a commandline interface to the german/english/french dictionary on http://dict.leo.org/. It supports almost all features which the website supports, plus more.</p>
<p>Results will be printed to the terminal. By default the searched key word will be highlighted (which can be turned off, see below).</p>
<p>To get faster results, <b>leo</b> is able to cache queries if you repeatedly use the same query.</p>
<p><b>leo</b> acts as a standard webbrowser as your mozilla or what so ever does, it connects to the website, exectues the query, parses the HTML result and finally prints it somewhat nicely formatted to the terminal.</p>
<p>As of this writing <b>leo</b> acts as:</p>

<pre> Mozilla/5.0 (Windows; U; Windows NT 5.1; de; rv:1.8.1.9) Gecko/20071025 Firefox/2.0.0.9
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s --spelltolerance</i></dt> 
<dd>Allow spelling errors. <p>Possible values: <b>standard</b>, <b>on</b> or <b>off</b>.</p> <p>Default setting: <b>standard</b>.</p> </dd> 
<dt><i>-m --morphology</i></dt> 
<dd>Provide morphology information. <p>Possible values: <b>standard</b>, <b>none</b> or <b>forcedAll</b>.</p> <p>Default setting: <b>standard</b>.</p> </dd> 
<dt><i>-c --chartolerance</i></dt> 
<dd>Allow umlaut alternatives. <p>Possible values: <b>fuzzy</b>, <b>exact</b> or <b>relaxed</b>.</p> <p>Default: <b>relaxed</b>.</p> </dd> 
<dt><i>-l --language</i></dt> 
<dd>Translation direction. Please note that dict.leo.org always translates either to or from german. <p>The following languages are supported: english, polish, spanish, portuguese russian and chinese.</p> <p>You can specify only the country code, or append <b>de2</b> in order to force translation to german, or preprend <b>de2</b> in order to translate to the other language.</p> <p>Valid examples:</p> <p>ru to or from russian de2pl to polish es2de spanish to german</p> <p>Valid country codes:</p> <p>en english es spanish fr french ru russian pt portuguese pl polish ch chinese</p> <p>Default: <b>en</b>.</p> </dd> 
<dt><i>-n --noescapechars</i></dt> 
<dd>Don't use escapes for highlighting. <p>Default: do highlighting.</p> <p>Controllable via config file too. See below.</p> <p>No highlighting will be used if STDOUT is not connected to a terminal.</p> </dd> 
<dt><i>-f --force</i></dt> 
<dd>Don't use the query cache. <p>Default: use the cache.</p> <p>This option has no effect if <b>use_cache</b> is turned off in the config file.</p> </dd> 
<dt><i>-u --user</i></dt> 
<dd>Specify the http proxy user to use if your proxy requires authentication. Read the 'PROXY' section for more details.</dd> 
<dt><i>-p --passwd</i></dt> 
<dd>Specify the cleartext password to use with http proxy authentication. <p>This is not recommended and just implemented for completeness.</p> </dd> 
<dt><i>-h --help</i></dt> 
<dd>Display this help and exit.</dd> 
<dt><i>-v --version</i></dt> 
<dd>Display version information and exit.</dd> 
<dt><i>-d --debug</i></dt> 
<dd>Enable debugging output (a lot of it, beware!), which will be printed to STDERR. If you find a bug you must supply the debugging output along with your bugreport.</dd>
</dl>
<p><b>term</b> is the key word which you want to translate. If the term contains white spaces quote it using double quotes.</p>
<p>If the <b>term</b> parameter is not specified, <b>leo</b> will read it from STDIN.</p> <h2>CONFIG</h2>
<p><b>leo</b> reads a config file <b>.leo</b> in your home directory if it exists. The following variables are supported:</p>
<dl> 
<dt><i>use_latin</i></dt> 
<dd>Turns on conversion of UTF8 characters to their latin* encoding. <p>Default setting (if not given): <b>yes</b>.</p> </dd> 
<dt><i>use_cache</i></dt> 
<dd>Controls the use of the cache (see later). <p>Possible values: <b>yes</b> or <b>no</b>.</p> <p>Default setting(if not given): <b>yes</b>.</p> <p>If the commandline option <b>-f</b> or <b>--force</b> has been set then the cache will not be used for the query and if for this query exists an entry in the cache it will be removed from it.</p> </dd> 
<dt><i>use_color</i></dt> 
<dd>Controls the use of escape sequences in the terminal output to highlight the key-waord in the result. <p>Possible values: <b>yes</b> or <b>no</b>.</p> <p>Default setting(if not given): <b>yes</b>.</p> <p>You can set this option via commandline too: <b>-n</b> or <b>--noescapechars</b>.</p> <p>The config option has higher precedence.</p> </dd> 
<dt><i>user_agent</i></dt> 
<dd>You may modify the user agent as <b>leo</b> identifies itself on the target site. The default is: <p>User-Agent: Mozilla/5.0 (compatible; Konqueror/3.3.1; X11)</p> </dd>
</dl> <h2>CACHING</h2>
<p><b>leo</b> supports caching of queries for faster results if you repeatedly use the same query. A query consists of the given <b>term</b> (the key word or string) plus the translation option settings.</p>
<p>If you, for example, execute once the following query:</p>
<p>% leo langnase</p>
<p>and somewhere later:</p>
<p>% leo -c exact</p>
<p>then <b>leo</b> will treat the latter query as a different one than the previous one, because <i>dict.leo.org</i> behaves different when different translation options are given.</p> <h2>PROXY</h2>
<p><b>leo</b> can be used with a HTTP proxy service. For this to work, you only have to set the environment variable <b>http_proxy</b>. It has the following format:</p>
<p>PROTO://[USER:PASSWD@]SERVER[:PORT]</p>
<p>The only supported protocol is <b>http</b>. If your proxy works without authentication, you can omit the <b>user:passwd</b> part. If no port is specified, <b>80</b> will be used.</p>
<p>Here is an example (for bash):</p>
<p>export http_proxy=http://172.16.120.120:3128</p>
<p>and an example with authentication credentials:</p>
<p>export http_proxy=http://max:34dwe2@172.16.120.120:3128</p>
<p>As security is always important, I have to warn you, that other users on the same machine can read your environment using the 'ps -e ..' command, so this is not recommended.</p>
<p>The most secure way for proxy authentication is just to specify the server+port with <b>http_proxy</b> but no credentials, and instead use the <b>-u</b> commandline parameter to specify a user (do not use <b>-p</b> to specify the password, this will also be readyble in process listing). In this case, <b>leo</b> will ask you interactively for the password. It will try its best to hide it from being displayed when you type it (as most such routines in other tools do it as well), it this fails (e.g. because you do not have the 'stty' tool installed), the password will be read from STDIN.</p> <h2>FILES</h2>
<p>~/.leo the config file for leo. Not required. ~/.leo-CACHE.db* the cache file.</p> <h2>AUTHOR</h2>
<p>Thomas v.D. &lt;tlinden@cpan.org&gt;</p> <h2>BUGS</h2>
<p><b>leo</b> depends on http://dict.leo.org/. It may break <b>leo</b> if they change something on the site. Therefore be so kind and inform me if you encounter some weird behavior of <b>leo</b>. In most cases it is not a bug of <b>leo</b> itself, it is a website change on http://dict.leo.org/.</p>
<p>In such a case repeat the failed query and use the commandline flag <b>-d</b> (which enables debugging) and send the full output to me, thanks.</p> <h2>COPYRIGHT</h2>
<p><b>leo</b> copyleft 2000-2017 Thomas v.D.. All rights reserved.</p>
<p>http://dict.leo.org/ copyright (c) 1995-2017 LEO Dictionary Team.</p>
<p>The search results returned by <b>leo</b> are based on the work of the people at LEO.org. Thanks for the great work.</p>
<p>Some time ago they told me that they are disagreed with <b>leo</b>, or in other words: from their point of view <b>leo</b> seems to break copyright law in some or another way.</p>
<p>I thought a long time about this, but I must deny this. <b>leo</b> acts as a simple web client, just like mozilla, IE or even lynx are doing. They are providing the service to the public so I use my favorite web browser to make use of it. In fact my favorite browser to view dict.leo.org is <b>leo</b>. There is nothing wrong with that. IMHO.</p>
<p>If you disagree or are asked by the LEO team to stop using <b>leo</b> you may decide this for yourself. I in my case wrote kinda browser, what is not prohibited. At least not today.</p> <h2>VERSION</h2>
<p>This is the manpage for <b>leo</b> version <b>2.01</b>.</p>
