---
title: "PDF::Builder::NamedDestination(3)"
name: "pdf-builder-nameddestination"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-nameddestination/"
description: "PDF::Builder::NamedDestination – Add named destinations (views) to a PDF"
---

<p>PDF::Builder::NamedDestination – Add named destinations (views) to a PDF</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h3>Usage</h3>
<p>A Named Destination is defined in a PDF which is intended to be the target of a specified Name (string), from within the same PDF, from another PDF, or from a PDF Reader command line (e.g, MyBigPDF.pdf#nameddest=foo). The advantage over going to a specific <i>page</i> is that a Named Destination always points to the same content in the document, even if that location moves around (i.e., to a different page number).</p>
<p>Some Operating Systems support command line invocation (e.g., &gt; MyPDF.pdf#name=bar), and some browsers' PDF readers also support it. &quot;#nameddest=foo&quot; is the most basic form, and if Named Destinations are supported, this form should work. Some readers support the shortcut &quot;#name=foo&quot;, and some even support the bare name: &quot;#foo&quot; (similar to HTML). Named Destination syntax on the command line can vary widely by Reader.</p>
<p>A Named Destination must be unique within a given PDF, and is defined at the top level in the $pdf object. There are often limitations on the length of a Named Destination string (name), including the length of whatever means is used to invoke it (e.g., &quot;#nameddest=foo&quot; takes up 11 characters before you even get to the name 'foo' itself, so if the limit is 32, you're left with perhaps 21 characters for the name itself). Be aware of this, and keep the names as short as reasonably possible. Spaces within a name are not permitted, and allowable punctuation is limited. Consult the PDF documentation for specifics, but A-Z, a-z, 0-9, and '_' (underscore) are generally permitted. Usually names are case-sensitive ('foo' is a different destination than 'Foo').</p>

<pre>    # create a Named Destination 'foo' in this PDF file on page $page
    my $dest = PDF::Builder::NamedDestination-&gt;new($pdf);
    # its action will be to go to this page object $page, and a window within it
    # (various 'fits' can be defined
    $dest-&gt;goto($page, 'xyz', (undef, undef, undef));
    $pdf-&gt;named_destination('Dests', 'foo', $dest);
</pre>
<p>See &quot;named_destination&quot; in PDF::Builder and &quot;Page Fit Options&quot; in PDF::Builder::Docs for information on named destinations.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $dest = PDF::Builder::NamedDestination-&gt;new($pdf)
    $dest = PDF::Builder::NamedDestination-&gt;new($pdf, @args)
</pre>

<p>Creates a new named destination object. Any optional additional arguments will be passed on to destination processing for &quot;goto&quot;.</p>
<pre>    $dest = PDF::Builder::NamedDestination-&gt;new($pdf, $page, 'xyz', 0,700, 1.5);
</pre>
<p>This will create a Named Destination which goes to (&quot;goto&quot;) page object $page, with fit XYZ at position 0,700 and zoom factor 1.5.</p>
<p>It is possible to then call `<b>goto()</b>` to override the `<b>new()</b>` defined <i>fit</i>:</p>

<pre>    $dest-&gt;goto($page, 'fitb'); # overrides XYZ fit
</pre>
<p>If you did <b>not</b> give <i>fit</i> options in the `<b>new()</b>` call (just `$pdf`), it will be necessary to call `<b>goto()</b>` with <i>fit</i> settings, anyway:</p>

<pre>    $dest = PDF::Builder::NamedDestination-&gt;new($pdf);
    $dest-&gt;goto($page, 'fit');
</pre>
<p>Finally, however you created the Named Destination, its action, and its page fit, you need to tell the system to insert an entry into the Named Destination directory:</p>

<pre>    $pdf-&gt;named_destination('Dests', &quot;foo&quot;, $dest);
</pre>
<p>This is where you actually <i>name</i> the destination. Consult &quot;named_destination&quot; in PDF::Builder and &quot;Page Fit Options&quot; in PDF::Builder::Docs for more information.</p> <h3>Target Destinations</h3>
<p>Note that the usual practice for a Named Destination, invoked when the PDF is opened with a Named Destination specified, is to <i>goto</i> a point in the document. It is <i>possible</i>, though unusual, to go to a point in another document (pdf()), launch a local application (launch()), or launch a web browser (uri()).</p>
<p>The only &quot;options&quot; supported for &quot;goto&quot; and &quot;pdf&quot; are if you wish to give the location and its arguments (data) in the form of a hash element (anonymous array if more than one value). Unlike Annotation's &quot;action&quot; methods (&quot;goto&quot;, &quot;pdf&quot;, &quot;uri&quot;, and &quot;launch&quot;), there is no defining a &quot;click area&quot; (button) for the user interaction; thus, no <b>rect</b>, <b>border</b>, or <b>color</b> entries are recognized in NamedDestination. Any found will be ignored.</p>
<p>See &quot;Page Fit Options&quot; in PDF::Builder::Docs for a listing of the available locations and their syntax.</p>
<p>&quot;xyz&quot; is the <b>default</b> fit setting, with position (left and top) and zoom all the same as the calling page's.</p>
<p><i>goto, link</i></p>

<pre>    $dest-&gt;goto($page, $location, @args)  # preferred
    $dest-&gt;goto($page, %opts)  # opts including location and data
</pre>

<p>A go-to (link) action changes the view to a specified destination (page object, location code, and various pieces of data for it). This is a jump <i>within</i> the current PDF document (<b>internal</b>), and is the usual way of doing things.</p><p><b>Alternate name:</b> &quot;link&quot;</p>
<p>Originally this method was &quot;link&quot;, but PDF::API2 changed the name to &quot;goto&quot;, to match the internal PDF command &quot;GoTo&quot;. &quot;link&quot; is retained for compatibility.</p>
<p><b>Notes:</b> &quot;goto&quot; is a reserved Perl keyword (go to a label), so take care when using this in code that the Perl interpreter doesn't see this as a Perl 'goto'. If you receive an error message about a &quot;missing label&quot; or something equally puzzling, this may have happened. &quot;link&quot; is a built-in Perl function (Unix &quot;ln&quot; style command), so take care when using this code that the Perl interpreter doesn't see this as a Perl 'link' call (e.g., error message about &quot;not enough arguments for link&quot;).</p> <p><i>pdf, pdf_file, pdfile</i></p>

<pre>    $dest-&gt;pdf($pdffile, $page_number, $location, @args) # preferred
    $dest-&gt;pdf($pdffile, $page_number, %opts) # location is a hash element
</pre>

<p>Defines the destination as an <b>external</b> PDF-file with filepath $pdffile, on page $page_number (numeric value), and either options %opts (location/fit =&gt; any data for it as a scalar or anonymous array) or one of two formats: an array of location/fit string and any data for it, or a location/fit string and an array with any data needed for it.</p><p>To go to a Named Destination and then immediately jump to a point in another PDF document is unusual, but possible.</p>
<p><b>Alternate names:</b> &quot;pdf_file&quot; and &quot;pdfile&quot;</p>
<p>Originally this method was &quot;pdfile&quot;, and had been earlier renamed to &quot;pdf_file&quot;, but PDF::API2 changed the name to &quot;pdf&quot;. &quot;pdfile&quot; and &quot;pdf_file&quot; are retained for compatibility.</p> <p><i>uri, url</i></p>

<pre>    $dest-&gt;uri($url)
</pre>

<p>Defines the destination as launch-url (typically a web page) with uri $url. There are no options available.</p><p>To go to a Named Destination and then immediately launch a web browser is unusual, but possible.</p>
<p><b>Alternate name:</b> &quot;url&quot;</p>
<p>Originally this method was &quot;url&quot;, but PDF::API2 changed the name to &quot;uri&quot; to match the PDF command. &quot;url&quot; is retained for compatibility.</p> <p><i>launch, file</i></p>

<pre>    $dest-&gt;launch($file)
</pre>

<p>Defines the destination as launch-file with filepath $file and page-fit options %opts. The target application is run. Note that this is <b>not</b> a PDF <i>or</i> a browser file -- it is a usually a local application, such as a text editor or photo viewer. There are no options available.</p><p>To go to a Named Destination and then immediately launch a local application is unusual, but possible.</p>
<p><b>Alternate name:</b> &quot;file&quot;</p>
<p>Originally this method was &quot;file&quot;, but PDF::API2 changed the name to &quot;launch&quot; to match the PDF command. &quot;file&quot; is retained for compatibility.</p>
