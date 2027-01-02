---
title: "Bio::Biblio::IO(3)"
name: "bio-biblio-io"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-io/"
description: "Bio::Biblio::IO – Handling the bibliographic references"
---

<p>Bio::Biblio::IO – Handling the bibliographic references</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Biblio::IO;
    # getting citations from a file
    $in = Bio::Biblio::IO-&gt;new ('-file' =&gt; 'myfile.xml' ,
                                '-format' =&gt; 'medlinexml');
  # --- OR ---
    # getting citations from a string
    $in = Bio::Biblio::IO-&gt;new ('-data' =&gt; '&lt;MedlineCitation&gt;...&lt;/MedlineCitation&gt;' ,
                                '-format' =&gt; 'medlinexml');
  #--- OR ---
    # getting citations from a string if IO::String is installed
    use IO::String;
    $in = Bio::Biblio::IO-&gt;new ('-fh' =&gt; IO::String-&gt;new ($citation),
                                '-format' =&gt; 'medlinexml');
    $in = Bio::Biblio::IO-&gt;new(-fh =&gt; $io_handle , '-format' =&gt; 'medlinexml');
  #--- OR ---
    # getting citations from any IO handler
    $in = Bio::Biblio::IO-&gt;new('-fh' =&gt; $io_handle ,
                               '-format' =&gt; 'medlinexml');
    # now, having $in, we can read all citations
    while ( my $citation = $in-&gt;next_bibref() ) {
        &amp;do_something_with_citation ($citation);
    }
  #--- OR ---
    # again reading all citation but now a callback defined in your
    # code is used (note that the reading starts already when new()
    # is called)
    $io = Bio::Biblio::IO-&gt;new('-format'   =&gt; 'medlinexml',
                               '-file'     =&gt; $testfile,
                               '-callback' =&gt; \&amp;callback);
    sub callback {
        my $citation = shift;
        print $citation-&gt;{'_identifier'} . "\n";
    }
  #Now, to actually get a citation in an XML format,
  #use I&lt;Bio::Biblio&gt; module which returns an XML string:
    use Bio::Biblio;
    use Bio::Biblio::IO;
    my $xml = Bio::Biblio-&gt;new-&gt;get_by_id ('12368254');
    my $reader = Bio::Biblio::IO-&gt;new ('-data' =&gt; $xml,
                                       '-format' =&gt; 'medlinexml');
    while (my $citation = $reader-&gt;next_bibref()) {
       #... do something here with $citation
       }
  #And, finally, the resulting citation can be received in different
  #output formats:
    $io = Bio::Biblio::IO-&gt;new('-format' =&gt; 'medlinexml',
                               '-result' =&gt; 'raw');
  #--- OR ---
    $io = Bio::Biblio::IO-&gt;new('-format' =&gt; 'medlinexml',
                               '-result' =&gt; 'medline2ref');
  #--- OR ---
    $io = Bio::Biblio::IO-&gt;new('-format' =&gt; 'pubmedxml',
                               '-result' =&gt; 'pubmed2ref');</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Biblio::IO is a handler module for accessing bibliographic citations. The citations can be in different formats - assuming that there is a corresponding module knowing that format in Bio::Biblio::IO directory (e.g. Bio::Biblio::IO::medlinexml). The format (and the module name) is given by the argument <i>-format</i>.</p>
<p>Once an instance of &quot;Bio::Biblio::IO&quot; class is available, the citations can be read by calling repeatedly method <i>next_bibref</i>:</p>

<pre>    while (my $citation = $reader-&gt;next_bibref()) {
       ... do something here with $citation
       }
</pre>
<p>However, this may imply that all citations were already read into the memory. If you expect a huge amount of citations to be read, you may choose a <i>callback</i> option. Your subroutine is specified in the &quot;new()&quot; method and is called everytime a new citation is available (see an example above in SYNOPSIS).</p>
<p>The citations returned by <i>next_bibref</i> or given to your callback routine can be of different formats depending on the argument <i>-result</i>. One result type is <i>raw</i> and it is represented by a simple, not blessed hash table:</p>

<pre>    $io = Bio::Biblio::IO-&gt;new('-result' =&gt; 'raw');
</pre>
<p>What other result formats are available depends on the module who reads the citations in the first place. At the moment, the following ones are available:</p>

<pre>    $io = Bio::Biblio::IO-&gt;new('-result' =&gt; 'medline2ref');
</pre>
<p>This is a default result format for reading citations by the <i>medlinexml</i> module. The &quot;medlinexml&quot; module is again the default one. Which means that you can almost omit arguments (you still need to say where the citations come from):</p>

<pre>    $io = Bio::Biblio::IO-&gt;new('-file' =&gt; 'data/medline_data.xml');
</pre>
<p>Another result format available is for PUBMED citations (which is a super-set of the MEDLINE citations having few more tags):</p>

<pre>    $io = Bio::Biblio::IO-&gt;new('-format' =&gt; 'pubmedxml',
                               '-result' =&gt; 'pubmed2ref',
                               '-data'   =&gt; $citation);
</pre>
<p>Or, because &quot;pubmed2ref&quot; is a default one for PUBMED citations, you can say just:</p>

<pre>    $io = Bio::Biblio::IO-&gt;new('-format' =&gt; 'pubmedxml',
                               '-data'   =&gt; $citation);
</pre>
<p>Both &quot;medline2ref&quot; and &quot;pubmed2ref&quot; results are objects defined in the directory &quot;Bio::Biblio&quot;.</p> <h2>ATTRIBUTES</h2> <h3>fh</h3> <h2>METHODS</h2> <h3>new</h3> <h3>newFh</h3> <h3>next_bibref</h3>
<pre> Usage   : $citation = stream-&gt;next_bibref
 Function: Reads the next citation object from the stream and returns it.
 Returns : a Bio::Biblio::Ref citation object, or something else
           (depending on the '-result' argument given in the 'new()'
           method).
 Args    : none
</pre> <h3>DESTROY</h3> <h3>TIEHANDLE</h3> <h3>READLINE</h3> <h2>INTERNAL METHODS</h2> <h3>_initialize</h3> <h3>_load_format_module</h3>
<pre> Usage   : $class-&gt;_load_format_module ($format)
 Returns : 1 on success, undef on failure
 Args    : 'format' should contain the last part of the
           name of a module who does the real implementation
</pre>
<p>It does (in run-time) a similar thing as</p>

<pre>   require Bio::Biblio::IO::$format
</pre>
<p>It throws an exception if it fails to find and load the module (for example, because of the compilation errors in the module).</p> <h3>_guess_format</h3>
<pre> Usage   : $class-&gt;_guess_format ($filename)
 Returns : string with a guessed format of the input data (e.g. 'medlinexml')
 Args    : a file name whose extension can help to guess its format
</pre>
<p>It makes an expert guess what kind of data are in the given file (but be prepare that $filename may be empty).</p> <h2>SEE ALSO</h2>
<ul> <li>An example script <i>eg/biblio-soap.pl</i> <p>It has many options and its own help. The relevant options to this IO module are &quot;-f&quot; (specifying what file to read) and &quot;-O&quot; (specifying what result format to achieve).</p> </li> <li>OpenBQS home page <p>http://www.ebi.ac.uk/~senger/openbqs/</p> </li> <li>Comments to the Perl client <p>http://www.ebi.ac.uk/~senger/openbqs/Client_perl.html</p> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;senger@ebi.ac.uk&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
