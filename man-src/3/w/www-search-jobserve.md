---
title: "WWW::Search::Jobserve(3)"
name: "www-search-jobserve"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-jobserve/"
description: "WWW::Search::Jobserve – backend for searching www.jobserve.com"
---

<p>WWW::Search::Jobserve – backend for searching www.jobserve.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Search;
    my $oSearch = new WWW::Search('Jobserve');
    my $sQuery = WWW::Search::escape_query("(Fast Food Operative) and PERL");
    $oSearch-&gt;native_query($sQuery, { job_category =&gt; 'it' });
    while (my $oResult = $oSearch-&gt;next_result())
      { 
        print $oResult-&gt;url, "\n"; 
        print $oResult-&gt;title, "\n";
        print $oResult-&gt;description, "\n";
      }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a Jobserve specialisation of WWW::Search. It handles making, retrieving and interpreting Jobserve searches <i>http://www.jobserve.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>This class can be used to query both the UK and Australian Jobserve sites, see below.</p>
<p>The search will terminate unless &quot;job_category&quot; is set in the native_query options.</p>
<p>The results are ordered Best Match first <br/> (unless 'job_order' =&gt; 'DateTime' is specified).</p> <h2>OPTIONS</h2>
<p>Parameters Available:</p>
<p><i>job_category</i> <i>job_type</i> <i>job_lookahead</i> <i>job_order</i> <i>jobserve_site</i></p>
<dl> 
<dt>Job Category</dt> 
<dd>Job Categories must be specified by setting &quot;job_category&quot; in the native_query options:  <pre>  $oSearch-&gt;native_query($sQuery, { job_category =&gt; 'it' });
    </pre> <p>The value of this is simply the prefix you see jobserve insert into the url once you've clicked beyond the front page. E.g.</p>  <pre>  http://www.it.jobserve.com            { job_category =&gt; 'it' }
  http://www.engineering.jobserve.com   { job_category =&gt; 'engineering' }
    </pre> <p>etc.</p> </dd> 
<dt>Job Type</dt> 
<dd>Job Types are (Any|Contract|Permanent). To specifically search for one contract type, set 'job_type' =&gt; (*|C|P) to the query options:  <pre>  $oSearch-&gt;native_query($sQuery, { job_type =&gt; 'C',  job_category =&gt; 'it' } );
    </pre> <p>The search defaults to &quot;All&quot;</p> </dd> 
<dt>Days Ahead</dt> 
<dd>Choices of how many days to look ahead are (5|4|3|2|1|0). To specifically search for x working days ahead, set 'job_lookahead' =&gt; (5|4|3|2|1|0) to the query options:  <pre>  $oSearch-&gt;native_query($sQuery, { job_lookahead =&gt; '2', job_category =&gt; 'it' } );
    </pre> <p>The search defaults to 5</p> </dd> 
<dt>Result Order</dt> 
<dd>Choices of how to order results are (Best Match|Latest Job). To alter the result order, set 'job_order' =&gt; (Rank|DateTime) to the query options:  <pre>  $oSearch-&gt;native_query($sQuery, { job_order =&gt; 'DateTime', job_category =&gt; 'it' } );
    </pre> <p>The search defaults to &quot;Best Match&quot;.</p> </dd> 
<dt>Different Jobserve Sites</dt> 
<dd>There are currently two Jobserve websites supported by this module namely United Kingdom and Australia. <br/> The search will default to the UK site unless the parameter, 'jobserve_site' =&gt; (uk|au) is set in the query options:  <pre>  $oSearch-&gt;native_query($sQuery, { jobserve_site =&gt; 'au', job_category =&gt; 'it' } );
    </pre> <p>The search defaults to &quot;uk&quot;</p> </dd> 
<dt>Invocation</dt> 
<dd>Invoke all parameters like so:  <pre>    $oSearch-&gt;native_query($sQuery, { job_category  =&gt; 'it', 
                                      job_type      =&gt; 'C',
                                      job_lookahead =&gt; '2',
                                      job_order     =&gt; 'DateTime',
                                      jobserve_site =&gt; 'au', } );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p> <h2>BUGS</h2>
<p>Doubt it. Please tell me if you find any! Better still have a go at fixing them.</p> <h2>AUTHOR</h2>
<p>&quot;WWW::Search::Jobserve&quot; was written by Andy Pritchard (pilchkinstein@hotmail.com).</p>
<p>&quot;WWW::Search::Jobserve&quot; is maintained by Andy Pritchard</p> <h2>LEGALESE</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>VERSION HISTORY</h2> <h3>1.02</h3>
<p>Altered parse_tree for cases where another href link is inserted before the job title and link</p> <h3>1.01</h3>
<p>Altered POD and added a README</p> <h3>1.00</h3>
<p>Released to the public.</p>
