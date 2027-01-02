---
title: "Bio::Tools::EUtilities::Link::LinkSet(3)"
name: "bio-tools-eutilities-link-linkset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-link-linkset/"
description: "Bio::Tools::EUtilities::Link::LinkSet – Class for EUtils LinkSets."
---

<p>Bio::Tools::EUtilities::Link::LinkSet – Class for EUtils LinkSets.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  # ...</code></pre><h2>DESCRIPTION</h2>
<pre>  # ...
</pre> <h3>get_ids</h3>
<pre> Title    : get_ids
 Usage    : my @ids = $linkset-&gt;get_ids
 Function : returns list of retrieved IDs
 Returns  : array of IDs
 Args     : none
 Notes    : Cmd                   Description
            acheck                same as get_submitted_ids
            lcheck                same as get_submitted_ids
            ncheck                same as get_submitted_ids
            prlinks               same as get_submitted_ids
            llinks                same as get_submitted_ids
            llinkslib             same as get_submitted_ids
            neighbor              linked IDs for database in get_database
            neighbor_history      linked IDs for database in get_database
</pre> <h3>get_database</h3>
<pre> Title    : get_database
 Usage    : my $db = $info-&gt;get_database;
 Function : returns single database name (eutil-compatible).  This is the
            queried database. For elinks (which have 'db' and 'dbfrom')
            this is equivalent to db/dbto (use get_dbfrom() to for the latter).
            Note that this only returns the first db; in some cases this may
            not be what you want (when multiple dbs are queried, for instance)
 Returns  : string
 Args     : none
 Notes    : with all elink cmd arguments
</pre> <h3>get_db (alias for get_database)</h3> <h3>get_dbto (alias for get_database)</h3> <h3>get_databases</h3>
<pre> Title    : get_databases
 Usage    : my $string = $linkset-&gt;get_databases;
 Function : retrieve databases referred to for this linkset
            these may be present as a single database or embedded in
 Returns  : array of strings
 Args     : none
</pre> <h3>get_dbs (alias for get_databases)</h3> <h3>get_dbfrom</h3>
<pre> Title    : get_dbfrom
 Usage    : my $string = $linkset-&gt;get_dbfrom;
 Function : retrieve originating database for this linkset
 Returns  : string
 Args     : none
</pre> <h3>get_link_names</h3>
<pre> Title    : get_link_names
 Usage    : my $string = $linkset-&gt;get_link_names;
 Function : retrieve eutil-compatible link names
 Returns  : array of strings
 Args     : none
 Notes    : Each LinkSet can hold multiple LinkInfo objects (each containing
            a link name). Also, some LinkSets define a single link name. This
            returns an array with all unique linknames globbed both sources, if
            present and defined
</pre> <h3>get_link_name</h3>
<pre> Title    : get_link_name
 Usage    : my $string = $linkset-&gt;get_link_name;
 Function : retrieve eutil-compatible link name
 Returns  : single link name
 Args     : none
</pre> <h3>get_submitted_ids</h3>
<pre> Title    : get_submitted_ids
 Usage    : my $string = $linkset-&gt;get_submitted_ids;
 Function : retrieve original ID list
 Returns  : string
 Args     : none
</pre> <h3>has_scores</h3>
<pre> Title    : has_scores
 Usage    : if (my $linkset-&gt;has_scores) {...}
 Function : returns TRUE if score data is present
 Returns  : Boolean
 Args     : none
</pre> <h3>get_scores</h3>
<pre> Title    : get_scores
 Usage    : %scores = $linkset-&gt;get_scores;
 Function : returns flattened list or hash ref containing ID =&gt; score pairs
 Returns  : hash or hash ref (based on list or scalar context)
 Args     : none
</pre> <h3>get_score_by_id</h3>
<pre> Title    : get_score_by_id
 Usage    : $score = $linkset-&gt;get_score_by_id($id);
 Function : returns the score for a particular primary ID
 Returns  : integer
 Args     : [REQUIRED] Primary ID for the score lookup
</pre> <h3>has_linkout</h3>
<pre> Title    : has_linkout
 Usage    : if ($linkset-&gt;has_linkout) {...}
 Function : returns TRUE if the single ID present in this linkset has a linkout
 Returns  : boolean
 Args     : none
 Notes    : this checks cmd=lcheck (boolean for a linkout) and also backchecks
            cmd=acheck for databases with name 'LinkOut'
</pre> <h3>has_neighbor</h3>
<pre> Title    : has_neighbor
 Usage    : if ($linkset-&gt;has_neighbor) {...}
 Function : returns TRUE if the single ID present in this linkset has a neighbor
            in the same database
 Returns  : boolean
 Args     : none
 Notes    : this checks cmd=ncheck (boolean for a neighbor in same database); no
            other checks performed at this time
</pre> <h3>next_UrlLink</h3>
<pre> Title    : next_UrlLink
 Usage    : while (my $url = $linkset-&gt;next_UrlLink) {...}
 Function : iterate through UrlLink objects
 Returns  : Bio::Tools::EUtilities::Link::UrlLink
 Args     :
</pre> <h3>get_UrlLinks</h3>
<pre> Title    : get_UrlLinks
 Usage    : my @urls = $linkset-&gt;get_UrlLinks
 Function : returns all UrlLink objects
 Returns  : list of Bio::Tools::EUtilities::Link::UrlLink
 Args     :
</pre> <h3>next_LinkInfo</h3>
<pre> Title    : next_LinkInfo
 Usage    : while (my $info = $linkset-&gt;next_LinkInfo) {...}
 Function : iterate through LinkInfo objects
 Returns  : Bio::Tools::EUtilities::Link::LinkInfo
 Args     :
</pre> <h3>get_LinkInfo</h3>
<pre> Title    : get_LinkInfo
 Usage    : my @links = $linkset-&gt;get_LinkInfo
 Function : returns all LinkInfo objects
 Returns  : list of Bio::Tools::EUtilities::Link::LinkInfo
 Args     :
</pre> <h3>rewind</h3>
<pre> Title    : rewind
 Usage    : $info-&gt;rewind() # rewinds all (default)
            $info-&gt;rewind('links') # rewinds only links
 Function : 'rewinds' (resets) specified iterators (all if no arg)
 Returns  : none
 Args     : [OPTIONAL] String:
            'all'       - all iterators (default)
            'linkinfo' or 'linkinfos'  - LinkInfo objects only
            'urllinks'   - UrlLink objects only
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
