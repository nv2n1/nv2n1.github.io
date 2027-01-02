---
title: "KinoSearch1::Docs::Tutorial(3)"
name: "kinosearch1-docs-tutorial"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-docs-tutorial/"
description: "KinoSearch1::Docs::Tutorial – sample indexing and search applications"
---

<p>KinoSearch1::Docs::Tutorial – sample indexing and search applications</p> <h2>DESCRIPTION</h2>
<p>The following sample code for invindexer.plx and search.cgi can be used to create a simple search engine. It requires the html presentation of the US Constitution included in the distribution for KinoSearch1, under &quot;t/us_constitution&quot;.</p>
<p>Note that a proper indexer for html documents would not rely on quick-n-dirty regular expressions for stripping tags, as this one does for the sake of brevity -- it would use a dedicated parsing module such as HTML::Parser.</p> <h3>invindexer.plx</h3>
<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    
    use File::Spec;
    use KinoSearch1::InvIndexer;
    use KinoSearch1::Analysis::PolyAnalyzer;
    
    ### In order for invindexer.plx to work correctly, you must modify 
    ### $source_dir, $path_to_invindex, and possibly $base_url.
    ###
    ### $source_dir must lead to the directory containing the US
    ### Constitution html files.
    ###
    ### $path_to_invindex is the future location of the invindex.
    ###
    ### $base_url should reflect the location of the us_constitution directory
    ### when accessed via a web browser.
    my $source_dir       = '';
    my $path_to_invindex = '';
    my $base_url         = '/us_constitution';
    
    opendir( my $source_dh, $source_dir )
        or die &quot;Couldn't opendir '$source_dir': $!&quot;;
    my @filenames = grep {/\.html/} readdir $source_dh;
    closedir $source_dh or die &quot;Couldn't closedir '$source_dir': $!&quot;;
    
    ### STEP 1: Choose an Analyzer.
    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( 
        language =&gt; 'en',
    );
    ### STEP 2: Create a InvIndexer object.
    my $invindexer = KinoSearch1::InvIndexer-&gt;new(
        analyzer =&gt; $analyzer,
        invindex =&gt; $path_to_invindex,
        create   =&gt; 1,
    );
    
    ### STEP 3: Define fields.
    $invindexer-&gt;spec_field( name =&gt; 'title' );
    $invindexer-&gt;spec_field( 
        name       =&gt; 'bodytext',
        vectorized =&gt; 1,
    );
    $invindexer-&gt;spec_field(
        name    =&gt; 'url',
        indexed =&gt; 0,
    );
    
    foreach my $filename (@filenames) {
        next if $filename eq 'index.html';
        my $filepath = File::Spec-&gt;catfile( $source_dir, $filename );
        open( my $fh, '&lt;', $filepath )
            or die &quot;couldn't open file '$filepath': $!&quot;;
        my $content = do { local $/; &lt;$fh&gt; };
    
        ### STEP 4: Start a new document.
        my $doc = $invindexer-&gt;new_doc;
    
        $content =~ m#&lt;title&gt;(.*?)&lt;/title&gt;#s
            or die &quot;couldn't isolate title in '$filepath'&quot;;
        my $title = $1;
        $content =~ m#&lt;div id=&quot;bodytext&quot;&gt;(.*?)&lt;/div&gt;&lt;!--bodytext--&gt;#s
            or die &quot;couldn't isolate bodytext in '$filepath'&quot;;
        my $bodytext = $1;
        $bodytext =~ s/&lt;.*?&gt;/ /gsm;    # quick and dirty tag stripping
    
        ### STEP 5: Set the value for each field.
        $doc-&gt;set_value( url      =&gt; &quot;$base_url/$filename&quot; );
        $doc-&gt;set_value( title    =&gt; $title );
        $doc-&gt;set_value( bodytext =&gt; $bodytext );
    
        ### STEP 6 Add the document to the invindex.
        $invindexer-&gt;add_doc($doc);
    
        ### STEP 7 Repeat steps 3-5 for each document in the collection.
    }
    
    ### STEP 8 Finalize the invindex.
    $invindexer-&gt;finish;
</pre> <h3>search.cgi</h3>
<pre>    #!/usr/bin/perl -T
    use strict;
    use warnings;
    
    use CGI;
    use List::Util qw( max min );
    use POSIX qw( ceil );
    use KinoSearch1::Searcher;
    use KinoSearch1::Analysis::PolyAnalyzer;
    use KinoSearch1::Highlight::Highlighter;
    
    my $cgi           = CGI-&gt;new;
    my $q             = $cgi-&gt;param('q');
    my $offset        = $cgi-&gt;param('offset');
    my $hits_per_page = 10;
    $q      = '' unless defined $q;
    $offset = 0  unless defined $offset;
    
    ### In order for search.cgi to work, $path_to_invindex must be modified so
    ### that it points to the invindex created by invindexer.plx, and
    ### $base_url may have to change to reflect where a web-browser should
    ### look for the us_constitution directory.
    my $path_to_invindex = '';
    my $base_url         = '/us_constitution';
    
    ### STEP 1: Specify the same Analyzer used to create the invindex.
    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( 
        language =&gt; 'en', 
    );
    
    ### STEP 2: Create a Searcher object.
    my $searcher = KinoSearch1::Searcher-&gt;new(
        invindex =&gt; $path_to_invindex,
        analyzer =&gt; $analyzer,
    );
    
    ### STEP 3: Feed a query to the Search object.
    my $hits = $searcher-&gt;search($q);
    
    ### STEP 4: Arrange for highlighted excerpts to be created.
    my $highlighter = KinoSearch1::Highlight::Highlighter-&gt;new( 
        excerpt_field =&gt; 'bodytext' );
    $hits-&gt;create_excerpts( highlighter =&gt; $highlighter );
    
    ### STEP 5: Process the search.
    $hits-&gt;seek( $offset, $hits_per_page );
    
    ### STEP 6: Format the results however you like.
    
    # create result list
    my $report = '';
    while ( my $hit = $hits-&gt;fetch_hit_hashref ) {
        my $score = sprintf( &quot;%0.3f&quot;, $hit-&gt;{score} );
        $report .= qq|
            &lt;p&gt;
                &lt;a href=&quot;$hit-&gt;{url}&quot;&gt;&lt;strong&gt;$hit-&gt;{title}&lt;/strong&gt;&lt;/a&gt;
                &lt;em&gt;$score&lt;/em&gt;
                &lt;br&gt;
                $hit-&gt;{excerpt}
                &lt;br&gt;
                &lt;span class=&quot;excerptURL&quot;&gt;$hit-&gt;{url}&lt;/span&gt;
            &lt;/p&gt;
            |;
    }
    
    $q = CGI::escapeHTML($q);
    
    # display info about the number of hits, paging links
    my $total_hits = $hits-&gt;total_hits;
    my $num_hits_info;
    if ( !length $q ) {
        # no query, no display
        $num_hits_info = '';
    }
    elsif ( $total_hits == 0 ) {
        # alert the user that their search failed
        $num_hits_info = qq|&lt;p&gt;No matches for &lt;strong&gt;$q&lt;/strong&gt;&lt;/p&gt;|;
    }
    else {
        # calculate the nums for the first and last hit to display
        my $last_result = min( ( $offset + $hits_per_page ), $total_hits );
        my $first_result = min( ( $offset + 1 ), $last_result );
    
        # display the result nums, start paging info
        $num_hits_info = qq|
            &lt;p&gt;
                Results &lt;strong&gt;$first_result-$last_result&lt;/strong&gt; 
                of &lt;strong&gt;$total_hits&lt;/strong&gt; for &lt;strong&gt;$q&lt;/strong&gt;.
            &lt;/p&gt;
            &lt;p&gt;
                Results Page:
            |;
    
        # calculate first and last hits pages to display / link to
        my $current_page = int( $first_result / $hits_per_page ) + 1;
        my $last_page    = ceil( $total_hits / $hits_per_page );
        my $first_page   = max( 1, ( $current_page - 9 ) );
        $last_page = min( $last_page, ( $current_page + 10 ) );
    
        # create a url for use in paging links
        my $href = $cgi-&gt;url( -relative =&gt; 1 ) . &quot;?&quot; . $cgi-&gt;query_string;
        $href .= &quot;;offset=0&quot; unless $href =~ /offset=/;
    
        # generate the &quot;Prev&quot; link;
        if ( $current_page &gt; 1 ) {
            my $new_offset = ( $current_page - 2 ) * $hits_per_page;
            $href =~ s/(?&lt;=offset=)\d+/$new_offset/;
            $num_hits_info .= qq|&lt;a href=&quot;$href&quot;&gt;&amp;lt;= Prev&lt;/a&gt;\n|;
        }
    
        # generate paging links
        for my $page_num ( $first_page .. $last_page ) {
            if ( $page_num == $current_page ) {
                $num_hits_info .= qq|$page_num \n|;
            }
            else {
                my $new_offset = ( $page_num - 1 ) * $hits_per_page;
                $href =~ s/(?&lt;=offset=)\d+/$new_offset/;
                $num_hits_info .= qq|&lt;a href=&quot;$href&quot;&gt;$page_num&lt;/a&gt;\n|;
            }
        }
    
        # generate the &quot;Next&quot; link
        if ( $current_page != $last_page ) {
            my $new_offset = $current_page * $hits_per_page;
            $href =~ s/(?&lt;=offset=)\d+/$new_offset/;
            $num_hits_info .= qq|&lt;a href=&quot;$href&quot;&gt;Next =&amp;gt;&lt;/a&gt;\n|;
        }
    
        # finish paging links
        $num_hits_info .= &quot;&lt;/p&gt;\n&quot;;
    }
    
    # blast it all out
    print &quot;Content-type: text/html\n\n&quot;;
    print &lt;&lt;END_HTML;
    &lt;!DOCTYPE html PUBLIC &quot;-//W3C//DTD HTML 4.01 Transitional//EN&quot;
        &quot;http://www.w3.org/TR/html4/loose.dtd&quot;&gt;
    &lt;html&gt;
    &lt;head&gt;
        &lt;meta http-equiv=&quot;Content-type&quot; 
            content=&quot;text/html;charset=ISO-8859-1&quot;&gt;
        &lt;link rel=&quot;stylesheet&quot; type=&quot;text/css&quot; href=&quot;$base_url/uscon.css&quot;&gt;
        &lt;title&gt;KinoSearch: $q&lt;/title&gt;
    &lt;/head&gt;
    
    &lt;body&gt;
    
        &lt;div id=&quot;navigation&quot;&gt;
            &lt;form id=&quot;usconSearch&quot; action=&quot;&quot;&gt;
                &lt;strong&gt;
                Search the &lt;a href=&quot;$base_url/index.html&quot;&gt;US Constitution&lt;/a&gt;:
                &lt;/strong&gt;
                &lt;input type=&quot;text&quot; name=&quot;q&quot; id=&quot;q&quot; value=&quot;$q&quot;&gt;
                &lt;input type=&quot;submit&quot; value=&quot;=&amp;gt;&quot;&gt;
                &lt;input type=&quot;hidden&quot; name=&quot;offset&quot; value=&quot;0&quot;&gt;
            &lt;/form&gt;
        &lt;/div&gt;&lt;!--navigation--&gt;
    
        &lt;div id=&quot;bodytext&quot;&gt;
    
        $report
    
        $num_hits_info
    
        &lt;p style=&quot;font-size: smaller; color: #666&quot;&gt;
            &lt;em&gt;Powered by 
                &lt;a href=&quot;http://www.rectangular.com/kinosearch/&quot;&gt;
                    KinoSearch
                &lt;/a&gt;
            &lt;/em&gt;
        &lt;/p&gt;
        &lt;/div&gt;&lt;!--bodytext--&gt;
    
    &lt;/body&gt;
    
    &lt;/html&gt;
    END_HTML
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
