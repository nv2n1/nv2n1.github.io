---
title: "Bio::Graphics::Wiggle::Loader(3)"
name: "bio-graphics-wiggle-loader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-wiggle-loader/"
description: "Bio::Graphics::Wiggle::Loader"
---

<pre><code>  my $loader = Bio::Graphics::Wiggle::Loader-&gt;new('/base/directory/for/wigfiles','wibfilename');
  my $fh = IO::File-&gt;new('uploaded_file.txt');
  $loader-&gt;load($fh);
  my $gff3_file   = $loader-&gt;featurefile('gff3',$method,$source);
  my $featurefile = $loader-&gt;featurefile('featurefile');
  my @features    = $loader-&gt;features();</code></pre><h2>USAGE</h2>
<p>This module loads Bio::Graphics::Wiggle files from source files that use Jim Kent's &quot;WIG&quot; format:</p>
<p>http://genome.ucsc.edu/google/goldenPath/help/wiggle.html</p>
<p>Several data sets can be grouped together in a single WIG source file. The <b>load()</b> method accepts the path to a WIG source file, and will create one or more .wib (&quot;wiggle binary&quot;) databases of quantitative data in the directory indicated when you created the loader. Call the <b>featurefile()</b> method to return a text file in either GFF3 or Bio::Graphics::FeatureFile format, suitable for loading into a gbrowse database.</p> <h3>METHODS</h3>
<dl> 
<dt>$loader = Bio::Graphics::Wiggle::Loader-&gt;new('/base/directory' [,'my_data'])</dt> 
<dd>Create a new loader. The first argument specifies the base directory in which the loaded .wib files will be created. The second argument specifies the base name for the created .wib files, or &quot;track&quot; if not specified.</dd> 
<dt>$loader-&gt;load($fh)</dt> 
<dd>Load the data from a source WIG file opened on a filehandle.</dd> 
<dt>$data = $loader-&gt;featurefile($type [,$method,$source])</dt> 
<dd>Return the data corresponding to a GFF3 or Bio::Graphics::FeatureFile. The returned file will have one feature per WIG track, and a properly formatted &quot;wigfile&quot; attribute that directs Bio::Graphics to the location of the quantitative data. <p>$type is one of &quot;gff3&quot; or &quot;featurefile&quot;. In the case of &quot;gff3&quot;, you may specify an optional method and source for use in describing each feature. In the case of &quot;featurefile&quot;, the returned file will contain GBrowse stanzas that describe a reasonable starting format to display the data.</p> </dd> 
<dt>@features = $loader-&gt;features</dt> 
<dd>Returns one or more Bio::Graphics::Features objects, which can be used to create Bio::Graphics tracks with the wiggle_xyplot (and related) glyphs.</dd> 
<dt>$loader-&gt;<b>allow_sampling</b>(1)</dt> 
<dd>If <b>allow_sampling()</b> is passed a true value, then very large files (more than 5 MB) will undergo a sampling procedure to find their minimum and maximum values and standard deviation. Otherwise, file will be read in its entirety to generate those statistics.</dd>
</dl> <h3>EXTENSIONS</h3>
<p>Several extensions to the WIG format &quot;track&quot; declaration are recognized.</p>
<dl> 
<dt>transform=&lt;transform&gt;</dt> 
<dd>Specify a transform to be performed on all numeric data within this track prior to loading into the binary wig file. Currently, the following three declarations are recognized:  <pre> transform=logtransform y' = 0          for  y == 0
                        y' = log(y)     for  y &gt;  0
                        y' = -log(-y)   for  y &lt;  0
                        
 transform=logsquared  y' = log(y**2) for y != 0
                       y' = 0         for y == 0
            
 transform=none        y' = y   (no transform - the default)
    </pre> </dd> 
<dt>trim=&lt;trim&gt;</dt> 
<dd>Specify a trimming function to be performed on the data prior to scaling. Currently, the following trim functions are recognized:  <pre> trim=stdev1           trim to plus/minus 1 standard deviation of the mean
 trim=stdev2           trim to plus/minus 2 standard deviations of the mean (default)
 trim=stdevN           trim to plus/minus N standard deviations of the mean
 trim=none             no trimming
    </pre> </dd>
</dl>
<p>Example intended track declaration:</p>

<pre> track type=wiggle_0 name=&quot;example&quot; description=&quot;20 degrees, 2 hr&quot;  \
       trim=stdev2 transform=logsquared
</pre> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Wiggle, Bio::Graphics::Glyph::wiggle_xyplot, Bio::Graphics::Glyph::wiggle_density, Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Feature, Bio::Graphics::FeatureFile</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2007 Cold Spring Harbor Laboratory</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
