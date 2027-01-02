---
title: "Bio::Tools::EUtilities::Info::LinkInfo(3)"
name: "bio-tools-eutilities-info-linkinfo"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-info-linkinfo/"
description: "Bio::Tools::EUtilities::Info::LinkInfo – Class for storing einfo link data."
---

<p>Bio::Tools::EUtilities::Info::LinkInfo – Class for storing einfo link data.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>    ## should not create instance directly; Bio::Tools::EUtilities does this ##
    # get a LinkInfo object using Bio:Tools::EUtilities
    print "Link name: ",$link-&gt;get_link_name,"\n";
    print "Link name: ",$link-&gt;get_link_menu_name,"\n";
    print "Link desc: ",$link-&gt;get_link_description,"\n";
    print "DBFrom: ",$link-&gt;get_dbfrom,"\n"; # database linked from
    print "DBTo: ",$link-&gt;get_dbto,"\n"; # database linked to</code></pre><h2>DESCRIPTION</h2>
<p>This class handles data output (XML) from both einfo and elink, and centers on describing data that either describes how NCBI databases are linked together via link names, or how databases are linked to outside databases (LinkOut).</p>
<p>Further documentation for Link and Field subclass methods is included below.</p>
<p>For more information on einfo see:</p>

<pre>   http://eutils.ncbi.nlm.nih.gov/entrez/query/static/einfo_help.html
</pre> <h3>new</h3>
<pre> Title    : new
 Note     : *** should not be called by end-users ***
 Usage    : my $ct = Bio::Tools::EUtilities::Info::LinkInfo;
 Function : returns new LinkInfo instance
 Returns  : Bio::Tools::EUtilities::Info::LinkInfo instance
 Args     : none (all data added via _add_data, most methods are getters only)
</pre> <h3>get_database</h3>
<pre> Title    : get_database
 Usage    : my $db = $info-&gt;get_database;
 Function : returns single database name (eutil-compatible).  This is the
            queried database. For elinks (which have 'db' and 'dbfrom')
            this is equivalent to db/dbto (use get_dbfrom() to for the latter)
 Returns  : string
 Args     : none
</pre> <h3>get_db (alias for get_database)</h3> <h3>get_dbto (alias for get_database)</h3> <h3>get_dbfrom</h3>
<pre> Title    : get_dbfrom
 Usage    : my $origdb = $link-&gt;get_dbfrom;
 Function : returns referring database
 Returns  : string
 Args     : none
 Note     :
</pre> <h3>get_link_name</h3>
<pre> Title    : get_link_name
 Usage    : $ln = $link-&gt;get_link_name;
 Function : returns raw link name (eutil-compatible)
 Returns  : string
 Args     : none
</pre> <h3>get_link_description</h3>
<pre> Title    : get_link_description
 Usage    : $desc = $link-&gt;get_link_description;
 Function : returns the (more detailed) link description
 Returns  : string
 Args     : none
</pre> <h3>get_link_menu_name</h3>
<pre> Title    : get_link_menu_name
 Usage    : my $mn = $link-&gt;get_link_menu_name;
 Function : returns formal menu name
 Returns  : string
 Args     : none
</pre> <h3>get_priority</h3>
<pre> Title    : get_priority
 Usage    : my $mn = $link-&gt;get_priority;
 Function : returns priority ranking
 Returns  : integer
 Args     : none
 Note     : only set when using elink and cmd set to 'acheck'
</pre> <h3>get_html_tag</h3>
<pre> Title    : get_html_tag
 Usage    : my $tag = $link-&gt;get_html_tag;
 Function : returns HTML tag
 Returns  : string
 Args     : none
 Note     : only set when using elink and cmd set to 'acheck'
</pre> <h3>get_url</h3>
<pre> Title    : get_url
 Usage    : my $url = $link-&gt;get_url;
 Function : returns URL string; note that the string isn't usable directly but
            has the ID replaced with the tag &lt;@UID@&gt;
 Returns  : string
 Args     : none
 Note     : only set when using elink and cmd set to 'acheck'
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
