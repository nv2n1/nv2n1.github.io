---
title: "Bio::DB::DBFetch(3)"
name: "bio-db-dbfetch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-dbfetch/"
description: "Bio::DB::DBFetch – Database object for retrieving using the dbfetch script"
---

<p>Bio::DB::DBFetch – Database object for retrieving using the dbfetch script</p> <h2>SYNOPSIS</h2>
<pre><code>  #do not use this module directly</code></pre><h2>DESCRIPTION</h2>
<p>Allows the dynamic retrieval of entries from databases using the dbfetch script at EBI: http://www.ebi.ac.uk/cgi-bin/dbfetch.</p>
<p>In order to make changes transparent we have host type (currently only ebi) and location (defaults to ebi) separated out. This allows later additions of more servers in different geographical locations.</p>
<p>This is a superclass which is called by instantiable subclasses with correct parameters.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email Heikki Lehvaslaiho &lt;heikki-at-bioperl-dot-org&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Routines from Bio::DB::WebDBSeqI</h2> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: returns a HTTP::Request object
 Returns :
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>postprocess_data</h3>
<pre> Title   : postprocess_data
 Usage   : $self-&gt;postprocess_data ( 'type' =&gt; 'string',
                                     'location' =&gt; \$datastr);
 Function: process downloaded data before loading into a Bio::SeqIO
 Returns : void
 Args    : hash with two keys - 'type' can be 'string' or 'file'
                              - 'location' either file location or string
                                           reference containing data
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : my $format = $self-&gt;default_format
 Function: Returns default sequence format for this module
 Returns : string
 Args    : none
</pre> <h2>Bio::DB::DBFetch specific routines</h2> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $seq = $db-&gt;get_Stream_by_id($ref);
  Function: Retrieves Seq objects from the server 'en masse', rather than one
            at a time.  For large numbers of sequences, this is far superior
            than get_Stream_by_[id/acc]().
  Example :
  Returns : a Bio::SeqIO stream object
  Args    : $ref : either an array reference, a filename, or a filehandle
            from which to get the list of unique ids/accession numbers.
</pre>
<p>NOTE: for backward compatibility, this method is also called get_Stream_by_batch.</p> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object
 Args    : version number (as a string)
 Throws  : &quot;version does not exist&quot; exception
</pre> <h3>request_format</h3>
<pre> Title   : request_format
 Usage   : my ($req_format, $ioformat) = $self-&gt;request_format;
           $self-&gt;request_format(&quot;genbank&quot;);
           $self-&gt;request_format(&quot;fasta&quot;);
 Function: Get/Set sequence format retrieval. The get-form will normally not
           be used outside of this and derived modules.
 Returns : Array of two strings, the first representing the format for
           retrieval, and the second specifying the corresponding SeqIO format.
 Args    : $format = sequence format
</pre> <h3>servertype</h3>
<pre> Title   : servertype
 Usage   : my $servertype = $self-&gt;servertype
            $self-&gt;servertype($servertype);
 Function: Get/Set server type
 Returns : string
 Args    : server type string [optional]
</pre> <h3>hostlocation</h3>
<pre> Title   : hostlocation
 Usage   : my $location = $self-&gt;hostlocation()
          $self-&gt;hostlocation($location)
 Function: Set/Get Hostlocation
 Returns : string representing hostlocation
 Args    : string specifying hostlocation [optional]
</pre> <h3>location_url</h3>
<pre> Title   : location
 Usage   : my $url = $self-&gt;location_url()
 Function: Get host url
 Returns : string representing url
 Args    : none
</pre> <h2>Bio::DB::DBFetch routines</h2>
<p>These methods allow subclasses to pass parameters.</p> <h3>hosts</h3>
<pre> Title   : hosts
 Usage   : 
 Function: get/set for host hash 
 Returns : 
 Args    : optional hash
</pre> <h3>formatmap</h3>
<pre> Title   : formatmap
 Usage   : 
 Function: get/set for format hash
 Returns : 
 Args    : optional hash
</pre>
