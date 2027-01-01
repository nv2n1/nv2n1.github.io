---
title: "Bio::Tools::Run::AnalysisFactory(3)"
name: "bio-tools-run-analysisfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-run-analysisfactory/"
description: "Bio::Tools::Run::AnalysisFactory – A directory of analysis tools"
---

<p>Bio::Tools::Run::AnalysisFactory – A directory of analysis tools</p> <h2>SYNOPSIS</h2>
<pre><code>  # list all available analyses from the default location,
  # using a default (SOAP) access method
  use Bio::Tools::Run::AnalysisFactory;
  my $list = Bio::Tools::Run::AnalysisFactory-&gt;new();
                -&gt;available_analyses;
  use Data::Dumper; print Dumper ($list);
  # ditto, but from a different location
  use Bio::Tools::Run::AnalysisFactory;
  my $list =
     Bio::Tools::Run::AnalysisFactory-&gt;new(-location =&gt; 'http://somewhere/something')
                -&gt;available_analyses;
  # ...and using a different access method
  # (this example is not yet impelmented)
  use Bio::Tools::Run::AnalysisFactory;
  my $list =
     Bio::Tools::Run::AnalysisFactory-&gt;new(-location =&gt; 'http://somewhere/something',
                                           -access =&gt; 'novella')
                -&gt;available_analyses;
  # list available categories of analyses
  use Bio::Tools::Run::AnalysisFactory;
  my $categories =
     Bio::Tools::Run::AnalysisFactory-&gt;new();
                -&gt;available_categories;
  use Data::Dumper; print Dumper ($categories);
  # show all analyses group by categories
  use Bio::Tools::Run::AnalysisFactory;
  my $factory = Bio::Tools::Run::AnalysisFactory-&gt;new();
  foreach $cat ( @{ $factory-&gt;available_categories } ) {
    my @sublist = @{ $factory-&gt;available_analyses ($cat) };
    print "$cat:\n\t",
          join ("\n\t", @{ $factory-&gt;available_analyses ($cat) }),
          "\n";
  }
  # create an analysis object
  use Bio::Tools::Run::AnalysisFactory;
  $service = Bio::Tools::Run::AnalysisFactory-&gt;new();
                 -&gt;create_analysis ('edit.seqret');
  $service-&gt;run (
                #...
                )-&gt;results;</code></pre><h2>DESCRIPTION</h2>
<p>The module represents a list of available analysis tools from a given location using a given access method. Additionally, for any of the available analyses, it can create an object of type &quot;Bio::Tools::Run::Analysis&quot;.</p>
<p>The module is a higher-level abstraction whose main job is to load a 'real-work-doing' implementation. Which one is used, it depends on the &quot;-access&quot; parameter. The same design is used here as for &quot;Bio::Tools::Run::Analysis&quot; module.</p>
<p>There is available a <i>SOAP</i> access to almost all EMBOSS applications, running at European Bioinformatics Institute.</p>
<p>The documentation of all &quot;public&quot; methods are to be found in &quot;Bio::Factory::AnalysisI&quot;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://redmine.open-bio.org/projects/bioperl/
</pre> <h2>AUTHOR</h2>
<p>Martin Senger (martin.senger@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Martin Senger and EMBL-EBI. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>http://www.ebi.ac.uk/soaplab/Perl_Client.html</dd>
</dl> <h2>APPENDIX</h2>
<p>Here is the rest of the object methods. Internal methods are preceded with an underscore _.</p> <h3>new</h3>
<pre> Usage   : my $factory =
             Bio::Tools::Run::AnalysisFactory-&gt;new(-access =&gt; 'soap',
                                                   -location =&gt; 'http://...');
 Returns : a new Bio::Tools::Run::AnalysisFactory object representing a list
           of available analyses
 Args    : There may be additional arguments which are specific
           to the access method (see methods 'new' or '_initialize'
           of the access-specific implementations (such as module
           Bio::Tools::Run::AnalysisFactory::soap for a SOAP-based access).
           The recognised and used arguments are:
             -access
             -location
             -httpproxy
             -timeout
</pre>
<p>It builds, populates and returns a new &quot;Bio::Tools::Run::AnalysisFactory&quot; object. This is how it is seen from the outside. But in fact, it builds, populates and returns a more specific lower-level object, for example &quot;Bio::Tools::Run::AnalysisFactory::soap&quot; object - which one it is it depends on the &quot;-access&quot; parameter.</p>
<dl> 
<dt>-access</dt> 
<dd>It indicates what lower-level module to load. Default is 'soap'. Other (but future) possibilities are:  <pre>   -access =&gt; 'novella'
   -access =&gt; 'local'
    </pre> </dd> 
<dt>-location</dt> 
<dd>A location of the service. The contents is access-specific (see details in the lower-level implementation modules). <p>Default is &quot;http://www.ebi.ac.uk/soaplab/services&quot; (there are services running at European Bioinformatics Institute on top of most of EMBOSS analyses, and on some others).</p> </dd> 
<dt>-httpproxy</dt> 
<dd>In addition to the <i>location</i> parameter, you may need to specify also a location/URL of an HTTP proxy server (if your site requires one). The expected format is &quot;http://server:port&quot;. There is no default value. It is also an access-specific parameter which may not be used by all access methods.</dd> 
<dt>-timeout</dt> 
<dd>For long(er) running jobs the HTTP connection may be time-outed. In order to avoid it (or, vice-versa, to call timeout sooner) you may specify &quot;timeout&quot; with the number of seconds the connection will be kept alive. Zero means to keep it alive forever. The default value is two minutes.</dd>
</dl> <h3>_load_access_module</h3>
<pre> Usage   : $class-&gt;_load_access_module ($access)
 Returns : 1 on success, undef on failure
 Args    : 'access' should contain the last part of the
           name of a module who does the real implementation
</pre>
<p>It does (in the run-time) a similar thing as</p>

<pre>   require Bio::Tools::Run::AnalysisFactory::$access
</pre>
<p>It prints an error on STDERR if it fails to find and load the module (for example, because of the compilation errors in the module).</p> <h3>_guess_access</h3>
<pre> Usage   : $class-&gt;_guess_access ($rh_params)
 Returns : string with a guessed access protocol (e.g. 'soap'),
           or undef if the guessing failed
 Args    : 'rh_params' is a hash reference containing parameters given
           to the 'new' method.
</pre>
<p>It makes an expert guess what kind of access/transport protocol should be used to access the underlying analysis. The guess is based on the parameters in <i>rh_params</i>. Remember that this method is called only if there was no <i>-access</i> parameter which could tell directly what access method to use.</p> <h3>VERSION and Revision</h3>
<pre> Usage   : print $Bio::Tools::Run::AnalysisFactory::VERSION;
           print $Bio::Tools::Run::AnalysisFactory::Revision;
</pre>
