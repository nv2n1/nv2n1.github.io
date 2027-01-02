---
title: "CSS::DOM::MediaList(3)"
name: "css-dom-medialist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-medialist/"
description: "CSS::DOM::MediaList – Medium list class for CSS::DOM"
---

<p>CSS::DOM::MediaList – Medium list class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM;
  $media_list = new CSS::DOM  -&gt;media;
  use CSS::DOM::MediaList;
  $media_list = new MediaList 'screen', 'papyrus';
  @media = @$media_list; # use as array
  $media_list-&gt;mediaText; # returns a string
  $media_list-&gt;mediaText('print, screen'); # change it
  $media_list-&gt;deleteMedium('print');
  $media_list-&gt;appendMedium('tv');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements medium lists for CSS::DOM. It implements the CSSMediaList DOM interface and inherits from CSS::DOM::Array.</p> <h2>METHODS</h2> <h3>DOM Attributes</h3>
<dl> 
<dt>mediaText</dt> 
<dd>A comma-and-space-separated string of the individual media in the list, e.g., 'screen, print'.</dd>
</dl> <h3>DOM Methods</h3>
<dl> 
<dt>deleteMedium ( $name )</dt> 
<dd>Deletes the named medium from the list, or throws an error if it cannot be found.</dd> 
<dt>appendMedium ( $name )</dt> 
<dd>Adds a medium to the end of the list.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Array</p>
