---
title: "Bio::Tools::Analysis::SimpleAnalysisBase(3)"
name: "bio-tools-analysis-simpleanalysisbase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-analysis-simpleanalysisbase/"
description: "Bio::Tools::Analysis::SimpleAnalysisBase – abstract superclass for SimpleAnalysis implementations"
---

<p>Bio::Tools::Analysis::SimpleAnalysisBase – abstract superclass for SimpleAnalysis implementations</p> <h2>SYNOPSIS</h2>
<pre><code># not to be run directly</code></pre><h2>DESCRIPTION</h2>
<p>This class is a generic implementation of SimpleAnalysisI and should be used as a base class for specific implementations.</p>
<p>Modules implementing SimpleAnalysisBase only need to provide specific <b>_init()</b>, <b>_run()</b> and <b>result()</b> methods, plus any get/set methods for parameters to the analysis program.</p> <h2>SEE ALSO</h2>
<p>Bio::SimpleAnalysisI, Bio::WebAgent</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<p>Richard Adams, Richard.Adams@ed.ac.uk, Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Usage   : $job-&gt;new(...)
 Returns : a new analysis object, 
 Args    : none (but an implementation may choose
           to add arguments representing parameters for the analysis
           program. Each key value of must have a method implemented
           for it in a subclass. A seq () method is provided here as
           this will probably be needed by all sequence analysis programs
</pre> <h3>seq</h3>
<pre> Usage   : $job-&gt;seq()
 Returns : a Bio::PrimarySeqI implementing sequence object, or void
 Args    : None, or a Bio::PrimarySeqI implementing object
</pre> <h3>analysis_name</h3>
<pre>    Usage     : $analysis-&gt;analysis_name();
    Returns   : The analysis name
    Arguments : none
</pre> <h3>analysis_spec</h3>
<pre>    Usage    :  $analysis-&gt;analysis_spec();
    Returns  :  a hash reference to  a hash of analysis parameters. See
                Bio::SimpleAnalysisI for a list of recommended key values.
    Arguments:  none
</pre> <h3>clear</h3>
<pre>    Usage     : $analysis-&gt;clear();
    Returns   : true value on success
    Arguments : none
    Purpose   : to remove raw results from a previous analysis so that
                an analysis can be repeated with different parameters.
</pre> <h3>input_spec</h3>
<pre>    Usage     : $analysis-&gt;input_spec();
    Returns   : a  reference to  an array of  hashes of analysis parameters. See
                Bio::SimpleAnalysisI for a list of recommended key values.
    Arguments : none
</pre> <h3>result_spec</h3>
<pre>    Usage     : $analysis-&gt;result_spec();
    Returns   : a  reference to  a   hashes of resultformats. See
                Bio::SimpleAnalysisI for a list of recommended key values. 
                The key values can be used as parameters to the result() 
                method, the values provide descriptions.
    Arguments : none
</pre>
