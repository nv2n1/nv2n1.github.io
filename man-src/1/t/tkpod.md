---
title: "tkpod(1)"
name: "tkpod"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkpod/"
description: "tkpod – Perl/Tk Pod browser"
---

<p>tkpod – Perl/Tk Pod browser</p> <h2>SYNOPSIS</h2>
<pre><code>    tkpod   [-tk] [[-no]tree] [-Mblib] [-I dir] [-d|debug] [-s|server]
            [-filedialog module]
            [-f function | -q FAQRegex | directory | name [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>tkpod</b> is a simple Pod browser with hypertext capabilities. Pod (Plain Old Document) is a simple and readable markup language that could be mixed with perl code.</p>
<p>Pods are searched by default in @INC and $ENV{PATH}. Directories listed on the command line or with the <b>-I</b> option are added to the default search path.</p>
<p>For each &quot;name&quot; listed on the command line <b>tkpod</b> tries to find Pod in &quot;name&quot;, &quot;name.pod&quot; and &quot;name.pm&quot; in the search path. For each &quot;name&quot; a new Pod browser window is opened.</p>
<p>If no &quot;name&quot; is listed, then the main &quot;perl&quot; pod is opened instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-tree</b></dt> 
<dd>When specified, &quot;tkpod&quot; will show a tree window with all available Pods on the local host. However, this may be slow on startup, especially first time because there is no cache yet. You can always turn on the tree view with the menu entry 'View' -&gt; 'Pod Tree'.</dd> 
<dt><b>-tk</b></dt> 
<dd>Useful for perl/Tk documentation. When specified it adds all &quot;Tk&quot; subdirectories in @INC to the Pod search path. This way when &quot;Scrolled&quot; is selected in the browser the &quot;Tk/Scrolled&quot; documentation is found.</dd> 
<dt><b>-s</b> or <b>-server</b></dt> 
<dd>Start &quot;tkpod&quot; in server mode. Subsequent calls to &quot;tkpod&quot; (without the <b>-s</b> option) will cause to load the requested Pods into the server program, thus minimizing startup time and memory usage. Note that there is no access control, so this might be a security hole!</dd> 
<dt><b>-Mblib</b></dt> 
<dd>Add the &quot;blib&quot; directories under the current directory to the Pod search path.</dd> 
<dt><b>-I</b> <i>dir</i></dt> 
<dd>Add another directory to the Pod search path. Note that the space is mandatory.</dd> 
<dt><b>-f</b> <i>function</i></dt> 
<dd>Show documentation for <i>function</i>.</dd> 
<dt><b>-q</b> <i>FAQRegex</i></dt> 
<dd>Show the FAQ entry matching <i>FAQRegex</i>.</dd> 
<dt><b>-filedialog</b> <i>module</i></dt> 
<dd>Use an alternative file dialog module, e.g. Tk::FileSelect, Tk::FBox or Tk::PathEntry::Dialog.</dd> 
<dt><b>-d</b> or <b>-debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>-exit</b></dt> 
<dd>Only for internal testing: exit before entering &quot;MainLoop&quot;.</dd>
</dl> <h2>USAGE</h2>
<p>How to navigate with the Pod browser is described in Tk::Pod_usage. It's also accessible via the menu 'Help' -&gt; 'Usage...'.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TKPODPORT</dt> 
<dd>Force a port for tkpod's server mode.</dd> 
<dt>TKPODDIRS</dt> 
<dd>A list of directories (on Unix usually separated by &quot;:&quot;, on Windows by &quot;;&quot;) for additional Pod directories. These directories will appear in the &quot;local dirs&quot; section of the tree view.</dd>
</dl>
<p>See &quot;Environment&quot; in Tk::Pod::Text and &quot;Environment&quot; in Tk::Pod::FindPods for more environment variables.</p> <h2>KNOWN BUGS</h2>
<p>see Tk::Pod::Text</p> <h2>SEE ALSO</h2>
<p>perlpod pod2man pod2text pod2html Tk::Pod Tk::Pod::Text Tk::Pod::Tree</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;<i>nick@ni-s.u-net.com</i>&gt;</p>
<p>Former maintainer: Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt;.</p>
<p>Code currently maintained by Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1997-1998 Nick Ing-Simmons. Copyright (c) 2015 Slaven Rezic. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
