---
title: "Biblio::Isis(3)"
name: "biblio-isis"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-isis/"
description: "Biblio::Isis – Read CDS/ISIS, WinISIS and IsisMarc database"
---

<p>Biblio::Isis – Read CDS/ISIS, WinISIS and IsisMarc database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Isis;
  my $isis = new Biblio::Isis(
        isisdb =&gt; './cds/cds',
  );
  for(my $mfn = 1; $mfn &lt;= $isis-&gt;count; $mfn++) {
        print $isis-&gt;to_ascii($mfn),"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module will read ISIS databases created by DOS CDS/ISIS, WinIsis or IsisMarc. It can be used as perl-only alternative to OpenIsis module which seems to depriciate it's old &quot;XS&quot; bindings for perl.</p>
<p>It can create hash values from data in ISIS database (using &quot;to_hash&quot;), ASCII dump (using &quot;to_ascii&quot;) or just hash with field names and packed values (like &quot;^asomething^belse&quot;).</p>
<p>Unique feature of this module is ability to &quot;include_deleted&quot; records. It will also skip zero sized fields (OpenIsis has a bug in XS bindings, so fields which are zero sized will be filled with random junk from memory).</p>
<p>It also has support for identifiers (only if ISIS database is created by IsisMarc), see &quot;to_hash&quot;.</p>
<p>This module will always be slower than OpenIsis module which use C library. However, since it's written in perl, it's platform independent (so you don't need C compiler), and can be easily modified. I hope that it creates data structures which are easier to use than ones created by OpenIsis, so reduced time in other parts of the code should compensate for slower performance of this module (speed of reading ISIS database is rarely an issue).</p> <h2>METHODS</h2> <h3>new</h3>
<p>Open ISIS database</p>

<pre> my $isis = new Biblio::Isis(
        isisdb =&gt; './cds/cds',
        read_fdt =&gt; 1,
        include_deleted =&gt; 1,
        hash_filter =&gt; sub {
                my ($v,$field_number) = @_;
                $v =~ s#foo#bar#g;
        },
        debug =&gt; 1,
        join_subfields_with =&gt; ' ; ',
 );
</pre>
<p>Options are described below:</p>
<dl> 
<dt>isisdb</dt> 
<dd>This is full or relative path to ISIS database files which include common prefix of &quot;.MST&quot;, and &quot;.XRF&quot; and optionally &quot;.FDT&quot; (if using &quot;read_fdt&quot; option) files. <p>In this example it uses &quot;./cds/cds.MST&quot; and related files.</p> </dd> 
<dt>read_fdt</dt> 
<dd>Boolean flag to specify if field definition table should be read. It's off by default.</dd> 
<dt>include_deleted</dt> 
<dd>Don't skip logically deleted records in ISIS.</dd> 
<dt>hash_filter</dt> 
<dd>Filter code ref which will be used before data is converted to hash. It will receive two arguments, whole line from current field (in $_[0]) and field number (in $_[1]).</dd> 
<dt>debug</dt> 
<dd>Dump a <b>lot</b> of debugging output even at level 1. For even more increase level.</dd> 
<dt>join_subfields_with</dt> 
<dd>Define delimiter which will be used to join repeatable subfields. This option is included to support lagacy application written against version older than 0.21 of this module. By default, it disabled. See &quot;to_hash&quot;.</dd> 
<dt>ignore_empty_subfields</dt> 
<dd>Remove all empty subfields while reading from ISIS file.</dd>
</dl> <h3>count</h3>
<p>Return number of records in database</p>

<pre>  print $isis-&gt;count;
</pre> <h3>fetch</h3>
<p>Read record with selected MFN</p>

<pre>  my $rec = $isis-&gt;fetch(55);
</pre>
<p>Returns hash with keys which are field names and values are unpacked values for that field like this:</p>

<pre>  $rec = {
    '210' =&gt; [ '^aNew York^cNew York University press^dcop. 1988' ],
    '990' =&gt; [ '2140', '88', 'HAY' ],
  };
</pre> <h3>mfn</h3>
<p>Returns current MFN position</p>

<pre>  my $mfn = $isis-&gt;mfn;
</pre> <h3>to_ascii</h3>
<p>Returns ASCII output of record with specified MFN</p>

<pre>  print $isis-&gt;to_ascii(42);
</pre>
<p>This outputs something like this:</p>

<pre>  210   ^aNew York^cNew York University press^dcop. 1988
  990   2140
  990   88
  990   HAY
</pre>
<p>If &quot;read_fdt&quot; is specified when calling &quot;new&quot; it will display field names from &quot;.FDT&quot; file instead of numeric tags.</p> <h3>to_hash</h3>
<p>Read record with specified MFN and convert it to hash</p>

<pre>  my $hash = $isis-&gt;to_hash($mfn);
</pre>
<p>It has ability to convert characters (using &quot;hash_filter&quot;) from ISIS database before creating structures enabling character re-mapping or quick fix-up of data.</p>
<p>This function returns hash which is like this:</p>

<pre>  $hash = {
    '210' =&gt; [
               {
                 'c' =&gt; 'New York University press',
                 'a' =&gt; 'New York',
                 'd' =&gt; 'cop. 1988'
               }
             ],
    '990' =&gt; [
               '2140',
               '88',
               'HAY'
             ],
  };
</pre>
<p>You can later use that hash to produce any output from ISIS data.</p>
<p>If database is created using IsisMarc, it will also have to special fields which will be used for identifiers, &quot;i1&quot; and &quot;i2&quot; like this:</p>

<pre>  '200' =&gt; [
             {
               'i1' =&gt; '1',
               'i2' =&gt; ' '
               'a' =&gt; 'Goa',
               'f' =&gt; 'Valdo D\'Arienzo',
               'e' =&gt; 'tipografie e tipografi nel XVI secolo',
             }
           ],
</pre>
<p>In case there are repeatable subfields in record, this will create following structure:</p>

<pre>  '900' =&gt; [ {
        'a' =&gt; [ 'foo', 'bar', 'baz' ],
  }]
</pre>
<p>Or in more complex example of</p>

<pre>  902   ^aa1^aa2^aa3^bb1^aa4^bb2^cc1^aa5
</pre>
<p>it will create</p>

<pre>  902   =&gt; [
        { a =&gt; [&quot;a1&quot;, &quot;a2&quot;, &quot;a3&quot;, &quot;a4&quot;, &quot;a5&quot;], b =&gt; [&quot;b1&quot;, &quot;b2&quot;], c =&gt; &quot;c1&quot; },
  ],
</pre>
<p>This behaviour can be changed using &quot;join_subfields_with&quot; option to &quot;new&quot;, in which case &quot;to_hash&quot; will always create single value for each subfield. This will change result to:</p>
<p>This method will also create additional field 000 with MFN.</p>
<p>There is also more elaborative way to call &quot;to_hash&quot; like this:</p>

<pre>  my $hash = $isis-&gt;to_hash({
        mfn =&gt; 42,
        include_subfields =&gt; 1,
  });
</pre>
<p>Each option control creation of hash:</p>
<dl> 
<dt>mfn</dt> 
<dd>Specify MFN number of record</dd> 
<dt>include_subfields</dt> 
<dd>This option will create additional key in hash called &quot;subfields&quot; which will have original record subfield order and index to that subfield like this:  <pre>  902   =&gt; [ {
        a =&gt; [&quot;a1&quot;, &quot;a2&quot;, &quot;a3&quot;, &quot;a4&quot;, &quot;a5&quot;],
        b =&gt; [&quot;b1&quot;, &quot;b2&quot;],
        c =&gt; &quot;c1&quot;,
        subfields =&gt; [&quot;a&quot;, 0, &quot;a&quot;, 1, &quot;a&quot;, 2, &quot;b&quot;, 0, &quot;a&quot;, 3, &quot;b&quot;, 1, &quot;c&quot;, 0, &quot;a&quot;, 4],
  } ],
    </pre> </dd> 
<dt>join_subfields_with</dt> 
<dd>Define delimiter which will be used to join repeatable subfields. You can specify option here instead in &quot;new&quot; if you want to have per-record control.</dd> 
<dt>hash_filter</dt> 
<dd>You can override &quot;hash_filter&quot; defined in &quot;new&quot; using this option.</dd>
</dl> <h3>tag_name</h3>
<p>Return name of selected tag</p>

<pre> print $isis-&gt;tag_name('200');
</pre> <h3>read_cnt</h3>
<p>Read content of &quot;.CNT&quot; file and return hash containing it.</p>

<pre>  print Dumper($isis-&gt;read_cnt);
</pre>
<p>This function is not used by module (&quot;.CNT&quot; files are not required for this module to work), but it can be useful to examine your index (while debugging for example).</p> <h3>unpack_cnt</h3>
<p>Unpack one of two 26 bytes fixed length record in &quot;.CNT&quot; file.</p>
<p>Here is definition of record:</p>

<pre> off key        description                             size
  0: IDTYPE     BTree type                              s
  2: ORDN       Nodes Order                             s
  4: ORDF       Leafs Order                             s
  6: N          Number of Memory buffers for nodes      s
  8: K          Number of buffers for first level index s
 10: LIV        Current number of Index Levels          s
 12: POSRX      Pointer to Root Record in N0x           l
 16: NMAXPOS    Next Available position in N0x          l
 20: FMAXPOS    Next available position in L0x          l
 24: ABNORMAL   Formal BTree normality indicator        s
 length: 26 bytes
</pre>
<p>This will fill $self object under &quot;cnt&quot; with hash. It's used by &quot;read_cnt&quot;.</p> <h2>BUGS</h2>
<p>Some parts of CDS/ISIS documentation are not detailed enough to exmplain some variations in input databases which has been tested with this module. When I was in doubt, I assumed that OpenIsis's implementation was right (except for obvious bugs).</p>
<p>However, every effort has been made to test this module with as much databases (and programs that create them) as possible.</p>
<p>I would be very greatful for success or failure reports about usage of this module with databases from programs other than WinIsis and IsisMarc. I had tested this against output of one &quot;isis.dll&quot;-based application, but I don't know any details about it's version.</p> <h2>VERSIONS</h2>
<p>As this is young module, new features are added in subsequent version. It's a good idea to specify version when using this module like this:</p>

<pre>  use Biblio::Isis 0.23
</pre>
<p>Below is list of changes in specific version of module (so you can target older versions if you really have to):</p>
<dl> 
<dt>0.24</dt> 
<dd>Added &quot;ignore_empty_subfields&quot;</dd> 
<dt>0.23</dt> 
<dd>Added &quot;hash_filter&quot; to &quot;to_hash&quot; <p>Fixed bug with documented &quot;join_subfields_with&quot; in &quot;new&quot; which wasn't implemented</p> </dd> 
<dt>0.22</dt> 
<dd>Added field number when calling &quot;hash_filter&quot;</dd> 
<dt>0.21</dt> 
<dd>Added &quot;join_subfields_with&quot; to &quot;new&quot; and &quot;to_hash&quot;. <p>Added &quot;include_subfields&quot; to &quot;to_hash&quot;.</p> </dd> 
<dt>0.20</dt> 
<dd>Added &quot;$isis-&gt;mfn&quot;, support for repeatable subfields and &quot;$isis-&gt;to_hash({ mfn =&gt; 42, ... })&quot; calling convention</dd>
</dl> <h2>AUTHOR</h2>
<pre>        Dobrica Pavlinusic
        CPAN ID: DPAVLIN
        dpavlin@rot13.org
        http://www.rot13.org/~dpavlin/
</pre>
<p>This module is based heavily on code from &quot;LIBISIS.PHP&quot; library to read ISIS files V0.1.1 written in php and (c) 2000 Franck Martin &lt;franck@sopac.org&gt; and released under LGPL.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Biblio::Isis::Manual for CDS/ISIS manual appendix F, G and H which describe file format</p>
<p>OpenIsis web site &lt;http://www.openisis.org&gt;</p>
<p>perl4lib site &lt;http://perl4lib.perl.org&gt;</p>
