---
title: "Barcode::DataMatrix(3)"
name: "barcode-datamatrix"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-datamatrix/"
description: "Barcode::DataMatrix – Generate data for Data Matrix barcodes"
---

<p>Barcode::DataMatrix – Generate data for Data Matrix barcodes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Barcode::DataMatrix;
    my $data = Barcode::DataMatrix-&gt;new-&gt;barcode('MONKEY');
    for my $row (@$data) {
        print for map { $_ ? "#" : ' ' } @$row;
        print "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to generate data for Data Matrix barcodes. It is primarily useful as a data source for barcode modules that do rendering, such as HTML::Barcode::DataMatrix. You can easily make a version that renders an image, PDF, or anything else.</p> <h2>METHODS</h2> <h3>new (%attributes)</h3>
<p>Instantiate a new Barcode::DataMatrix object. The %attributes hash can take any of the other attributes listed below.</p> <h3>barcode ($text)</h3>
<p>Generate barcode data representing the $text string. This returns an array ref of rows in the data matrix, each containing array refs of cells within that row. The cells are true and false values that represent filled or empty squares.</p>
<p>This can throw an exception if it's unable to generate the barcode data.</p> <h2>ATTRIBUTES</h2> <h3>encoding_mode</h3>
<p>The encoding mode for the data matrix. Can be one of: &quot;AUTO&quot; (default), &quot;ASCII&quot;, &quot;C40&quot;, &quot;TEXT&quot;, &quot;BASE256&quot;, or &quot;NONE&quot;.</p> <h3>size</h3>
<p>The module size for the data matrix. Can be one of: &quot;AUTO&quot; (default), &quot;10x10&quot;, &quot;12x12&quot;, &quot;14x14&quot;, &quot;16x16&quot;, &quot;18x18&quot;, &quot;20x20&quot;, &quot;22x22&quot;, &quot;24x24&quot;, &quot;26x26&quot;, &quot;32x32&quot;, &quot;36x36&quot;, &quot;40x40&quot;, &quot;44x44&quot;, &quot;48x48&quot;, &quot;52x52&quot;, &quot;64x64&quot;, &quot;72x72&quot;, &quot;80x80&quot;, &quot;88x88&quot;, &quot;96x96&quot;, &quot;104x104&quot;, &quot;120x120&quot;, &quot;132x132&quot;, &quot;144x144&quot;, &quot;8x18&quot;, &quot;8x32&quot;, &quot;12x26&quot;, &quot;12x36&quot;, &quot;16x36&quot;, &quot;16x48&quot;.</p> <h3>process_tilde</h3>
<p>Boolean. Set to true to indicate the tilde character &quot;~&quot; is being used to recognize special characters. See this page for more information: &lt;http://www.idautomation.com/datamatrixfaq.html&gt;</p> <h2>AUTHORS</h2>
<p>Mons Anderson &quot;&lt;inthrax@gmail.com&gt;&quot; (GD::Barcode::DataMatrix at &lt;https://github.com/Mons/perl-ex/&gt;, from which this distribution originates)</p>
<p>Mark A. Stratman, &quot;&lt;stratman@gmail.com&gt;&quot;</p>
<p>Paul Cochrane, &lt;https://github.com/paultcochrane&gt;</p> <h2>SOURCE REPOSITORY</h2>
<p>&lt;http://github.com/mstratman/Barcode-DataMatrix&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>HTML::Barcode::DataMatrix</dt> 
 
<dt>&lt;http://grandzebu.net/informatique/codbar-en/datamatrix.htm&gt;</dt> 
 
<dt>&lt;http://www.idautomation.com/datamatrixfaq.html&gt;</dt> 

</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 the AUTHORs listed above.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
