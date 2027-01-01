---
title: "Bio::SeqIO::phd(3)"
name: "bio-seqio-phd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-phd/"
description: "Bio::SeqIO::phd – phd file input/output stream"
---

<p>Bio::SeqIO::phd – phd file input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform .phd files (from Phil Green's phred basecaller) to and from Bio::Seq::Quality objects. The phd format is described in section 10 at this url: http://www.phrap.org/phredphrap/phred.html</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR Chad Matsalla</h2>
<p>Chad Matsalla bioinformatics@dieselwurks.com</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason@bioperl.org Jean-Marc Frigerio, Frigerio@pierroton.inra.fr</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq()
 Usage   : $swq = $stream-&gt;next_seq()
 Function: returns the next phred sequence in the stream
 Returns : Bio::Seq::Quality object
 Args    : NONE
</pre> <h3>write_header</h3>
<pre> Title   : write_header()
 Usage   : $seqio-&gt;write_header()
 Function: Write out the header (BEGIN_COMMENTS .. END_COMMENT) part of a phd file
 Returns : nothing
 Args    : a Bio::Seq::Quality object
 Notes   : These are the comments that reside in the header of a phd file
           at the present time. If not provided by the Bio::Seq::Quality object,
           the following default values will be used:
     CHROMAT_FILE          : $swq-&gt;id()
     ABI_THUMBPRINT        : 0
     PHRED_VERSION         : 0.980904.e
     CALL_METHOD           : phred
     QUALITY_LEVELS        : 99
     TIME                  : &lt;current time&gt;
     TRACE_ARRAY_MIN_INDEX : 0
     TRACE_ARRAY_MAX_INDEX : unknown
     CHEM                  : unknown
     DYE                   : unknown
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq()
 Usage   : $seqio-&gt;write_seq($swq);
 Function: Write out a phd file.
 Returns : Nothing.
 Args    : a Bio::Seq::Quality object
</pre> <h3>attribute</h3>
<pre> Title   : attribute()
 Usage   : swq-&gt;attribute(name[,value]);
 Function: Get/Set the name attribute.
 Returns : a string if 1 param, nothing else.
 Args    : a name or a pair name, value
</pre> <h3>chromat_file</h3>
<pre> Title   : chromat_file
 Usage   : swq-&gt;chromat_file([filename]);
 Function: Get/Set the CHROMAT_FILE attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a filename
</pre> <h3>abi_thumbprint</h3>
<pre> Title   : abi_thumbprint
 Usage   : swq-&gt;abi_thumbprint([value]);
 Function: Get/Set the ABI_THUMBPRINT attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>phred_version</h3>
<pre> Title   : phred_version
 Usage   : swq-&gt;phred_version([value]);
 Function: Get/Set the PHRED_VERSION attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>call_method</h3>
<pre> Title   : call_method
 Usage   : swq-&gt;call_method([value]);
 Function: Get/Set the CALL_METHOD attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>quality_levels</h3>
<pre> Title   : quality_levels
 Usage   : swq-&gt;quality_levels([value]);
 Function: Get/Set the quality_levels attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>trace_array_min_index</h3>
<pre> Title   : trace_array_min_index
 Usage   : swq-&gt;trace_array_min_index([value]);
 Function: Get/Set the trace_array_min_index attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>trace_array_max_index</h3>
<pre> Title   : trace_array_max_index
 Usage   : swq-&gt;trace_array_max_index([value]);
 Function: Get/Set the trace_array_max_index attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>chem</h3>
<pre> Title   : chem
 Usage   : swq-&gt;chem([value]);
 Function: Get/Set the chem attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>dye</h3>
<pre> Title   : dye
 Usage   : swq-&gt;dye([value]);
 Function: Get/Set the dye attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>time</h3>
<pre> Title   : time
 Usage   : swq-&gt;time([value]);
 Function: Get/Set the time attribute.
 Returns : a string if 1 param, nothing else.
 Args    : none or a value
</pre> <h3>touch</h3>
<pre> Title   : touch
 Usage   : swq-&gt;touch();
 Function: Set the time attribute to current time.
 Returns : nothing
 Args    : none
</pre>
