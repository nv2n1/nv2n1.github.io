---
title: "Tk::Pod(3)"
name: "tk-pod"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod/"
description: "Tk::Pod – Pod browser toplevel widget"
---

<p>Tk::Pod – Pod browser toplevel widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pod
    Tk::Pod-&gt;Dir(@dirs)                 # add dirs to search path for Pod
    $pod = $parent-&gt;Pod(
                -file = &gt; $name,        # search and display Pod for name
                -tree = &gt; $bool         # display pod file tree
                );</code></pre><h2>DESCRIPTION</h2>
<p>Simple Pod browser with hypertext capabilities in a &quot;Toplevel&quot; widget</p> <h2>OPTIONS</h2>
<dl> 
<dt>-tree</dt> 
<dd>Set tree view by default on or off. Default is false.</dd> 
<dt>-exitbutton</dt> 
<dd>Add to the menu an exit entry. This is only useful for standalone pod readers. Default is false. This option can only be set on construction time.</dd>
</dl>
<p>Other options are propagated to the embedded Tk::Pod::Text widget.</p> <h2>BUGS</h2>
<p>If you set &quot;-file&quot; while creating the Pod widget,</p>

<pre>    $parent-&gt;Pod(-tree =&gt; 1, -file =&gt; $pod);
</pre>
<p>then the title will not be displayed correctly. This is because the internal setting of &quot;-title&quot; may override the title setting caused by &quot;-file&quot;. So it is better to configure &quot;-file&quot; separately:</p>

<pre>    $pod = $parent-&gt;Pod(-tree =&gt; 1);
    $pod-&gt;configure(-file =&gt; $pod);
</pre> <h2>SEE ALSO</h2>
<p>Tk::Pod_usage, Tk::Pod::Text, tkpod, perlpod, Gtk2::Ex::PodViewer, Prima::PodView.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;<i>nick@ni-s.u-net.com</i>&gt;</p>
<p>Current maintainer is Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1997-1998 Nick Ing-Simmons. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
