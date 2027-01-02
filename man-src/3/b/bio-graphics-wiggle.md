---
title: "Bio::Graphics::Wiggle(3)"
name: "bio-graphics-wiggle"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-wiggle/"
description: "Bio::Graphics::Wiggle – Binary storage for dense genomic features"
---

<p>Bio::Graphics::Wiggle -- Binary storage for dense genomic features</p> <h2>SYNOPSIS</h2>
<pre><code> # all positions are 1-based
 my $wig = Bio::Graphics::Wiggle-&gt;new('./test.wig',
                                      $writeable,
                                     { seqid =&gt; $seqid,
                                       start =&gt; $start,
                                       step  =&gt; $step,
                                       min   =&gt; $min,
                                       max   =&gt; $max });
 $wig-&gt;erase;
 my $seqid = $wig-&gt;seqid('new_id');
 my $max   = $wig-&gt;max($new_max);
 my $min   = $wig-&gt;min($new_min);
 my $step  = $wig-&gt;step($new_step);   # data stored at modulus step == 0; all else is blank
 $wig-&gt;set_value($position  =&gt; $value);   # store $value at position
 $wig-&gt;set_values($position =&gt; \@values); # store array of values at position
 $wig-&gt;set_range($start=&gt;$end,$value);    # store the same $value from $start to $end
 my $value  = $wig-&gt;value($position);     # fetch value from position
 my $values = $wig-&gt;values($start,$end);  # fetch range of data from $start to $end
 $wig-&gt;window(100);                       # sample window size
 $wig-&gt;smoothing('mean');                 # when sampling, compute the mean value across sample window
 my $values = $wig-&gt;values($start,$end,$samples);  # fetch $samples data points from $start to $end</code></pre><h2>DESCRIPTION</h2>
<p>IMPORTANT NOTE: This implementation is still not right. See http://genomewiki.ucsc.edu/index.php/Wiggle for a more space-efficient implementation.</p>
<p>This module stores &quot;wiggle&quot; style quantitative genome data for display in a genome browser application. The data for each chromosome (or contig, or other reference sequence) is stored in a single file in the following format:</p>

<pre>  256 byte header
      50 bytes seqid, zero-terminated C string
      4  byte long integer, value of &quot;step&quot; (explained later)
      4  byte perl native float, the &quot;min&quot; value
      4  byte perl native float, the &quot;max&quot; value
      4  byte long integer, value of &quot;span&quot;
      4  byte perl native float, the mean 
      4  byte perl native float, the standard deviation
      2  byte unsigned short, the version number (currently version 0)
      4  byte long integer, sequence start position (in 0-based coordinates)
      null padding to 256 bytes for future use
</pre>
<p>The remainder of the file consists of 8-bit unsigned scaled integer values. This means that all quantitative data will be scaled to 8-bit precision!</p>
<p>For a convenient method of creating Wiggle files from UCSC-type WIG input and creating GFF3 output, please see Bio::Graphics::Wiggle::Loader.</p> <h2>METHODS</h2> <h3>Constructor and Accessors</h3>
<dl> 
<dt>$wig = Bio::Graphics::Wiggle-&gt;new($filename,$writeable,{options})</dt> 
<dd>Open/create a wiggle-format data file:  <pre>  $filename  -- path to the file to open/create
  $writeable -- boolean value indicating whether file is
                writeable. Missing files will only be created
                if $writeable set to a true value. If path is
                empty (undef or empty string) and writeable is true, 
                new() will create a temporary file that will be
                deleted when the object goes out of scope.
  {options}  -- hash ref of the following named options, only valid
                when creating a new wig file with $writeable true.
        option name    description                  default
        -----------    -----                        -------
          seqid        name/id of sequence          empty name
          min          minimum value of data points 0
          max          maximum value of data points 255
          step         interval between data points 1
          span         width of data points         value of &quot;step&quot;
    </pre> <p>The &quot;step&quot; can be used to create sparse files to save space. By default, step is set to 1, in which case a data value will be stored at each base of the sequence. By setting step to 10, then each value is taken to correspond to 10 bp, and the file will be 10x smaller. For example, consider this step 5 data set:</p>  <pre>    1  2  3  4  5  6  7  8  9 10 11 12 13 14
   20  .  .  .  . 60  .  .  .  . 80  .  .  .
    </pre> <p>We have stored the values &quot;20&quot; &quot;60&quot; and &quot;80&quot; at positions 1, 6 and 11, respectively. When retrieving this data, it will appear as if positions 1 through 5 have a value of 20, positions 6-10 have a value of 60, and positions 11-14 have a value of 80. In the data file, we store, positions 1,6,and 11 in adjacent bytes.</p> <p>Note that no locking is performed by this module. If you wish to allow multi-user write access to the databases files, you will need to <b>flock()</b> the files yourself.</p> </dd> 
<dt>$seqid = $wig-&gt;seqid(['new_id'])</dt> 
 
<dt>$max = $wig-&gt;max([$new_max])</dt> 
 
<dt>$min = $wig-&gt;min([$new_min])</dt> 
 
<dt>$step = $wig-&gt;step([$new_step])</dt> 
 
<dt>$span = $wig-&gt;span([$new_span])</dt> 
 
<dt>$mean = $wig-&gt;mean([$new_mean]);</dt> 
 
<dt>$stdev = $wig-&gt;stdev([$new_stdev]);</dt> 
<dd>These accessors get or set the corresponding values. Setting is only allowed if the file was opened for writing. Note that changing the min, max and step after writing data to the file under another parameter set will produce unexpected (and invalid) results, as the existing data is not automatically updated to be consistent.</dd> 
<dt>$trim = $wig-&gt;trim([$new_trim]);</dt> 
<dd>The trim method sets the trimming method, which can be used to trim out extreme values. Three methods are currently supported:  <pre>  none    No trimming
  stdev   Trim 1 standard deviation above and below mean
  stdevN  Trim N standard deviations above and below the mean
    </pre> <p>In &quot;stdevN&quot;, any can be any positive integer.</p> </dd>
</dl> <h3>Setting Data</h3>
<dl> 
<dt>$wig-&gt;set_value($position =&gt; $value)</dt> 
<dd>This method sets the value at $position to $value. If a step&gt;1 is in force, then $position will be rounded down to the nearest multiple of step.</dd> 
<dt>$wig-&gt;set_range($start=&gt;$end, $value)</dt> 
<dd>This method sets the value of all bases between $start and $end to $value, honoring step.</dd> 
<dt>$sig-&gt;set_values($position =&gt; \@values)</dt> 
<dd>This method writes an array of values into the datababase beginning at $position (or the nearest lower multiple of step). If step&gt;1, then values will be written at step intervals.</dd>
</dl> <h3>Retrieving Data</h3>
<dl> 
<dt>$value = $wig-&gt;value($position)</dt> 
<dd>Retrieve the single data item at position $position, or the nearest lower multiple of $step if step&gt;1.</dd> 
<dt>$values = $wig-&gt;values($start=&gt;$end)</dt> 
<dd>Retrieve the values in the range $start to $end and return them as an array ref. Note that you will always get an array of size ($end-$start+1) even if step&gt;1; the data in between the step intervals will be filled in.</dd> 
<dt>$values = $wig-&gt;values($start=&gt;$end,$samples)</dt> 
<dd>Retrieve a sampling of the values between $start and $end. Nothing very sophisticated is done here; the code simply returns the number of values indicated in $samples, smoothed according to the smoothing method selected (default to &quot;mean&quot;), then selected at even intervals from the range $start to $end. The return value is an arrayref of exactly $samples values.</dd> 
<dt>$string = $wig-&gt;export_to_wif($start,$end)</dt> 
 
<dt>$string = $wig-&gt;export_to_wif64($start,$end)</dt> 
<dd>Export the region from start to end in the &quot;wif&quot; format. This data can later be imported into another Bio::Graphics::Wiggle object. The first version returns a binary string. The second version returns a base64 encoded version that is safe for ascii-oriented formata such as GFF3 and XML.</dd> 
<dt>$wig-&gt;import_from_wif($string)</dt> 
 
<dt>$wig-&gt;import_from_wif64($string)</dt> 
<dd>Import a wif format data string into the Bio::Graphics::Wiggle object. The first version expects a binary string. The second version expects a base64 encoded version that is safe for ascii-oriented formata such as GFF3 and XML.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Wiggle::Loader, Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Feature, Bio::Graphics::FeatureFile</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2007 Cold Spring Harbor Laboratory</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
