---
title: "Bio::Tools::EUtilities::EUtilParameters(3)"
name: "bio-tools-eutilities-eutilparameters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-eutilparameters/"
description: "Bio::Tools::EUtilities::EUtilParameters – Manipulation of NCBI eutil-based parameters for remote database requests."
---

<p>Bio::Tools::EUtilities::EUtilParameters – Manipulation of NCBI eutil-based parameters for remote database requests.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code> # Bio::Tools::EUtilities::EUtilParameters implements Bio::ParameterBaseI
 my @params = (-eutil =&gt; 'efetch',
              db =&gt; 'nucleotide',
              id =&gt; \@ids,
              api_key =&gt; 'mYApiKeyFrOMNCBI',
              email =&gt; 'me@foo.bar',
              retmode =&gt; 'xml');
 my $p = Bio::Tools::EUtilities::EUtilParameters-&gt;new(@params);
 if ($p-&gt;parameters_changed) {
                              # ...
                             } # state information
 $p-&gt;set_parameters(@extra_params); # set new NCBI parameters, leaves others preset
 $p-&gt;reset_parameters(@new_params); # reset NCBI parameters to original state
 $p-&gt;to_string(); # get a URI-encoded string representation of the URL address
 $p-&gt;to_request(); # get an HTTP::Request object (to pass on to LWP::UserAgent)</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::EUtilities::EUtilParameters is-a Bio::ParameterBaseI implementation that allows simple manipulation of NCBI eutil parameters for CGI-based queries. SOAP-based methods may be added in the future.</p>
<p>For simplicity parameters do not require dashes when passed and do not need URI encoding (spaces are converted to '+', symbols encoded, etc). Also, the following extra parameters can be passed to the <b>new()</b> constructor or via <b>set_parameters()</b> or <b>reset_parameters()</b>:</p>

<pre>  eutil - the eutil to be used. The default is 'efetch' if not set.
  correspondence - Flag for how IDs are treated. Default is undef (none).
  history - a Bio::Tools::EUtilities::HistoryI object. Default is undef (none).
</pre>
<p>At this point minimal checking is done for potential errors in parameter passing, though these should be easily added in the future when necessary.</p> <h2>Bio::ParameterBaseI implemented methods</h2> <h3>set_parameters</h3>
<pre> Title   : set_parameters
 Usage   : $pobj-&gt;set_parameters(@params);
 Function: sets the NCBI parameters listed in the hash or array
 Returns : None
 Args    : [optional] hash or array of parameter/values.
 Note    : This sets any parameter passed but leaves previously set data alone.
           In addition to regular eutil-specific parameters, you can set the
           following:
           -eutil    - the eUtil to be used (default 'efetch')
           -history  - pass a HistoryI-implementing object, which
                       sets the WebEnv, query_key, and possibly db and linkname
                       (the latter two only for LinkSets)
           -correspondence - Boolean flag, set to TRUE or FALSE; indicates how
                       IDs are to be added together for elink request where
                       ID correspondence might be needed
                       (default 0)
</pre> <h3>reset_parameters</h3>
<pre> Title   : reset_parameters
 Usage   : resets values
 Function: resets parameters to either undef or value in passed hash
 Returns : none
 Args    : [optional] hash of parameter-value pairs
 Note    : This sets any parameter passed, but resets all others (deletes them).
           In addition to regular eutil-specific parameters, you can set the
           following:
           -eutil    - the eUtil to be used (default 'efetch')
           -history  - pass a HistoryI-implementing object, which
                       sets the WebEnv, query_key, and possibly db and linkname
                       (the latter two only for LinkSets)
           -correspondence - Boolean flag, set to TRUE or FALSE; indicates how
                       IDs are to be added together for elink request where
                       ID correspondence might be needed
                       (default 0)
</pre> <h3>carryover</h3>
<pre> Title    : carryover
 Usage    : $obj-&gt;carryover(qw(email api_key tool db))
 Function : Carries over the designated parameters when using reset_parameters()
 Returns  : a list of carried-over parameters
 Args     : An array reference of parameters to carry over, followed optionally
            by the mode ('add' or 'delete', indicating whether to append to or
            remove the specified values passed in). To clear all values, pass in
            an empty array reference (the mode in this case doesn't matter).
            In addition to the normal eUtil-specific parameters, the following
            additional parameters are allowed:
            -eutil    - the eUtil to be used (default 'efetch')
            -history  - pass a HistoryI-implementing object, which
                       sets the WebEnv, query_key, and possibly db and linkname
                       (the latter two only for LinkSets)
            -correspondence - Boolean flag, set to TRUE or FALSE; indicates how
                       IDs are to be added together for elink request where
                       ID correspondence might be needed
                       (default 0)
 Default  : None (no carried over parameters)
 Status   : NYI (dev in progress, carry on, nothing to see here)
</pre> <h3>request_mode</h3>
<pre> Title    : request_mode
 Usage    : $obj-&gt;request_mode
 Function : get/set the mode for the user agent to use for generating a request
 Returns  : either a preset mode (checked against the eutil) or a best-possible
            option based upon the currently-set parameters
 Args     :
 Status   :
</pre> <h3>parameters_changed</h3>
<pre> Title   : parameters_changed
 Usage   : if ($pobj-&gt;parameters_changed) {...}
 Function: Returns TRUE if parameters have changed
 Returns : Boolean (0 or 1)
 Args    : [optional] Boolean
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : @params = $pobj-&gt;available_parameters()
 Function: Returns a list of the available parameters
 Returns : Array of available parameters (no values)
 Args    : [optional] A string with the eutil name (for returning eutil-specific
           parameters)
</pre> <h3>get_parameters</h3>
<pre> Title   : get_parameters
 Usage   : @params = $pobj-&gt;get_parameters;
           %params = $pobj-&gt;get_parameters;
 Function: Returns list of key/value pairs, parameter =&gt; value
 Returns : Flattened list of key-value pairs. All key-value pairs returned,
           though subsets can be returned based on the '-type' parameter. Data
           originally set as an array ref are returned based on whether the
           '-join_id' flag is set (default is the same array ref).
 Args    : -type : the eutil name (Default: returns all).  Use of '-list'
                    supersedes this
           -list : array ref of specific parameters
           -join_ids : Boolean; join IDs based on correspondence (Default: no join)
</pre> <h2>Implementation-specific to_* methods</h2> <h3>to_string</h3>
<pre> Title   : to_string
 Usage   : $string = $pobj-&gt;to_string;
 Function: Returns string (URL only in this case)
 Returns : String (URL only for now)
 Args    : [optional] 'all'; build URI::https using all parameters
           Default : Builds based on allowed parameters (presence of history data
           or eutil type in %MODE).
 Note    : Changes state of object.  Absolute string
</pre> <h3>to_request</h3>
<pre> Title   : to_request
 Usage   : $uri = $pobj-&gt;to_request;
 Function: Returns HTTP::Request object
 Returns : HTTP::Request
 Args    : [optional] 'all'; builds request using all parameters
           Default : Builds based on allowed parameters (presence of history data
           or eutil type in %MODE).
 Note    : Changes state of object (to boolean FALSE).  Used for CGI-based GET/POST
 TODO    : esearch, esummary, elink now accept POST for batch submission
           (something NCBI apparently allowed but didn't advertise). Should we
           switch most of these to utilize POST instead, or make it dep on the
           number of submitted IDs?
</pre> <h2>Implementation specific-methods</h2> <h3>eutil</h3>
<pre> Title   : eutil
 Usage   : $p-&gt;eutil('efetch')
 Function: gets/sets the eutil for this set of parameters
 Returns : string (eutil)
 Args    : [optional] string (eutil)
 Throws  : '$eutil not supported' if eutil not present
 Note    : This does not reset retmode to the default if called directly.
</pre> <h3>history</h3>
<pre> Title   : history
 Usage   : $p-&gt;history($history);
 Function: gets/sets the history object to be used for these parameters
 Returns : Bio::Tools::EUtilities::HistoryI (if set)
 Args    : [optional] Bio::Tools::EUtilities::HistoryI
 Throws  : Passed something other than a Bio::Tools::EUtilities::HistoryI
 Note    : This overrides WebEnv() and query_key() settings when set.  This
           caches the last history object passed and returns like a Get/Set
</pre> <h3>correspondence</h3>
<pre> Title   : correspondence
 Usage   : $p-&gt;correspondence(1);
 Function: Sets flag for posting IDs for one-to-one correspondence
 Returns : Boolean
 Args    : [optional] boolean value
</pre> <h3>id_file</h3>
<pre> Title   : id_file
 Usage   : $p-&gt;id_file('&lt;foo');
 Function: convenience method; passes in file containing a list of IDs for
           searches (one per line), sets id() to list
 Returns : none
 Args    : either string indicating file to use, a file handle, or an IO::Handle
           object
 Note    : use of this overrides concurrent use of the '-id' parameter when both
           are passed.  The filename is not retained, merely parsed for IDs.
</pre> <h3>url_base_address</h3>
<pre> Title   : url_base_address
 Usage   : $address = $p-&gt;url_base_address();
 Function: Get URL base address
 Returns : String
 Args    : None in this implementation; the URL is fixed
</pre> <h3>set_default_retmode</h3>
<pre> Title   : set_default_retmode
 Usage   : $p-&gt;set_default_retmode();
 Function: sets retmode to default value specified by the eutil() and the value
           in %NCBI_DATABASE (for efetch only) if called
 Returns : none
 Args    : none
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2006-2013 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
