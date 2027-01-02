---
title: "WWWBrowser(3)"
name: "wwwbrowser"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wwwbrowser/"
description: "WWWBrowser – platform independent means to start a WWW browser"
---

<p>WWWBrowser – platform independent means to start a WWW browser</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWWBrowser;
    WWWBrowser::start_browser($url, -oldwindow =&gt; 1);</code></pre><h2>DESCRIPTION</h2> <h3>start_browser($url [, %args])</h3>
<p>Start a web browser with the specified URL. The process is started in background.</p>
<p>The following optional parameters are recognized:</p>
<dl> 
<dt>-oldwindow =&gt; $bool</dt> 
<dd>Normally, the URL is loaded into a new window, if possible. With &quot;-oldwindow&quot; set to a false window, &quot;WWWBrowser&quot; will try to re-use a browser window.</dd> 
<dt>-browser =&gt; $browser</dt> 
<dd>Use (preferebly) the named browser $browser. See &quot;CONFIGURATION&quot; for a some browser specialities. This option will only work for unix.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>For unix, the global variable @WWWBrowser::unix_browsers can be set to a list of preferred web browsers. The following browsers are handled specially:</p>
<dl> 
<dt>lynx, w3m</dt> 
<dd>Text oriented browsers, which are opened in an &quot;xterm&quot;, &quot;kvt&quot; or &quot;gnome-terminal&quot; (if running under X11). If not running under X11, then no background process is started.</dd> 
<dt>kfmclient</dt> 
<dd>Use &quot;openURL&quot; method of kfm.</dd> 
<dt>netscape</dt> 
<dd>Use &quot;-remote&quot; option to re-use a running netscape process, if possible.</dd> 
<dt>_default_gnome</dt> 
<dd>Look into the &quot;~/.gnome/Gnome&quot; configuration file for the right browser.</dd> 
<dt>_default_kde</dt> 
<dd>NYI.</dd>
</dl>
<p>The following variables can be defined globally in the <b>main</b> package:</p>
<dl> 
<dt>$os</dt> 
<dd>Short name of operating system (&quot;win&quot;, &quot;mac&quot; or &quot;unix&quot;).</dd> 
<dt>&amp;status_messages</dt> 
<dd>Error handling function (instead of default &quot;warn&quot;).</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>For Windows, the Win32Util module should be installed in the path.</p> <h2>AUTHOR</h2>
<p>Slaven Rezic &lt;slaven@rezic.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999,2000,2001,2003 Slaven Rezic. All rights reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Win32Util.</p>
