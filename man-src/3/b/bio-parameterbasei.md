---
title: "Bio::ParameterBaseI(3)"
name: "bio-parameterbasei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-parameterbasei/"
description: "Bio::ParameterBaseI – Simple interface class for any parameter-related data such as IDs, database name, program arguments, and other odds and ends."
---

<p>Bio::ParameterBaseI – Simple interface class for any parameter-related data such as IDs, database name, program arguments, and other odds and ends.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Bio::DB::MyParams implements Bio::ParameterBaseI
  @params = (-db   =&gt; 'protein',
             -id   =&gt; \@ids,
             -retmax =&gt; 10);
  $pobj-&gt;Bio::DB::MyDBParams-&gt;new();
  # sets only parameters passed; results in a state change if any parameter
  # passed is new or differs from previously set value
  $pobj-&gt;set_params(@params);
  # reset all parameters (sets to undef); results in a state change
  $pobj-&gt;reset_params();
  # resets parameters to those in %param (sets all others to undef); resets the
  # object state to indicate change.
  $pobj-&gt;reset_params(@params);
  # direct get/set; results in a state change if any parameter passed is new or
  # differs from previously set value
  $pobj-&gt;db('nucleotide');
  @ids = $pobj-&gt;id();
  # retrieve list containing set defined parameters
  %myparams = $pobj-&gt;get_parameters();
  # checks whether the state of the object has changed (i.e. parameter has
  # changed, so on)
  if ($pobj-&gt;parameters_changed) {
     # run new search
  } else {
     # return cached search
  }
  # available parameters
  @params = $pobj-&gt;available_parameters();
  # retrieve string (URI, query, etc); calling to* methods changes object state
  # to indicate data hasn't changed (so future calls to parameters_changed()
  # will return FALSE)
  $query = $pobj-&gt;to_string(); # returns raw string
  $uri = $pobj-&gt;to_uri(); #  returns URI-based object
  $uri = $pobj-&gt;to_my_data_struct(); #  returns implemenation-specific data structure
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This is a class interface which focuses on common parameter-related tasks such as building simple database queries, URI-related requests, program arguments, etc.</p>
<p>Implementing classes use the following ways to set parameters:</p>
<p>1) Create a new instance of a ParameterBaseI-implementing object.</p>

<pre>  $pobj-&gt;Bio::DB::MyParamClass-&gt;new(-db =&gt; 'local', -id =&gt; \@ids);
</pre>
<p>2) Pass the parameters as a hash or array to <b>set_parameters()</b>, which sets the parameters listed in the hash but leaves all others as is.</p>

<pre>  $pobj-&gt;set_parameters(-retmax =&gt; 100, -retstart =&gt; 20);
</pre>
<p>3) Pass the parameters as a hash or array to <b>reset_parameters()</b>, which sets the parameters listed in the hash and resets everything else.</p>

<pre>  $pobj-&gt;reset_parameters(-term =&gt; 'pyrimidine'); # sets db and id to undef
</pre>
<p>4) Pass values using specific getter/setters.</p>

<pre>  $pobj-&gt;id(\@ids); # sets IDs
</pre>
<p>There is no restriction on what one uses to set up individual parameter getter/setters, though there are some other options implemented in BioPerl (for instance, <b>Bio::Root::RootI::_set_from_args()</b>).</p>
<p>A key requirement is there be a way to detect changes in the state of the ParameterBaseI object so that any object with a Bio::ParameterBaseI can decide whether to submit a new request or return cached data. State changes are revealed by the returned values of the <b>parameters_changed()</b> method, which is a simple boolean set to TRUE when the object is first instantiated or parameters have changed.</p>
<p>When retrieving anything using the implementation-specific to_* methods (such as to_query, to_string, to_uri, to_request, etc), the ParameterBaseI object state is set to FALSE to indicate the data has been accessed and indicate reaccessing will retrieve the same value. The observing object can then independently decide whether to rerun the cached query or return a previously cached result.</p>
<p>One can also use indiviual getter/setters to retrieve single parameter values as well as use <b>parameter_hash()</b> to retrieve all of the parameters in one go as a hash. To check which parameters are available use <b>available_parameters()</b>. Args passed to</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@lists.open-bio.org               - General discussion
  http://bioperl.org/Support.html  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web.</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>set_parameters</h3>
<pre> Title   : set_parameters
 Usage   : $pobj-&gt;set_parameters(%params);
 Function: sets the parameters listed in the hash or array
 Returns : None
 Args    : [optional] hash or array of parameter/values.
</pre> <h3>reset_parameters</h3>
<pre> Title   : reset_parameters
 Usage   : resets values
 Function: resets parameters to either undef or value in passed hash
 Returns : none
 Args    : [optional] hash of parameter-value pairs
</pre> <h3>parameters_changed</h3>
<pre> Title   : parameters_changed
 Usage   : if ($pobj-&gt;parameters_changed) {...}
 Function: Returns boolean true (1) if parameters have changed
 Returns : Boolean (0 or 1)
 Args    : [optional] Boolean
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : @params = $pobj-&gt;available_parameters()
 Function: Returns a list of the available parameters
 Returns : Array of parameters
 Args    : [optional, implementation-dependent] string for returning subset of
           parameters
</pre> <h3>get_parameters</h3>
<pre> Title   : get_parameters
 Usage   : %params = $pobj-&gt;get_parameters;
 Function: Returns list of key-value pairs of parameter =&gt; value
 Returns : List of key-value pairs
 Args    : [optional] A string is allowed if subsets are wanted or (if a
           parameter subset is default) 'all' to return all parameters
</pre> <h2>to* methods</h2>
<p>All to_* methods are implementation-specific</p>
