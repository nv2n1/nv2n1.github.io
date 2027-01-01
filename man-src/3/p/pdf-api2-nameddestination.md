---
title: "PDF::API2::NamedDestination(3)"
name: "pdf-api2-nameddestination"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-nameddestination/"
description: "PDF::API2::NamedDestination – Add named destinations (views) to a PDF"
---

<p>PDF::API2::NamedDestination – Add named destinations (views) to a PDF</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $destination = PDF::API2::NamedDestination-&gt;new($pdf, ...);
</pre>
<p>Creates a new named destination object. If any additional arguments are present, they will be passed to destination().</p> <h3>destination</h3>
<pre>    $destination = $destination-&gt;destination($page, $location, @args);
</pre>
<p>A destination is a particular view of a PDF, consisting of a page object, the location of the window on that page, and possible coordinate and zoom arguments.</p>

<pre>    # The XYZ location takes three arguments
    my $dest1 = PDF::API2::NamedDestination-&gt;new($pdf);
    $dest-&gt;destination($pdf-&gt;open_page(1), 'xyz' =&gt; ($x, $y, $zoom));
    # The Fit location doesn't require any arguments
    my $dest2 = PDF::API2::NamedDestination-&gt;new($pdf);
    $dest-&gt;destination($pdf-&gt;open_page(2), 'fit');
</pre>
<p>The following locations are available:</p>
<ul> <li>xyz ($left, $top, $zoom) <p>Display the page with the coordinates ($left, $top) positioned at the upper-left corner of the window and the contents of the page magnified by the factor $zoom. An &quot;undef&quot; value for any of the arguments specifies that the current value of that argument shall be retained unchanged. A zoom factor of 0 has the same meaning as &quot;undef&quot;.</p> </li> <li>fit <p>Display the page with its contents magnified just enough to fit the entire page within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the page within the window in the other dimension.</p> </li> <li>fith ($top) <p>Display the page with the vertical coordinate $top positioned at the top edge of the window and the contents of the page magnified just enough to fit the entire width of the page within the window. An &quot;undef&quot; value for $top specifies that the current value of that argument shall be retained unchanged.</p> </li> <li>fitv ($left) <p>Display the page with the horizontal coordinate $left positioned at the left edge of the window and the contents of the page magnified just enough to fit the entire height of the page within the window. An &quot;undef&quot; value for $left specifies that the current value of that argument shall be retained unchanged.</p> </li> <li>fitr ($left, $bottom, $right, $top) <p>Display the page with its contents magnified just enough to fit the rectangle specified by the coordinates $left, $bottom, $right, and $top entirely within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the rectangle within the window in the other dimension.</p> </li> <li>fitb <p>Display the page with its contents magnified just enough to fit its bounding box entirely within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the bounding box within the window in the other dimension.</p> </li> <li>fitbh ($top) <p>Display the page with the vertical coordinate $top positioned at the top edge of the window and the contents of the page magnified just enough to fit the entire width of its bounding box within the window. An &quot;undef&quot; value for $top specifies that the current value of that argument shall be retained unchanged.</p> </li> <li>fitbv ($left) <p>Display the page with the horizontal coordinate $left positioned at the left edge of the window and the contents of the page magnified just enough to fit the entire height of its bounding box within the window. An &quot;undef&quot; value for $left specifies that the current value of that argument shall be retained unchanged.</p> </li>
</ul> <h3>goto</h3>
<pre>    $destination = $destination-&gt;goto($page, $location, @args);
</pre>
<p>A go-to action changes the view to a specified destination (page, location, and magnification factor).</p>
<p>Parameters are as described in &quot;destination&quot;.</p> <h3>uri</h3>
<pre>    $destination = $destination-&gt;uri($uri);
</pre>
<p>A URI action indicates that a URI -- typically a web page -- should be launched.</p> <h3>launch</h3>
<pre>    $destination = $destination-&gt;launch($file);
</pre>
<p>A launch action runs an application or opens or prints a document.</p>
<p>$file contains the path to the application to be launched or the document to be opened or printed.</p> <h3>pdf</h3>
<pre>    $destination = $destination-&gt;pdf($file, $page_number, $location, @args);
</pre>
<p>Similar to &quot;goto&quot;, but the destination is in a different PDF file located at $file. $page_number is an integer rather than a page object, and the other parameters are as described in &quot;destination&quot;.</p>
