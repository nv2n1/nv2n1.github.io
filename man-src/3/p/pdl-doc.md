---
title: "PDL::Doc(3)"
name: "pdl-doc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-doc/"
description: "PDL::Doc – support for PDL online documentation"
---

<p>PDL::Doc – support for PDL online documentation</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::Doc;
  $onlinedc = PDL::Doc-&gt;new($docfile);
  @match = $onlinedc-&gt;search('m/slice|clump/');</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of online docs for PDL.</p> <h2>Using PDL documentation</h2>
<p>PDL::Doc's main use is in the &quot;help&quot; (synonym &quot;?&quot;) and &quot;apropos&quot; (synonym &quot;??&quot;) commands in the perldl shell. PDL::Doc provides the infrastrucure to index and access PDL's documentation through these commands. There is also an API for direct access to the documentation database (see below).</p>
<p>The PDL doc system is built on Perl's pod (Plain Old Documentation), included inline with each module. The PDL core modules are automatically indexed when PDL is built and installed, and there is provision for indexing external modules as well.</p>
<p>To include your module's pod into the Perl::Doc index, you should follow the documentation conventions below.</p> <h2>PDL documentation conventions</h2>
<p>For a package like PDL that has <i>a lot</i> of functions it is very desirable to have some form of online help to make it easy for users to remind themselves of names, calling conventions and typical usage of the multitude of functions at their disposal. To make it straightforward to extract the relevant information from the POD documentation in source files that make up the PDL distribution certain conventions have been adopted in formatting this documentation.</p>
<p>The first convention says that all documentation for PDL functions appears in the POD section introduced by one of the following:</p>

<pre>  =head1 FUNCTIONS
  =head1 OPERATORS
  =head1 METHODS
  =head1 CONSTRUCTORS
</pre>
<p>If you're documenting an object-oriented interface to a class that your module defines, you should use METHODS and CONSTRUCTORS as appropriate. If you are simply adding functions to PDL, use FUNCTIONS and OPERATORS as appropriate.</p>
<p>Individual functions or methods in these section are introduced by</p>

<pre>  =head2 funcname
</pre>
<p>where signature is the argumentlist for a PP defined function as explained in PDL::PP. Generally, PDL documentation is in valid POD format (see perlpod) but uses the &quot;=for&quot; directive in a special (and non-conformant) way. The &quot;=for&quot; directive is used to flag to the PDL Pod parser that information is following that will be used to generate online help. In the POD standard, &quot;=for&quot; is used to provide information in <i>that</i> paragraph. PDL uses it to signal information is in the <i>following</i> paragraph.</p>
<p>The PDL Pod parser recognises the following &quot;=for&quot; directives:</p>
<dl> 
<dt>Ref</dt> 
<dd>indicates that the one line reference for this function follows, e.g.,  <pre>   =for ref
   Returns an ndarray of lags to parent.
    </pre> </dd> 
<dt>Sig</dt> 
<dd>the signature for the current function follows, e.g.,  <pre>   =for sig
      Signature: (a(n), [o]b(), [t]tmp(n))
    </pre> </dd> 
<dt>Usage</dt> 
<dd>an indication of the possible calling conventions for the current function, e.g.,  <pre>   =for usage
      wpic($pdl,$filename[,{ options... }])
    </pre> </dd> 
<dt>Options</dt> 
<dd>lists options for the current function, e.g.,  <pre>   =for options
      CONVERTER  =&gt; 'ppmtogif',   # explicitly specify pbm converter
      FLAGS      =&gt; '-interlaced -transparent 0',  # flags for converter
      IFORM      =&gt; 'PGM',        # explicitly specify intermediate format
      XTRAFLAGS  =&gt; '-imagename iris', # additional flags to defaultflags
      FORMAT     =&gt; 'PCX',        # explicitly specify output image format
      COLOR      =&gt; 'bw',         # specify color conversion
      LUT        =&gt; $lut,         # use color table information
    </pre> </dd> 
<dt>Example</dt> 
<dd>gives examples of typical usage for the current function:  <pre>   =for example
       wpic $pdl, $file;
       $im-&gt;wpic('web.gif',{LUT =&gt; $lut});
       for (@images) {
         $_-&gt;wpic($name[0],{CONVERTER =&gt; 'ppmtogif'})
       }
    </pre> </dd> 
<dt>Bad</dt> 
<dd>provides information on how the function handles bad values. The documentation under this directive should indicate if this function accepts ndarrays with bad values and under what circumstances this function might return ndarrays with bad values.</dd>
</dl>
<p>The PDL podparser is implemented as a simple state machine. Any of the above &quot;=for&quot; statements switches the podparser into a state where the following paragraph is accepted as information for the respective field (&quot;Ref&quot;, &quot;Usage&quot;, &quot;Opt&quot;, &quot;Example&quot; or &quot;Bad&quot;). Only the text up to the end of the current paragraph is accepted, for example:</p>

<pre>  =for example
         ($x,$y) = $z-&gt;func(1,3);  # this is part of the accepted info
         $x = func($z,0,1);        # this as well
         $x = func($c,$d);         # but this isn't
</pre>
<p>To make the resulting pod documentation also easily digestible for the existing pod filters (pod2man, pod2text, pod2html, etc) the actual textblock of information must be separated from the &quot;=for&quot; directive by at least one blank line. Otherwise, the textblock will be lost in the translation process when the &quot;normal&quot; podformatters are used. The general idea behind this format is that it should be easy to extract the information for online documentation, automatic generation of a reference card, etc but at the same time the documentation should be translated by the standard podformatters without loss of contents (and without requiring any changes in the existing POD format).</p>
<p>The preceding explanations should be further explained by the following example (extracted from PDL/IO/Misc/misc.pd):</p>

<pre>   =head2 rcols()
   =for ref
   Read ASCII whitespaced cols from file into ndarrays efficiently.
   If no columns are specified all are assumed
   Will optionally only process lines matching a pattern.
   Can take file name or *HANDLE.
   =for usage
    Usage: ($x,$y,...) = rcols(*HANDLE|&quot;filename&quot;, [&quot;/pattern/&quot;,$col1, $col2,] ...)
   e.g.,
   =for example
     ($x,$y)    = rcols 'file1'
     ($x,$y,$z) = rcols 'file2', &quot;/foo/&quot;,3,4
     $x = PDL-&gt;rcols 'file1';
   Note: currently quotes are required on the pattern.
</pre>
<p>which is translated by, e.g, the standard &quot;pod2text&quot; converter into:</p>

<pre>  rcols()
    Read ASCII whitespaced cols from file into ndarrays efficiently.
    If no columns are specified all are assumed Will optionally only
    process lines matching a pattern. Can take file name or *HANDLE.
      Usage: ($x,$y,...) = rcols(*HANDLE|&quot;filename&quot;, [&quot;/pattern/&quot;,$col1, $col2,] ...)
    e.g.,
      ($x,$y)    = rcols 'file1'
      ($x,$y,$z) = rcols 'file2', &quot;/foo/&quot;,3,4
      $x = PDL-&gt;rcols 'file1';
    Note: currently quotes are required on the pattern.
</pre>
<p>It should be clear from the preceding example that readable output can be obtained from this format using the standard converters and the reader will hopefully get a feeling how they can easily intersperse the special &quot;=for&quot; directives with the normal POD documentation.</p> <h3>Which directives should be contained in the documentation</h3>
<p>The module documentation should start with the</p>

<pre>  =head1 NAME
  PDL::Modulename -- do something with ndarrays
</pre>
<p>section (as anyway required by &quot;pod2man&quot;) since the PDL podparser extracts the name of the module this function belongs to from that section.</p>
<p>Each function that is <i>not</i> only for internal use by the module should be documented, introduced with the &quot;=head2&quot; directive in the &quot;=head1 FUNCTIONS&quot; section. The only field that every function documented along these lines should have is the <i>Ref</i> field preceding a one line description of its intended functionality (suitable for inclusion in a concise reference card). PP defined functions (see PDL::PP) should have a <i>Sig</i> field stating their signature. To facilitate maintenance of this documentation for such functions the 'Doc' field has been introduced into the definition of &quot;pp_def&quot; (see again PDL::PP) which will take care that name and signature of the so defined function are documented in this way (for examples of this usage see, for example, PDL::Slices. Similarly, the 'BadDoc' field provides a means of specifying information on how the routine handles the presence of bad values: this will be automatically created if &quot;BadDoc&quot; is not supplied, or set to &quot;undef&quot;.</p>
<p>Furthermore, the documentation for each function should contain at least one of the <i>Usage</i> or <i>Examples</i> fields. Depending on the calling conventions for the function under consideration presence of both fields may be warranted.</p>
<p>If a function has options that should be given as a hash reference in the form</p>

<pre>   {Option =&gt; Value, ...}
</pre>
<p>then the possible options (and aproppriate values) should be explained in the textblock following the &quot;=for Opt&quot; directive (see example above and, e.g., PDL::IO::Pic).</p>
<p>It is well possible that some of these conventions appear to be clumsy at times and the author is keen to hear of any suggestions for better alternatives.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $onlinedc = PDL::Doc-&gt;new('file.pdl',[more files]);
</pre> <h3>new_from_hash</h3>
<pre>  $onlinedc = PDL::Doc-&gt;new_from_hash(\%hash);
</pre>
<p>The hash must conform to the 3-level hash format.</p> <h3>addfiles</h3>
<p>add another file to the online database associated with this object.</p> <h3>ensuredb</h3>
<p>Make sure that the database is slurped in</p> <h3>savedb</h3>
<p>save the database (i.e., the hash of PDL symbols) to the file associated with this object. As of 2.105, you <b>must</b> supply the output file.</p> <h3>gethash</h3>
<p>Return the PDL symhash (e.g. for custom search operations). To see what it has stored in it in JSON format:</p>

<pre>  perl -MPDL::Doc -MJSON::PP -e \
    'print encode_json +PDL::Doc-&gt;new(PDL::Doc::find_dbs())-&gt;gethash' |
    json_pp -json_opt pretty,canonical
</pre>
<p>The symhash is a multiply nested hash ref with the following structure:</p>

<pre> $symhash = {
     function_name =&gt; {
             module::name =&gt; {
                  Module =&gt; 'module::name',
                  Sig    =&gt; 'signature string',
                  Bad    =&gt; 'bad documentation string',
                  ...
             },
     },
     function_name =&gt; {
             module::name =&gt; {
                  Module =&gt; 'module::name',
                  Sig    =&gt; 'signature string',
                  Bad    =&gt; 'bad documentation string',
                  ...
             },
     },
 };
</pre>
<p>The three-layer structure is designed to allow the symhash (and the underlying database) to handle functions that have the same name but reside in different module namespaces.</p>
<p>The possible keys for each function/module entry include:</p>

<pre> Module   - module name
 Sig      - signature
 Crossref - the function name for the documentation, if it has multiple
            names (ex: the documentation for zeros is under zeroes)
 Names    - a comma-separated string of all the function's names
 Example  - example text (optional)
 Ref      - one-line reference string
 Opt      - options
 Usage    - short usage explanation
 Bad      - explanation of behavior when it encounters bad values
</pre> <h3>search</h3>
<p>Search a PDL symhash</p>

<pre>  $onldc-&gt;search($regex, $fields [, $sort])
</pre>
<p>Searching is by default case insensitive. Other flags can be given by specifying the regexp in the form &quot;m/regex/ismx&quot; where &quot;/&quot; can be replaced with any other non-alphanumeric character. $fields is an array reference for all hash fields (or simply a string if you only want to search one field) that should be matched against the regex. Valid fields are</p>

<pre>  Name,    # name of the function
  Module,  # module the function belongs to
  Ref,     # the one-line reference description
  Example, # the example for this function
  Opt,     # options
  File,    # the path to the source file these docs have been extracted from
</pre>
<p>If you wish to have your results sorted by function name, pass a true value for $sort.</p>
<p>The results will be returned as an array of triplets in the form</p>

<pre> @results = (
  [funcname, module, {SYMHASH_ENTRY}],
  [funcname, module, {SYMHASH_ENTRY}],
  ...
 );
</pre>
<p>See the example at the end of the documentation to see how you might use this.</p> <h3>scan</h3>
<p>Scan a source file using the PDL podparser to extract information for online documentation</p> <h3>scantree</h3>
<p>Scan whole directory trees for online documentation in &quot;.pm&quot; (module definition) and &quot;*.pod&quot; (general documentation) files (using the File::Find module).</p> <h3>funcdocs</h3>
<p>extract the complete documentation about a function from its source file using the PDL::PodParser filter.</p> <h2>FUNCTIONS</h2> <h3>decodedb</h3>
<pre>  $hash = decodedb($fh, $filename);
</pre>
<p>Decode the 3-level hash out of a saved PDL::Doc database.</p> <h3>merge_hash</h3>
<pre>  merge_hash(\%pdldoc_into, \%pdldoc_from); # for 3-level hash only
</pre>
<p>Merge a 3-level PDL::Doc hash into another one.</p> <h3>encodedb</h3>
<pre>  encodedb($hash, $fh, $outdir);
</pre> <h3>scantext</h3>
<pre>  $hash = scantext($module_text, $filename, $verbose);
</pre>
<p>Scan a single string (intended to be the contents of a file), returning a hash of the functions found therein.</p> <h3>find_dbs</h3>
<p>Find the available doc databases for use by PDL::Doc objects.</p>

<pre>  use PDL::Doc;
  my $onlinedoc = PDL::Doc-&gt;new(PDL::Doc::find_dbs());
</pre> <h3>gen_db</h3>
<pre> use PDL::Doc;
 PDL::Doc::gen_db($db_file, $blib_dir, $script_dir);
</pre>
<p>Generate a &quot;pdldoc&quot; database into the given location, for just the given directories.</p>
<p>Added in 2.106 for the new &quot;pdldoc&quot; scheme of one database file per distribution in a centralised directory. Replaces &quot;add_module&quot;. Used by &quot;pdlpp_postamble&quot; in PDL::Core::Dev.</p> <h3>add_module</h3>
<p>Replaced with PDL::Core::Dev pdldoc_add in 2.106.</p>
<p>As of 2.106, &quot;pdldoc&quot; documentation is stored in one centrally-installed file per distribution. If your distribution is pure-Perl, you need this in your <i>Makefile.PL</i>:</p>

<pre>  use PDL::Core::Dev;
  sub MY::postamble { ::pdldoc_add() }
</pre>
<p>If your distribution already has a &quot;postamble&quot; that calls &quot;pdlpp_postamble&quot; in PDL::Core::Dev, this will be magically done for you.</p> <h2>PDL::DOC EXAMPLE</h2>
<p>Here's an example of how you might use the PDL Doc database in your own code.</p>

<pre>  use PDL::Doc;
  # Find the pdl documentation
  my ($file) = PDL::Doc::find_dbs();
  die &quot;Unable to find docs database!\n&quot; unless defined $file;
  print &quot;Found docs database $file\n&quot;;
  my $pdldoc = PDL::Doc-&gt;new($file);
  # Print the reference line for zeroes:
  print map{$_-&gt;{Ref}} values %{$pdldoc-&gt;gethash-&gt;{zeroes}};
  # Or, if you remember that zeroes is in PDL::Core:
  print $pdldoc-&gt;gethash-&gt;{zeroes}{'PDL::Core'}{Ref};
 # Get info for all the functions whose examples use zeroes
 my @entries = $pdldoc-&gt;search('zeroes','Example',1,1);
 # All the functions that use zeroes in their example:
 print &quot;Functions that use 'zeroes' in their examples include:\n&quot;;
 foreach my $entry (@entries) {
     # Unpack the entry
     my ($func_name, $module, $sym_hash) = @$entry;
     print &quot;$func_name\n&quot;;
 }
 print &quot;\n&quot;;
 #Or, more concisely:
 print map &quot;$_-&gt;[0]\n&quot;, @entries;
 # Let's look at the function 'mpdl'
 @entries = $pdldoc-&gt;search('mpdl', 'Name');
 # I know there's only one:
 my $entry = $entries[0];
 my ($func_name, undef, $sym_hash) = @$entry;
 print &quot;mpdl info:\n&quot;;
 foreach my $key (sort keys %$sym_hash) {
     # Unpack the entry
     print &quot;---$key---\n$sym_hash-&gt;{$key}\n&quot;;
 }
</pre> <h3>Finding Modules</h3>
<p>How can you tell if you've got a module for one of your entries? The Ref entry will begin with 'Module:' if it's a module. In code:</p>

<pre> # Prints:
 #  Module: fundamental PDL functionality and vectorization/broadcasting
 print $pdldoc-&gt;gethash-&gt;{'PDL::Core'}{'PDL::Core'}{Ref}, &quot;\n&quot;
</pre> <h2>BUGS</h2>
<p>Quite a few shortcomings which will hopefully be fixed following discussions on the pdl-devel mailing list.</p> <h2>AUTHOR</h2>
<p>Copyright 1997 Christian Soeller &lt;c.soeller@auckland.ac.nz&gt; and Karl Glazebrook &lt;kgb@aaoepp.aao.gov.au&gt;</p>
<p>Further contributions copyright 2010 David Mertens &lt;dcmertens.perl@gmail.com&gt;</p>
<p>Documentation database restructuring 2019 Derek Lamb</p>
<p>All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
