---
title: "Data::Printer::Filter::ContentType(3)"
name: "data-printer-filter-contenttype"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter-contenttype/"
description: "Data::Printer::Filter::ContentType – detect popular (binary) content in strings"
---

<p>Data::Printer::Filter::ContentType – detect popular (binary) content in strings</p> <h2>SYNOPSIS</h2>
<p>In your ".dataprinter" file:</p><pre><code>    filters = ContentType</code></pre><p>You may also customize the look and feel with the following options (defaults shown):</p><pre><code>    filter_contenttype.show_size = 1
    filter_contenttype.size_unit = auto
    # play around with these if you want to print the binary content:
    filter_contenttype.hexdump        = 0
    filter_contenttype.hexdump_size   = 0
    filter_contenttype.hexdump_offset = 0
    filter_contenttype.hexdump_indent = 0
    # you can even customize your themes:
    colors.filter_contenttype         = #ca88dd
    colors.filter_contenttype_hexdump = #ffcb68</code></pre><p>That's it!</p><h2>DESCRIPTION</h2>
<p>This is a filter plugin for Data::Printer that looks for binary strings with signatures from popular file types. If one is detected, instead of the bogus binary dump it will print the content type and the string size.</p>
<p>For example, let's say you've read an image file into $data, maybe from a user upload or from Imager or ImageMagick. If you use Data::Printer with this filter, it will show you something like this:</p>

<pre>    my $data = get_image_content_from_somewhere();
    use DDP; p $data;   # (PNG Image, 32K)
</pre> <h3>hexdump</h3>
<p>If, for whatever reason, you want to inspect the actual content of the binary data, you may set &quot;filter_contenttype.hexdump&quot; to true. This will pretty-print your data in hexadecimal, similar to tools like &quot;hexdump&quot;. Once active, it will print the entire content, but you may limit the size by changing &quot;filter_contenttype.hexdump_size&quot; to any value (unit == bytes), and you can even start from a different position using &quot;filter_contenttype.hexdump_offset&quot;. Set it to a negative value to make your offset relative to the end to the data.</p>
<p>Finally, the default hexdump mode will not indent your content. Since it's a binary dump, we want to get as much terminal space as we can. If you rather have the dump properly indented (relative to your current dump indentation level), just set &quot;filter_contenttype.hexdump_indent&quot; to 1.</p> <h3>Detected Content</h3>
<p>Below are the signatures detected by this filter.</p>
<p><i>Images</i></p>
<ul> <li>PNG</li> <li>JPEG</li> <li>GIF</li> <li>ICO</li> <li>TIFF</li> <li>BMP</li>
</ul>
<p><i>Video</i></p>
<ul> <li>AVI</li> <li>MPEG</li>
</ul>
<p><i>Audio</i></p>
<ul> <li>WAV</li> <li>MP3</li> <li>FLAC</li> <li>OGG</li>
</ul>
<p><i>Documents and Archives</i></p>
<ul> <li>ZIP</li> <li>GZIP</li> <li>BZIP2</li> <li>PDF</li> <li>Binary Executables (ELF and Win32)</li>
</ul>
<p>We don't want this list to grow into a full-blown detection system, and instead just focus on common types. So if you want to contribute with patches or open an issue for a missing type, please make sure you <i>actually have data structures with that content</i> (e.g. you were bit by this in your code and DDP didn't help).</p>
<p>We want to help people debug code, not add content types just for the sake of it :)</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
