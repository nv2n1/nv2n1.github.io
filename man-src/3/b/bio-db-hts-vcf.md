---
title: "Bio::DB::HTS::VCF(3)"
name: "bio-db-hts-vcf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-vcf/"
description: "Bio::DB::HTS::VCF – Read VCF/BCF data files"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>AUTHORS</h2>
<p>Rishi Nag &lt;rishi@ebi.ac.uk&gt;, original author.</p>
<p>Alessandro Vullo &quot;&lt;avullo at cpan.org&gt;&quot;, the current developer and maintainer.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::VCF -- Read VCF/BCF data files</p> <h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the HTSlib library for reading variant calls stored in VCF and BCF file databases.</p>
<p>The functions provided are for opening a VCF/BCF file, reading header values, querying specific chromosome intervals and then reading row values.</p>
<p>A sweep set of methods allows running through rows one by one, either backwards or forwards through the file.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::HTS::VCF ;
  ### File Open ###
  my $v = Bio::DB::HTS::VCF-&gt;new( filename =&gt; "/path/to/myfile.vcf.gz" );
  # once the file has been opened, various global values can be read from the header
  my $h = $v-&gt;header();
  $h-&gt;get_seqnames() ;
  $h-&gt;version() ;  # read the VCF file version
  $h-&gt;num_samples() ;
  $h-&gt;get_sample_names() ; #return an array of sample names
  $h-&gt;num_seqnames() ;
  $h-&gt;get_seqnames() ; # return an array of sequence names
  ### Individual rows can be read in and fields accessed ###
  my $row = $v-&gt;next() ;
  # row functions
  $row-&gt;chromosome($h) ;
  $row-&gt;position() ;
  $row-&gt;id() ;
  $row-&gt;num_filters() ;
  $row-&gt;quality() ;
  # retrieve alleles
  my $num_alleles = $row-&gt;num_alleles();
  my $alleles = $row-&gt;get_alleles();
  my $allele_index = 1;
  for my $a (@$alleles) {
    printf( "(%s, %s)\n", $a, $row-&gt;get_variant_type($allele_index++) ) ;
  }
  # query filters
  $row-&gt;has_filter($h,"DP50");
  $row-&gt;has_filter($h,"."); # PASS filter check
  $row-&gt;get_info_type($h, "AF"); # one of "String", "Integer", "Float" or "Flag".
  $info_result = $row-&gt;get_info($h, "NS"); # [3]
  $row-&gt;get_format_type($h, "GT") ; # "String"
  $row-&gt;get_format($h, "DP") ; # [ 1, 8, 5 ]
  ### free memory associated with the row
  Bio::DB::HTS::VCF::Row-&gt;destroy($row);
  ### query specific locations
  my $iter = $v-&gt;query("20:1000000-1231000");
  while (my $result = $iter-&gt;next) {
    print $result-&gt;chromosome($h), $result-&gt;position(), $result-&gt;id(), $result-&gt;num_filters(), $result-&gt;quality(), "\n";
  }</code></pre><h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Opens a VCF/BCF file for reading. If the file is indexed (i.e. tabix for VCF, csi for BCF) the index is opened and used for querying arbitrary locations on the chromosomes.</p>
<dl> 
<dt>$vcf = Bio::DB::HTS::VCF-&gt;new($filepath)</dt> 
<dd>Returns an instance of Bio::DB::HTS::VCF.</dd>
</dl> <h3>&quot;header&quot;</h3>
<p>Returns instance of Bio::DB::HTS::VCF::Header, representing the header of the file.</p>
<dl> 
<dt>$header = $vcf-&gt;<b>header()</b></dt> 

</dl> <h3>&quot;num_variants&quot;</h3>
<p>Returns the number of variants (i.e. rows) of the file.</p>
<dl> 
<dt>$nv = $vcf-&gt;<b>num_variants()</b>;</dt> 

</dl> <h3>&quot;close&quot;</h3>
<p>Close the VCF/BCF file, allocated memory will be released, included the index, if present.</p>
<dl> 
<dt>$vcf-&gt;<b>close()</b></dt> 

</dl> <h3>&quot;next&quot;</h3>
<p>Returns the next row (starting from the first one) read from the file.</p>
<dl> 
<dt>$row = $vcf-&gt;<b>next()</b></dt> 
<dd>Returns an instance of Bio::DB::HTS::VCF::Row or undef if end of file is reached.</dd>
</dl> <h2>Querying an indexed VCF/BCF file</h2>
<p>If the file is indexed, the file can be queried for variants on a specified region. Regions can be specified using either the &quot;chr&quot;, &quot;chr:start&quot; or &quot;chr:start-end&quot; format, with start &lt;= end.</p>
<p>Once an iterator is obtained, individual rows belonging to the result set can be sequentially accessed by iteratively invoking the iterator next method until it returns nothing.</p> <h3>&quot;query&quot;</h3>
<dl> 
<dt>$iterator = $vcf-&gt;query($region);</dt> 
<dd>Returns an instance of Bio::DB::HTS::VCF::Iterator or undef if the chromosome is not found in the index or raises an exception in case the underlying HTSlib library cannot parse the region.</dd>
</dl> <h2>HEADER METHODS</h2>
<p>Once the file has been opened, various global values can be read from the header.</p> <h3>&quot;version&quot;</h3>
<p>Returns the VCF file version, as a string</p>
<dl> 
<dt>$h-&gt;<b>version()</b></dt> 

</dl> <h3>&quot;num_samples&quot;</h3>
<p>Returns the number of samples</p>
<dl> 
<dt>$h-&gt;<b>num_samples()</b></dt> 

</dl> <h3>&quot;get_sample_names&quot;</h3>
<p>Returns the list of sample names</p>
<dl> 
<dt>$sample_names = $h-&gt;<b>get_sample_names()</b></dt> 
<dd>Returns an array ref of strings representing the sample names</dd>
</dl> <h3>&quot;get_seqnames&quot;</h3>
<p>Returns the number of sequence names</p>
<dl> 
<dt>$h-&gt;<b>num_seqnames()</b></dt> 

</dl> <h3>&quot;get_seqnames&quot;</h3>
<p>Returns the list of sequence names</p>
<dl> 
<dt>$h-&gt;<b>get_seqnames()</b></dt> 
<dd>Returns an array ref of strings representing the sequence names</dd>
</dl> <h3>&quot;fmt_text&quot;</h3>
<p>Get header formatted text, as a string</p>
<dl> 
<dt>$h-&gt;<b>fmt_text()</b></dt> 
<dd>Returns the text string representing the content of the header</dd>
</dl> <h2>ROW METHODS</h2>
<p>Individual rows can be read in and fields accessed. To read a row use the next function, which returns a Bio::DB::HTS::VCF::Row instance.</p>
<p>Various fields can then be read from the row object. Some of the functions to read these fields will need the header object supplied.</p>
<dl> 
<dt>$row-&gt;print($header)</dt> 
<dd>Returns a formatted textual representation of the row.</dd> 
<dt>$row-&gt;chromosome($header)</dt> 
 
<dt>$row-&gt;<b>position()</b></dt> 
 
<dt>$row-&gt;<b>id()</b></dt> 
 
<dt>$row-&gt;<b>quality()</b></dt> 
 
<dt>$row-&gt;<b>reference()</b></dt> 

</dl> <h3>Accessing alleles information</h3>
<dl> 
<dt>$row-&gt;<b>num_alleles()</b></dt> 
<dd>Returns the number of alleles</dd> 
<dt>$row-&gt;<b>get_alleles()</b></dt> 
<dd>Returns the alleles as strings in an array ref</dd>
</dl>
<p>The variant type of an allele can be determined using the index of the allele. The index starts from 1 for the first allele:</p>
<dl> 
<dt>$row-&gt;<b>is_snp()</b></dt> 
<dd>Returns a true value if the row refers to a SNP.</dd> 
<dt>$row-&gt;get_variant_type($allele_index)</dt> 
<dd>This will return one of the values as defined in htslib. As of v1.3.1 these are as follows.</dd>
</dl> <dl> 
<dt>VCF_REF 0</dt> 
 
<dt>VCF_SNP 1</dt> 
 
<dt>VCF_MNP 2</dt> 
 
<dt>VCF_INDEL 4</dt> 
 
<dt>VCF_OTHER 8</dt> 

</dl>  <h3>Row filters</h3>
<p>Each row object has filters that may or may not have been applied to it.</p>
<dl> 
<dt>$row-&gt;<b>num_filters()</b></dt> 
<dd>Returns the number of filters of the row.</dd> 
<dt>$row-&gt;has_filter($header, $filter)</dt> 
<dd>Returns 0 if the filter is not present, 1 if it is present. The PASS filter is represented by a dot.</dd>
</dl> <h3>Accessing info fields</h3>
<p>Each row may have additional info fields associated with each allele in the row.</p>
<dl> 
<dt>$row-&gt;get_info_type($header, $info_id)</dt> 
<dd>Returns the type of the info ID as specified in the VCF file header, one of &quot;String&quot;, &quot;Integer&quot;, &quot;Float&quot; or &quot;Flag&quot;.</dd> 
<dt>$row-&gt;get_info($header, $info_id) or $row-&gt;get_info($header)</dt> 
<dd>If an info_id string is passed, returns an array ref of values for that particular info field, one for each allele in the row. If the row does not have an item of that info, or it does not exist in the file, a string &quot;ID_NOT_FOUND&quot; will be returned. <p>Alternatively, the <b>get_info()</b> method can be invoked by just passing the header. In this case, the whole info field is returned organised as a hash ref where keys are the info IDs and values are the info fields for the corresponding ID.</p> </dd>
</dl> <h3>Accessing format fields</h3>
<p>Formats are dealt with similarly to info fields.</p>
<dl> 
<dt>$row-&gt;get_format_type($header, $format_id)</dt> 
<dd>Returns the type of the format ID as specified in the VCF file header, one of &quot;String&quot;, &quot;Integer&quot;, &quot;Float&quot; or &quot;Flag&quot;.</dd> 
<dt>$row-&gt;get_format($header, $format_id) or $row-&gt;get_format($header)</dt> 
<dd>If a format_id string is passed, returns an array ref of values for that particular format ID. If the row does not have an item of that format, or it does not exist in the file, a string &quot;ID_NOT_FOUND&quot; will be returned. <p>Alternatively, the <b>get_format()</b> method can be invoked by just passing the header. In this case, it returns the complete format specification as a hash ref of FORMAT_ID =&gt; [ FORMAT_ID_VALUE, ... ].</p> </dd>
</dl> <h3>Accessing genotypes</h3>
<p>Genotype records are currently returned as a series of integers, across all the samples for the row.</p>
<dl> 
<dt>$row-&gt;get_genotypes($header)</dt> 
<dd>Returns an array reference of integers representing genotype records.</dd>
</dl> <h2>VCF SWEEP OBJECTS</h2>
<p>Open the file and process using sweeps. Note that the two methods maintain pointers that are independant of one another. Using the <b>next_row()</b> will start at the first row in the file and go on to the next row in subsequent reads. This is independant of <b>previous_row()</b> calls. Similarly <b>previous_row()</b> will start at the last row and read backwards. However a call to <b>next_row()</b> is needed beforehand as the read fails otherwise.</p>
<p>At the time of writing there are issues which seem to be due to the underlying HTSlib API calls, so using the <b>next()</b> function is preferable to using sweeps.</p>

<pre>  use Bio::DB::HTS::VCF ;
  my $sweep = Bio::DB::HTS::VCFSweep-&gt;new(filename =&gt; &quot;data/test.vcf.gz&quot;);
  $sweep-&gt;header;
  my $row_forwards = $sweep-&gt;next_row(); #returns first row in file
  my $row_backwards = $sweep-&gt;previous_row(); #returns last row in file
  my $row_forwards = $sweep-&gt;next_row(); # returns second row in file
  my $row_backwards = $sweep-&gt;previous_row(); #returns penultimate row in file
</pre>
