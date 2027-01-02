---
title: "bp_biblio(1)"
name: "bp_biblio"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_biblio/"
description: "bp_biblio – bioperl client for accessing and querying a bibliographic repository"
---

<p>bp_biblio – bioperl client for accessing and querying a bibliographic repository</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Usage:</p><pre><code>  bp_biblio [vh]
  bp_biblio [bcFgOpq]         [-l &lt;URL&gt;]
  bp_biblio [abcdDeFknmOpqrs] [-l &lt;URL&gt;] -i &lt;collection-ID&gt;
  bp_biblio [abcdDeFknmOpqrs] [-l &lt;URL&gt;] - -find &lt;keywords&gt; \
         [-attrs &lt;attrs&gt;]...
  bp_biblio [Vq]              [-l &lt;URL&gt;]
  bp_biblio [FOq]             [-f &lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A client showing how to use Bio::Biblio module, a module for accessing and querying a bibliographic repository. It also shows how to use modules Bio::Biblio::IO::medlinexml Bio::Biblio::IO::medline2ref which converts XML MEDLINE citations into a simple hash table and into full Perl objects.</p>
<p>It has many options in order to cover as many methods as possible. Because of that, it can be also used as a fully functional command-line client for querying repository and retrieving citations from it.</p> <h2>OPTIONS</h2> <h3>What service to contact:</h3>
<pre>  -l &lt;URL&gt; ... a location where a Bibliographic Query service is
               provided as a WebService
               (default: http://www.ebi.ac.uk/openbqs/services/MedlineSRS)
</pre> <h3>What query collection to use:</h3>
<p>Some options do not need to specify a collection, some do.</p>

<pre>  -i &lt;collection_id&gt;  ... the collection ID can be obtained in a
                          previous invocation by specifying argument
                          '-p' (print ID)
  -find &lt;keywords&gt; [-attrs &lt;attrs&gt;]
                      ... create a collection from citations
                          containing given keywords - either in all
                          default attributes, or only in the given
                          attributes;
                          it is possible to repeat it, for example:
                             -find brazma -attrs authors -find -study
                          (the repetitions refine previous results)
                          both &lt;keywords&gt; and &lt;attrs&gt; may be
                          comma-delimited multi-values;
                          note that '-find' must be separated from
                          the rest of options by '-';
                          note that this script is a bit stupid
                          regarding quoted keywords, or keywords
                          containing commans... TBD better
  what XML format is used for citations:
  -Fm     ... MEDLINE (default)
  -Fp     ... PubMed
</pre> <h3>What to do (with the query collection):</h3>
<pre>  -g &lt;id&gt;    ... get citation &lt;id&gt;
  -c         ... get count (a number of citations)
  -p         ... print collection ID (which may be used in the next
                 invocation as an '-i' argument); it implies also '-k'
  -b         ... print citations in a non-XML format (TBD)
</pre>
<p>Other options can be used only on a sub-collection - which can be obtained directly by specifying '-i' argument, or indirectly by specifying one or more queries by '-find' arguments:</p>

<pre>  -d         ... get all citation IDs
  -n         ... get next citation
  -m [&lt;how_many&gt;] ... get 'how_many' more
  -r         ... reset iteration to the first citation in the collection
                 (now you can use '-n' or '-m' again)
  -a         ... get all citations - as an array
  -s         ... as '-a' but get it as one string
  -e         ... check if given collection exists and has more citations
  -k         ... keep resulting collection persistent (makes sense only
                 when collection IDs are being printed otherwise you
                 would not know how to contact the persistent collection
                 next time)
  -D         ... destroy given collection (makes sense together with '-i')
</pre>
<p>Options specifying output format of the results:</p>

<pre>  -Ox        ... output in XML format (default)
  -Oo        ... output as Biblio objects
  -Or        ... output as a raw hashtable
  The options above can be used also for converting an XML MEDLINE
  local file without using any SOAP connection at all;
  -f &lt;filename&gt; ... an XML file to be read and converted
</pre>
<p>Options dealing with controlled vocabularies:</p>

<pre>  -Vn                  ... get all vocabulary names
  -Vv::&lt;name&gt;          ... get all values from vocabulary &lt;name&gt;
  -Va::&lt;name&gt;          ... get everything from vocabulary &lt;name&gt;
  -Vd::&lt;name&gt;::&lt;value&gt; ... get description of &lt;value&gt;
                           from vocabulary &lt;name&gt;
  -Ve::&lt;name&gt;::&lt;value&gt; ... return 1 if &lt;value&gt; exists
                           in vocabulary &lt;name&gt;
</pre>
<p>And the remaining options:</p>

<pre>  -h  ... get help
  -v  ... get version
  -q  ... be quiet (less verbose)
</pre> <h2>EXAMPLES</h2>
<pre>  bp_biblio - -find Java -attrs abstract -find perl
</pre>
<p>Several separate invocations sharing the same query collection:</p>

<pre>  bp_biblio -p -q - -find Brazma,Robinson &gt; b.tmp
  bp_biblio -i `cat b.tmp` -d
  MEDLINE2005/10693778
  MEDLINE2005/10977099
  MEDLINE2005/11726920
  MEDLINE2005/12225585
  MEDLINE2005/12227734
  bp_biblio -i `cat b.tmp` -g 10693778
  &lt;MedlineCitation Status=&quot;Completed&quot;&gt;
   ...
  &lt;/MedlineCitation&gt;
  bp_biblio -i `cat b.tmp` -e
  Exists: 1       Has next: 1
  bp_biblio -i `cat b.tmp` -D
  Destroyed OK.
  bp_biblio -i `cat b.tmp` -e
  Exists: 0       Has next: 0
</pre>
<p>Access to controlled vocabularies:</p>

<pre>  bp_biblio -Vn
  MEDLINE2005/JournalArticle/properties
  MEDLINENEW/resource_types
  MEDLINE2005/resource_types
  MEDLINE2005/Person/properties
  MEDLINE2005/*/publication_type
  MEDLINENEW/JournalArticle/properties
  repository_subsets
  MEDLINE2005/*/citation_subset
  bp_biblio -Vv::MEDLINE2005/JournalArticle/properties
  AllText
  ID
  PMID
  ISSN
  ...
</pre>
<p>Converting local XML MEDLINE file:</p>

<pre>  bp_biblio -g 10693778 &gt; a_file.xml
  bp_biblio -f a_file.xml -Oo   ... to Perl objects
  bp_biblio -f a_file.xml -Or   ... as a raw hash
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<pre>  HTTPPROXY = &lt;HTTP proxy server&gt;
</pre>
<p>Use this if you use this script on a machine which needs to access remote HTTP targets via a proxy server. For example:</p>

<pre>  export HTTPPROXY=http://128.243.220.41:3128
  bp_biblio -c
</pre> <h2>HISTORY</h2>
<p>Written February 2002 Updated July 2005</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;martin.senger@gmail.com&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
