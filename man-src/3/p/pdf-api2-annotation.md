---
title: "PDF::API2::Annotation(3)"
name: "pdf-api2-annotation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-annotation/"
description: "PDF::API2::Annotation – Add annotations to a PDF"
---

<p>PDF::API2::Annotation – Add annotations to a PDF</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::API2-&gt;new();
    my $font = $pdf-&gt;font('Helvetica');
    my $page1 = $pdf-&gt;page();
    my $page2 = $pdf-&gt;page();
    my $content = $page1-&gt;text();
    my $message = 'Go to Page 2';
    my $size = 18;
    $content-&gt;distance(1 * 72, 9 * 72);
    $content-&gt;font($font, $size);
    $content-&gt;text($message);
    my $annotation = $page1-&gt;annotation();
    my $width = $content-&gt;text_width($message);
    $annotation-&gt;rect(1 * 72, 9 * 72, 1 * 72 + $width, 9 * 72 + $size);
    $annotation-&gt;link($page2);
    $pdf-&gt;save('sample.pdf');</code></pre><h2>METHODS</h2> <h3>Annotation Types</h3>
<p><i>link</i></p>

<pre>    $annotation = $annotation-&gt;link($destination, $location, @args);
</pre>
<p>Link the annotation to another page in this PDF. $location and @args are optional and set which part of the page should be displayed, as defined in &quot;destination&quot; in PDF::API2::NamedDestination.</p>
<p>$destination can be either a PDF::API2::Page object or the name of a named destination defined elsewhere.</p>
<p><i>url</i></p>

<pre>    $annotation = $annotation-&gt;uri($uri);
</pre>
<p>Launch $uri -- typically a web page -- when the annotation is selected.</p>
<p><i>file</i></p>

<pre>    $annotation = $annotation-&gt;launch($file);
</pre>
<p>Open $file when the annotation is selected.</p>
<p><i>pdf</i></p>

<pre>    $annotation = $annotation-&gt;pdf($file, $dest, $location, @args);
</pre>
<p>Open the PDF file located at $file to the specified destination. $location and @args are optional and set which part of the page should be displayed, as defined in &quot;destination&quot; in PDF::API2::NamedDestination.</p>
<p>$dest can be a page number, or a named destination prefixed with &quot;#&quot;.</p>
<p><i>text</i></p>

<pre>    $annotation = $annotation-&gt;text($text);
</pre>
<p>Define the annotation as a text note with the specified content.</p>
<p><i>movie</i></p>

<pre>    $annotation = $annotation-&gt;movie($filename, $content_type);
</pre>
<p>Embed and link to the movie located at $filename with the specified MIME type.</p> <h3>Common Annotation Attributes</h3>
<p><i>rect</i></p>

<pre>    $annotation = $annotation-&gt;rect($llx, $lly, $urx, $ury);
</pre>
<p>Define the rectangle around the annotation.</p>
<p><i>border</i></p>

<pre>    $annotation = $annotation-&gt;border($h_radius, $v_radius, $width);
</pre>
<p>Define the border style. Defaults to 0, 0, 0 (no border).</p>
<p><i>content</i></p>

<pre>    $annotation = $annotation-&gt;content(@lines);
</pre>
<p>Define the text content of the annotation, if applicable.</p>
<p><i>open</i></p>

<pre>    $annotation = $annotation-&gt;open($boolean);
</pre>
<p>Set the annotation to initially be either open or closed. Only relevant for text annotations.</p>
