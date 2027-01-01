---
title: "Bio::Tools::Signalp::ExtendedSignalp(3)"
name: "bio-tools-signalp-extendedsignalp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-signalp-extendedsignalp/"
description: "Bio::Tools::Signalp::ExtendedSignalp – enhanced parser for Signalp output"
---

<p>Bio::Tools::Signalp::ExtendedSignalp – enhanced parser for Signalp output</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::Signalp::ExtendedSignalp;
 my $params = [qw(maxC maxY maxS meanS D)];
 my $parser = new Bio::Tools::Signalp::ExtendedSignalp(
                                                       -fh      =&gt; $filehandle
                                                       -factors =&gt; $params
                                                      );
 $parser-&gt;factors($params);
 while( my $sp_feat = $parser-&gt;next_feature ) {
       #do something
       #eg
       push @sp_feat, $sp_feat;
 }</code></pre><h2>DESCRIPTION</h2>
<p># Please direct questions and support issues to <i>bioperl-l@bioperl.org</i></p>
<p>Parser module for Signalp.</p>
<p>Based on the EnsEMBL module Bio::EnsEMBL::Pipeline::Runnable::Protein::Signalp originally written by Marc Sohrmann (ms2 a sanger.ac.uk) Written in BioPipe by Balamurugan Kumarasamy (savikalpa a fugu-sg.org) Cared for by the Fugu Informatics team (fuguteam@fugu-sg.org)</p>
<p>You may distribute this module under the same terms as perl itself</p>
<p>Compared to the original SignalP, this method allow the user to filter results out based on maxC maxY maxS meanS and D factor cutoff for the Neural Network (NN) method only. The HMM method does not give any filters with 'YES' or 'NO' as result.</p>
<p>The user must be aware that the filters can only by applied on NN method. Also, to ensure the compatibility with original Signalp parsing module, the user must know that by default, if filters are empty, max Y and mean S filters are automatically used to filter results.</p>
<p>If the used gives a list, then the parser will only report protein having 'YES' for each factor.</p>
<p>This module supports parsing for full, summary and short output form signalp. Actually, full and summary are equivalent in terms of filtering results.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre> Based on the Bio::Tools::Signalp module
 Emmanuel Quevillon &lt;emmanuel.quevillon@versailles.inra.fr&gt;
</pre> <h2>APPENDIX</h2>
<pre> The rest of the documentation details each of the object methods.
 Internal methods are usually preceded with a _
</pre> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = new Bio::Tools::Signalp::ExtendedSignalp();
 Function: Builds a new Bio::Tools::Signalp::ExtendedSignalp object
 Returns : Bio::Tools::Signalp::ExtendedSignalp
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : my $feat = $signalp-&gt;next_feature
 Function: Get the next result feature from parser data
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre> <h3>_filterok</h3>
<pre> Title   : _filterok
 Usage   : my $feat = $signalp-&gt;_filterok
 Function: Check if the factors required by the user are all ok.
 Returns : 1/0
 Args    : hash reference
</pre> <h3>factors</h3>
<pre> Title   : factors
 Usage   : my $feat = $signalp-&gt;factors
 Function: Get/Set the filters required from the user
 Returns : hash
 Args    : array reference
</pre> <h3>_parsed</h3>
<pre> Title   : _parsed
 Usage   : obj-&gt;_parsed()
 Function: Get/Set if the result is parsed or not
 Returns : 1/0 scalar
 Args    : On set 1
</pre> <h3>_parse</h3>
<pre> Title   : _parse
 Usage   : obj-&gt;_parse
 Function: Parse the SignalP result
 Returns :
 Args    :
</pre> <h3>_parse_summary_format</h3>
<pre> Title   : _parse_summary_format
 Usage   : $self-&gt;_parse_summary_format
 Function: Method to parse summary/full format from signalp output
           It automatically fills filtered features.
 Returns :
 Args    :
</pre> <h3>_parse_nn_result</h3>
<pre> Title   : _parse_nn_result
 Usage   : obj-&gt;_parse_nn_result
 Function: Parses the Neuronal Network (NN) part of the result
 Returns : Hash reference
 Args    :
</pre> <h3>_parse_hmm_result</h3>
<pre> Title   : _parse_hmm_result
 Usage   : obj-&gt;_parse_hmm_result
 Function: Parses the Hiden Markov Model (HMM) part of the result
 Returns : Hash reference
 Args    :
</pre> <h3>_parse_short_format</h3>
<pre> Title   : _parse_short_format
 Usage   : $self-&gt;_parse_short_format
 Function: Method to parse short format from signalp output
           It automatically fills filtered features.
 Returns :
 Args    :
</pre> <h3>create_feature</h3>
<pre> Title   : create_feature
 Usage   : obj-&gt;create_feature(\%feature)
 Function: Internal(not to be used directly)
 Returns :
 Args    :
</pre> <h3>seqname</h3>
<pre> Title   : seqname
 Usage   : obj-&gt;seqname($name)
 Function: Internal(not to be used directly)
 Returns :
 Args    :
</pre>
