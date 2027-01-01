---
title: "Tk::DropSite(3)"
name: "tk-dropsite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-dropsite/"
description: "Tk::DropSite – Receive side of Drag & Drop abstraction"
---

<p>Tk::DropSite – Receive side of Drag &amp; Drop abstraction</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk::DropSite qw(...);
 $widget-&gt;DropSite(-entercommand =&gt; ...,
                   -dropcommand  =&gt; ...,
                   -motioncommand  =&gt; ...,
                   -dropcommand  =&gt; ...,
                  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DropSite&quot; creates an object which represents a site on which things may be &quot;Dropped&quot;.</p>
<p>A DropSite provides the following methods:</p>
<dl> 
<dt>$site-&gt;Enter($token,$event)</dt> 
 
<dt>$site-&gt;Leave($token,$event)</dt> 
 
<dt>$site-&gt;Motion($token,$event)</dt> 
 
<dt>$site-&gt;Drop($token,$event)</dt> 

</dl>
