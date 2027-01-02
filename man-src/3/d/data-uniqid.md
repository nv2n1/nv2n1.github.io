---
title: "Data::Uniqid(3)"
name: "data-uniqid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-uniqid/"
description: "Data::Uniqid – Perl extension for simple genrating of unique id's"
---

<p>Data::Uniqid – Perl extension for simple genrating of unique id's</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Uniqid qw ( suniqid uniqid luniqid );
  
  $id = suniqid;
  $id = uniqid;
  $id = luniqid;</code></pre><h2>DESCRIPTION</h2>
<p>Data::Uniqid provides three simple routines for generating unique ids. These ids are coded with a Base62 systen to make them short and handy (e.g. to use it as part of a URL).</p>

<pre>  suinqid
    genrates a very short id valid only for the localhost and with a 
    liftime of 1 day
  
  uniqid
    generates a short id valid on the local host 
  luniqid 
    generates a long id valid everywhere and ever
</pre> <h2>AUTHOR</h2>
<p>Mike Wesemann, &amp;lt;mwx@gmx.de&amp;gt;</p> <h2>SEE ALSO</h2>
<p>perl.</p>
