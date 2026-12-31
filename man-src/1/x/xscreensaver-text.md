---

title: "xscreensaver-text(1)"
name: "xscreensaver-text"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-text/"
description: "xscreensaver-text – prints some text to stdout, for use by screen savers."
---

<p>xscreensaver-text – prints some text to stdout, for use by screen savers.</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-text [--verbose] [--columns N] [--lines N] [--latin1] [--date] [--text STRING] [--file PATH] [--program CMD] [--url URL]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-text</i> script prints out some text for use by various screensavers, according to the options set in the <i>~/.xscreensaver</i> file. This may dump the contents of a file, run a program, or load a URL. The text is reformatted and wrapped as appropriate.</p> <h2>OPTIONS</h2>
<p><i>xscreensaver-text</i> accepts the following options:</p>
<dl> 
<dt><b>--verbose or --v</b></dt> 
<dd>Print diagnostics to stderr. Multiple <i>-v</i> switches increase the amount of output.</dd> 
<dt><b>--columns <i>N</i> or --cols <i>N</i></b></dt> 
<dd>Where to wrap lines; default 72 columns.</dd> 
<dt><b>--lines <i>N</i></b></dt> 
<dd>Truncate output to at most this many lines. Default: unlimited.</dd> 
<dt><b>--latin1</b></dt> 
<dd>Convert any UTF-8 characters in the input to their closest Latin1 equivalent for output.</dd>
</dl>
<p>Command line options may be used to override the settings in the ~/.xscreensaver file:</p>
<dl> 
<dt><b>--date</b></dt> 
<dd>Print the host name and current time.</dd> 
<dt><b>--text <i>STRING</i></b></dt> 
<dd>Print out the given text. It may contain % escape sequences as per <b>strftime</b>(2).</dd> 
<dt><b>--file <i>PATH</i></b></dt> 
<dd>Print the contents of the given file, re-formatting it as per the other options.</dd> 
<dt><b>--program <i>CMD</i></b></dt> 
<dd>Run the given program and print its output, re-formatting it as per the other options.</dd> 
<dt><b>--url <i>URL</i></b></dt> 
<dd>Download and print the contents of the web page. If it contains HTML, RSS, or Atom, it will be converted to plain-text. This re-downloads the document every time it is run.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HTTP_PROXY, HTTPS_PROXY, http_proxy, or https_proxy</b></dt> 
<dd>to get the default proxy host and port.</dd>
</dl> <h2>BUGS</h2>
<p>URLs should be cached, use &quot;If-Modified-Since&quot;, and obey &quot;Expires&quot;.</p> <h2>SEE ALSO</h2>
<p><b>xscreensaver-settings</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>fortune</b>(1), <b>phosphor</b>(6x), <b>apple2</b>(6x), <b>starwars</b>(6x), <b>fontglide</b>(6x), <b>dadadodo</b>(1), <b>webcollage</b>(6x),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2021 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 20-Mar-2005.</p>
