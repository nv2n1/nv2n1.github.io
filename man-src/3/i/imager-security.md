---
title: "Imager::Security(3)"
name: "imager-security"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-security/"
description: "Imager::Security – brief notes on security and image processing"
---

<p>Imager::Security – brief notes on security and image processing</p> <h2>SYNOPSIS</h2>
<pre><code>  # keep abreast of security updates
  apt-get update &amp;&amp; apt-get upgrade
  yum upgrade
  pkgin update &amp;&amp; pkgin upgrade
  # or local equivalent
  # limit memory use
  use Imager;
  # only images that use up to 10MB
  Imager-&gt;set_file_limits(bytes =&gt; 10_000_000);</code></pre><h2>DESCRIPTION</h2>
<p>There's two basic security considerations when dealing with images from an unknown source:</p>
<ul> <li>keeping your libraries up to date</li> <li>limiting the amount of memory used to store images</li>
</ul> <h3>Keeping libraries up to date</h3>
<p>Image file format libraries such as &quot;libpng&quot; or &quot;libtiff&quot; have relatively frequent security updates, keeping your libraries up to date is basic security.</p>
<p>If you're using user supplied fonts, you will need to keep your font libraries up to date too.</p> <h3>Limiting memory used</h3>
<p>With compression, and especially with pointer formats like TIFF, it's possible to store very large images in a relatively small file.</p>
<p>If you're receiving image data from an untrusted source you should limit the amount of memory that Imager can allocate for a read in image file using the set_file_limits() method.</p>

<pre>  Imager-&gt;set_file_limits(bytes =&gt; 10_000_000);
</pre>
<p>You may also want to limit the maximum width and height of images read from files:</p>

<pre>  Imager-&gt;set_file_limits(width =&gt; 10_000, height =&gt; 10_000,
                          bytes =&gt; 10_000_000);
</pre>
<p>This has no effect on images created without a file:</p>

<pre>  # succeeds
  my $image = Imager-&gt;new(xsize =&gt; 10_001, ysize =&gt; 10_001);
</pre>
<p>You can reset to the defaults with:</p>

<pre>  Imager-&gt;set_file_limits(reset =&gt; 1);
</pre> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
