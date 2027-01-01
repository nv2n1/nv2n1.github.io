---
title: "Bio::Tools::Run::GenericParameters(3)"
name: "bio-tools-run-genericparameters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-run-genericparameters/"
description: "Bio::Tools::Run::GenericParameters – An object for the parameters used to run programs"
---

<p>Bio::Tools::Run::GenericParameters – An object for the parameters used to run programs</p> <h2>SYNOPSIS</h2>
<pre><code>  my $void   = $obj-&gt;set_parameter("parameter_name","parameter_value"); 
  my $value  = $obj-&gt;get_parameter("parameter_name");</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic container to hold the parameters used to run a program. This module may get incorporated into the more generic Bio::Tools::Run framework in bioperl-run distribution.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chad Matsalla</h2>
<p>Email bioinformatics1 at dieselwurks dot com</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_parameter</h3>
<pre> Title   : get_parameter
 Usage   : $parameter_object-&gt;get_parameter($param_name);
 Function: Get the value of a parameter named $param_name
 Returns : A scalar that should be a string
 Args    : A scalar that should be a string
</pre> <h3>set_parameter</h3>
<pre> Title   : set_parameter
 Usage   : $parameter_object-&gt;set_parameter($param_name =&gt; $param_value);
 Function: Set the value of a parameter named $param_name to $param_value
 Returns : Void
 Args    : A hash containing name=&gt;value pairs
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : my @paramnames = $parameter_object-&gt;available_parameters
 Function: Returns the names of the available parameters
 Returns : list of available parameter names
 Args    : none
</pre>
