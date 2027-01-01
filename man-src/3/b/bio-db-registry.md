---
title: "Bio::DB::Registry(3)"
name: "bio-db-registry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-registry/"
description: "Bio::DB::Registry – Access to the Open Bio Database Access registry scheme"
---

<p>Bio::DB::Registry – Access to the Open Bio Database Access registry scheme</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::DB::Registry();
    $registry = Bio::DB::Registry-&gt;new();
    @available_services = $registry-&gt;services;
    $db = $registry-&gt;get_database('embl');
    # $db is a Bio::DB::SeqI implementing class
    $seq = $db-&gt;get_Seq_by_acc("J02231");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to the Open Bio Database Access (OBDA) scheme, which provides a single cross-language and cross-platform specification of how to get to databases. These databases may be accessible through the Web, they may be BioSQL databases, or they may be local, indexed flatfile databases.</p>
<p>If the user or system administrator has not installed the default init file, seqdatabase.ini, in /etc/bioinformatics or ${HOME}/.bioinformatics then creating the first Registry object copies the default settings from the www.open-bio.org. The Registry object will attempt to store these settings in a new file, ${HOME}/.bioinformatics/seqdatabase.ini.</p>
<p>Users can specify one or more custom locations for the init file by setting $OBDA_SEARCH_PATH to those directories, where multiple directories should be separated by ';'.</p>
<p>Please see the OBDA Access HOWTO for more information (&lt;http://bioperl.org/howtos/OBDA_HOWTO.html&gt;).</p> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_load_registry</h3>
<pre> Title   : _load_registry
 Usage   :
 Function: Looks for seqdatabase.ini files in the expected locations and
           in the directories specified by $OBDA_SEARCH_PATH. If no files
           are found download a default file from www.open-bio.org
 Returns : nothing
 Args    : none
</pre> <h3>get_database</h3>
<pre> Title   : get_database
 Usage   : my $db = $registry-&gt;get_database($dbname);
 Function: Retrieve a Database object which implements Bio::DB::SeqI interface
 Returns : Bio::DB::SeqI object
 Args    : string describing the name of the database
</pre> <h3>services</h3>
<pre> Title   : services
 Usage   : my @available = $registry-&gt;services();
 Function: returns list of possible services
 Returns : list of strings
 Args    : none
</pre> <h3>_get_ini_files</h3>
<pre> Title   : _get_ini_files
 Usage   : my @files = $self-&gt;_get_ini_files
 Function: To find all the seqdatabase.ini files
 Returns : list of seqdatabase.ini paths
 Args    : None
</pre> <h3>_make_private_registry</h3>
<pre> Title   : _make_private_registry
 Usage   :
 Function: Make private registry in file in $HOME
 Returns : Path to private registry file
 Args    : None
</pre>
