---
title: "Bio::Tools::EUtilities::Info::FieldInfo(3)"
name: "bio-tools-eutilities-info-fieldinfo"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-info-fieldinfo/"
description: "Bio::Tools::EUtilities::Info::FieldInfo – Class for storing einfo field data."
---

<p>Bio::Tools::EUtilities::Info::FieldInfo – Class for storing einfo field data.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>    #### should not create instance directly; Bio::Tools::EUtilities does this ####
    my $info = Bio::Tools::EUtilities-&gt;new(-eutil =&gt; 'einfo',
                                           -file =&gt; 'einfo.xml');
    # can also use '-response' (for HTTP::Response objects) or '-fh' (for filehandles)
    # print available databases (if data is present)
    print join(', ',$info-&gt;get_available_databases),"\n";
    # get database info
    my $db = $info-&gt;get_database; # in case you forgot...
    my $desc = $info-&gt;get_description;
    my $nm = $info-&gt;get_menu_name;
    my $ct = $info-&gt;get_record_count;
    my $dt = $info-&gt;get_last_update;
    # EUtilDataI interface methods
    my $eutil = $info-&gt;eutil;
    my $type = $info-&gt;type;
    # iterate through Field and Link objects
    while (my $field = $info-&gt;next_Field) {
        print "Field code: ",$field-&gt;get_field_code,"\n";
        print "Field name: ",$field-&gt;get_field_name,"\n";
        print "Field desc: ",$field-&gt;get_field_description,"\n";
        print "DB  : ",$field-&gt;get_database,"\n";
        print "Term ct   : ",$field-&gt;get_term_count,"\n";
        for my $att (qw(is_date is_singletoken is_hierarchy is_hidden is_numerical)) {
            print "\tField $att\n" if $field-&gt;$att;
        }
    }
    my @fields = $info-&gt;get_Fields; # grab them all (useful for grep)
    $info-&gt;rewind('fields'); # rewinds Field iterator</code></pre><h2>DESCRIPTION</h2>
<p>This class handles simple field data output (XML) from einfo.</p>
<p>For more information on einfo see:</p>

<pre>   http://eutils.ncbi.nlm.nih.gov/entrez/query/static/einfo_help.html
</pre> <h3>new</h3>
<pre> Title    : new
 Note     : *** should not be called by end-users ***
 Usage    : my $ct = Bio::Tools::EUtilities::Info::FieldInfo;
 Function : returns new FieldInfo instance
 Returns  : Bio::Tools::EUtilities::Info::FieldInfo instance
 Args     : none (all data added via _add_data, most methods are getters only)
</pre> <h3>get_term_count</h3>
<pre> Title    : get_term_count
 Usage    : my $ct = $field-&gt;get_term_count;
 Function : returns number of terms for field
 Returns  : integer
 Args     : none
</pre> <h3>get_field_name</h3>
<pre> Title    : get_field_name
 Usage    : my $nm = $field-&gt;get_field_name;
 Function : returns the full name of the field
 Returns  : string
 Args     : none
</pre> <h3>get_full_name</h3>
<pre> Title    : get_full_name
 Note     : alias of get_field_name()
</pre> <h3>get_field_code</h3>
<pre> Title    : get_field_code
 Usage    : $field-&gt;get_field_code()
 Function : returns field code (abbreviation) used for queries
 Returns  : string
 Args     : none
</pre> <h3>get_field_description</h3>
<pre> Title    : get_field_description
 Usage    : $field-&gt;get_field_description
 Function : returns field description
 Returns  : string
 Args     : none
 Note     : alias of get_description()
</pre> <h3>is_date</h3>
<pre> Title    : is_date
 Usage    : if ($field-&gt;is_date) {...}
 Function : returns true if field contains date information
 Returns  : Boolean
 Args     : none
</pre> <h3>is_singletoken</h3>
<pre> Title    : is_singletoken
 Usage    : if ($field-&gt;is_singletoken) {...}
 Function : returns true if field has single value in docsums
 Returns  : Boolean
 Args     : none
</pre> <h3>is_hierarchy</h3>
<pre> Title    : is_hierarchy
 Usage    : if ($field-&gt;is_hierarchy) {...}
 Function : returns true if field contains hierarchal values
 Returns  : Boolean
 Args     : none
</pre> <h3>is_hidden</h3>
<pre> Title    : is_hidden
 Usage    : if ($field-&gt;is_hidden) {...}
 Function : returns true if field is hidden in docsums
 Returns  : Boolean
 Args     : none
</pre> <h3>is_numerical</h3>
<pre> Title    : is_numerical
 Usage    : if ($field-&gt;is_numerical) {...}
 Function : returns true if field contains a numerical value
 Returns  : Boolean
 Args     : none
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Used generally for debugging and for various print methods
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
