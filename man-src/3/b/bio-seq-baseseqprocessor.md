---
title: "Bio::Seq::BaseSeqProcessor(3)"
name: "bio-seq-baseseqprocessor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-baseseqprocessor/"
description: "Bio::Seq::BaseSeqProcessor – Base implementation for a SequenceProcessor"
---

<p>Bio::Seq::BaseSeqProcessor – Base implementation for a SequenceProcessor</p> <h2>SYNOPSIS</h2>
<pre><code>    # you need to derive your own processor from this one</code></pre><h2>DESCRIPTION</h2>
<p>This provides just a basic framework for implementations of Bio::Factory::SequenceProcessorI.</p>
<p>Essentially what it does is support a parameter to <b>new()</b> to set sequence factory and source stream, and a <b>next_seq()</b> implementation that will use a queue to be filled by a class overriding <b>process_seq()</b>.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Seq::BaseSeqProcessor-&gt;new();
 Function: Builds a new Bio::Seq::BaseSeqProcessor object 
 Returns : an instance of Bio::Seq::BaseSeqProcessor
 Args    : Named parameters. Currently supported are
             -seqfactory  the Bio::Factory::SequenceFactoryI object to use
             -source_stream the Bio::Factory::SequenceStreamI object to
                          which we are chained
</pre> <h2>Bio::Factory::SequenceProcessorI methods</h2> <h3>source_stream</h3>
<pre> Title   : source_stream
 Usage   : $obj-&gt;source_stream($newval)
 Function: Get/set the source sequence stream for this sequence
           processor.
 Example : 
 Returns : A Bio::Factory::SequenceStreamI compliant object
 Args    : on set, new value (a Bio::Factory::SequenceStreamI compliant
           object)
</pre> <h2>Bio::Factory::SequenceStreamI methods</h2> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = stream-&gt;next_seq
 Function: Reads the next sequence object from the stream and returns it.
           This implementation will obtain objects from the source
           stream as necessary and pass them to process_seq() for
           processing. This method will return the objects one at a
           time that process_seq() returns.
 Returns : a Bio::Seq sequence object
 Args    : none
</pre>
<p>See Bio::Factory::SequenceStreamI::next_seq</p> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: Writes the result(s) of processing the sequence object into
           the stream.
           You need to override this method in order not to alter
           (process) sequence objects before output.
 Returns : 1 for success and 0 for error. The method stops attempting
           to write objects after the first error returned from the
           source stream. Otherwise the return value is the value
           returned from the source stream from writing the last
           object resulting from processing the last sequence object
           given as argument.
 Args    : Bio::SeqI object, or an array of such objects
</pre> <h3>sequence_factory</h3>
<pre> Title   : sequence_factory
 Usage   : $seqio-&gt;sequence_factory($seqfactory)
 Function: Get the Bio::Factory::SequenceFactoryI
 Returns : Bio::Factory::SequenceFactoryI
 Args    : none
</pre> <h3>object_factory</h3>
<pre> Title   : object_factory
 Usage   : $obj-&gt;object_factory($newval)
 Function: This is an alias to sequence_factory with a more generic name.
 Example : 
 Returns : a L&lt;Bio::Factory::ObjectFactoryI&gt; compliant object
 Args    : on set, new value (a L&lt;Bio::Factory::ObjectFactoryI&gt; 
           compliant object or undef, optional)
</pre> <h3>close</h3>
<pre> Title   : close
 Usage   :
 Function: Closes the stream. We override this here in order to cascade
           to the source stream.
 Example :
 Returns : 
 Args    : none
</pre> <h2>To be overridden by a derived class</h2> <h3>process_seq</h3>
<pre> Title   : process_seq
 Usage   :
 Function: This is the method that is supposed to do the actual
           processing. It needs to be overridden to do what you want
           it to do.
           Generally, you do not have to override or implement any other
           method to derive your own sequence processor.
           The implementation provided here just returns the unaltered
           input sequence and hence is not very useful other than
           serving as a neutral default processor.
 Example :
 Returns : An array of zero or more Bio::PrimarySeqI (or derived
           interface) compliant object as the result of processing the
           input sequence.
 Args    : A Bio::PrimarySeqI (or derived interface) compliant object
           to be processed.
</pre>
