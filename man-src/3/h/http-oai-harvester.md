---
title: "HTTP::OAI::Harvester(3)"
name: "http-oai-harvester"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-harvester/"
description: "HTTP::OAI::Harvester – Agent for harvesting from Open Archives version 1.0, 1.1, 2.0 and static ('2.0s') compatible repositories"
---

<p>HTTP::OAI::Harvester – Agent for harvesting from Open Archives version 1.0, 1.1, 2.0 and static ('2.0s') compatible repositories</p> <h2>DESCRIPTION</h2>
<p>&quot;HTTP::OAI::Harvester&quot; is the harvesting front-end in the OAI-PERL library.</p>
<p>To harvest from an OAI-PMH compliant repository create an &quot;HTTP::OAI::Harvester&quot; object using the baseURL option and then call OAI-PMH methods to request data from the repository. To handle version 1.0/1.1 repositories automatically you <b>must</b> request &quot;Identify()&quot; first.</p>
<p>It is recommended that you request an Identify from the Repository and use the &quot;repository()&quot; method to update the Identify object used by the harvester.</p>
<p>When making OAI requests the underlying HTTP::OAI::UserAgent module will take care of automatic redirection (http code 302) and retry-after (http code 503). OAI-PMH flow control (i.e. resumption tokens) is handled transparently by &quot;HTTP::OAI::Response&quot;.</p> <h3>Static Repository Support</h3>
<p>Static repositories are automatically and transparently supported within the existing API. To harvest a static repository specify the repository XML file using the baseURL argument to HTTP::OAI::Harvester. An initial request is made that determines whether the base URL specifies a static repository or a normal OAI 1.x/2.0 CGI repository. To prevent this initial request state the OAI version using an HTTP::OAI::Identify object e.g.</p>

<pre>        $h = HTTP::OAI::Harvester-&gt;new(
                repository=&gt;HTTP::OAI::Identify-&gt;new(
                        baseURL =&gt; 'http://arXiv.org/oai2',
                        version =&gt; '2.0',
        ));
</pre>
<p>If a static repository is found the response is cached, and further requests are served by that cache. Static repositories do not support sets, and will result in a noSetHierarchy error if you try to use sets. You can determine whether the repository is static by checking the version ($ha-&gt;repository-&gt;version), which will be &quot;2.0s&quot; for static repositories.</p> <h2>FURTHER READING</h2>
<p>You should refer to the Open Archives Protocol version 2.0 and other OAI documentation, available from http://www.openarchives.org/.</p>
<p>Note OAI-PMH 1.0 and 1.1 are deprecated.</p> <h2>BEFORE USING EXAMPLES</h2>
<p>In the examples I use arXiv.org's and cogprints OAI interfaces. To avoid causing annoyance to their server administrators please contact them before performing testing or large downloads (or use other, less loaded, servers for testing).</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI;
        my $h = new HTTP::OAI::Harvester(baseURL=&gt;'http://arXiv.org/oai2');
        my $response = $h-&gt;Identify;
        if( $response-&gt;is_error ) {
                print "Error requesting Identify:\n",
                        $response-&gt;code . " " . $response-&gt;message, "\n";
                exit;
        }
        # Note: repositoryVersion will always be 2.0, $r-&gt;version returns
        # the actual version the repository is running
        print "Repository supports protocol version ", $response-&gt;version, "\n";
        # Version 1.x repositories don't support metadataPrefix,
        # but OAI-PERL will drop the prefix automatically
        # if an Identify was requested first (as above)
        $response = $h-&gt;ListIdentifiers(
                metadataPrefix=&gt;'oai_dc',
                from=&gt;'2001-02-03',
                until=&gt;'2001-04-10'
        );
        if( $response-&gt;is_error ) {
                die("Error harvesting: " . $response-&gt;message . "\n");
        }
        print "responseDate =&gt; ", $response-&gt;responseDate, "\n",
                "requestURL =&gt; ", $response-&gt;requestURL, "\n";
        while( my $id = $response-&gt;next ) {
                print "identifier =&gt; ", $id-&gt;identifier;
                # Only available from OAI 2.0 repositories
                print " (", $id-&gt;datestamp, ")" if $id-&gt;datestamp;
                print " (", $id-&gt;status, ")" if $id-&gt;status;
                print "\n";
                # Only available from OAI 2.0 repositories
                for( $id-&gt;setSpec ) {
                        print "\t", $_, "\n";
                }
        }
        # Using a handler
        $response = $h-&gt;ListRecords(
                metadataPrefix=&gt;'oai_dc',
                handlers=&gt;{metadata=&gt;'HTTP::OAI::Metadata::OAI_DC'},
                onRecord=&gt;sub {
                        my $rec = shift;
                        printf"%s\t%s\t%s\n"
                                         , $rec-&gt;identifier
                                         , $rec-&gt;datestamp
                                         , join(',', @{$rec-&gt;metadata-&gt;dc-&gt;{'title'}});
                }
        );
        # End program
        #################
        #################
        # If you have some local OAI-PMH response data you want to
        # parse you can use the OAI-PMH verb as in:
        use HTTP::OAI;
        my $I = HTTP::OAI::Identify-&gt;new();
        # If you have a $content string with some cached OAI-PMH verb=Identify response
        # it can be parsed like this..
        $I-&gt;parse_string($content);
        # Or if you have an opened file handle $fh to a file with a cached
        # OAI-PMH verb=Identify response
        $I-&gt;parse_file($fh);
        # Using either method now you can do something like
        printf "RepositoryName: %s\n" , $I-&gt;repositoryName;
        for ($I-&gt;adminEmail) {
                print $_, "\n";
        }</code></pre><h2>METHODS</h2>
<dl> 
<dt>HTTP::OAI::Harvester-&gt;new( %params )</dt> 
<dd>This constructor method returns a new instance of &quot;HTTP::OAI::Harvester&quot;. Requires either an HTTP::OAI::Identify object, which in turn must contain a baseURL, or a baseURL from which to construct an Identify object. <p>Any other parameters are passed to the HTTP::OAI::UserAgent module, and from there to the LWP::UserAgent module.</p>  <pre>        $h = HTTP::OAI::Harvester-&gt;new(
                baseURL =&gt;      'http://arXiv.org/oai2',
                resume=&gt;0, # Suppress automatic resumption
        )
        $id = $h-&gt;repository();
        $h-&gt;repository($h-&gt;Identify);
        $h = HTTP::OAI::Harvester-&gt;new(
                HTTP::OAI::Identify-&gt;new(
                        baseURL =&gt; 'http://arXiv.org/oai2',
        ));
    </pre> </dd> 
<dt>$h-&gt;<b>repository()</b></dt> 
<dd>Returns and optionally sets the HTTP::OAI::Identify object used by the Harvester agent.</dd> 
<dt>$h-&gt;resume( [1] )</dt> 
<dd>If set to true (default) resumption tokens will automatically be handled by requesting the next partial list during &quot;next()&quot; calls.</dd>
</dl> <h2>OAI-PMH Verbs</h2>
<p>The 6 OAI-PMH Verbs are the requests supported by an OAI-PMH interface.</p> <h3>Error Messages</h3>
<p>Use &quot;is_success()&quot; or &quot;is_error()&quot; on the returned object to determine whether an error occurred (see HTTP::OAI::Response).</p>
<p>&quot;code()&quot; and &quot;message()&quot; return the error code (200 is success) and a human-readable message respectively. Errors returned by the repository can be retrieved using the &quot;errors()&quot; method:</p>

<pre>        foreach my $error ($r-&gt;errors) {
                print $error-&gt;code, &quot;\t&quot;, $error-&gt;message, &quot;\n&quot;;
        }
</pre>
<p>Note: &quot;is_success()&quot; is true for the OAI Error Code &quot;noRecordsMatch&quot; (i.e. empty set), although &quot;errors()&quot; will still contain the OAI error.</p> <h3>Flow Control</h3>
<p>If the response contained a resumption token this can be retrieved using the $r-&gt;resumptionToken method.</p> <h3>Methods</h3>
<p>These methods return an object subclassed from HTTP::Response (where the class corresponds to the verb requested, e.g. &quot;GetRecord&quot; requests return an &quot;HTTP::OAI::GetRecord&quot; object).</p>
<dl> 
<dt>$r = $h-&gt;GetRecord( %params )</dt> 
<dd>Get a single record from the repository identified by identifier, in format metadataPrefix.  <pre>        $gr = $h-&gt;GetRecord(
                identifier      =&gt;      'oai:arXiv:hep-th/0001001', # Required
                metadataPrefix  =&gt;      'oai_dc' # Required
        );
        $rec = $gr-&gt;next;
        die $rec-&gt;message if $rec-&gt;is_error;
        printf(&quot;%s (%s)\n&quot;, $rec-&gt;identifier, $rec-&gt;datestamp);
        $dom = $rec-&gt;metadata-&gt;dom;
    </pre> </dd> 
<dt>$r = $h-&gt;<b>Identify()</b></dt> 
<dd>Get information about the repository.  <pre>        $id = $h-&gt;Identify();
        print join ',', $id-&gt;adminEmail;
    </pre> </dd> 
<dt>$r = $h-&gt;ListIdentifiers( %params )</dt> 
<dd>Retrieve the identifiers, datestamps, sets and deleted status for all records within the specified date range (from/until) and set spec (set). 1.x repositories will only return the identifier. Or, resume an existing harvest by specifying resumptionToken.  <pre>        $lr = $h-&gt;ListIdentifiers(
                metadataPrefix  =&gt;      'oai_dc', # Required
                from            =&gt;              '2001-10-01',
                until           =&gt;              '2001-10-31',
                set=&gt;'physics:hep-th',
        );
        while($rec = $lr-&gt;next)
        {
                { ... do something with $rec ... }
        }
        die $lr-&gt;message if $lr-&gt;is_error;
    </pre> </dd> 
<dt>$r = $h-&gt;ListMetadataFormats( %params )</dt> 
<dd>List available metadata formats. Given an identifier the repository should only return those metadata formats for which that item can be disseminated.  <pre>        $lmdf = $h-&gt;ListMetadataFormats(
                identifier =&gt; 'oai:arXiv.org:hep-th/0001001'
        );
        for($lmdf-&gt;metadataFormat) {
                print $_-&gt;metadataPrefix, &quot;\n&quot;;
        }
        die $lmdf-&gt;message if $lmdf-&gt;is_error;
    </pre> </dd> 
<dt>$r = $h-&gt;ListRecords( %params )</dt> 
<dd>Return full records within the specified date range (from/until), set and metadata format. Or, specify a resumption token to resume a previous partial harvest.  <pre>        $lr = $h-&gt;ListRecords(
                metadataPrefix=&gt;'oai_dc', # Required
                from    =&gt;      '2001-10-01',
                until   =&gt;      '2001-10-01',
                set             =&gt;      'physics:hep-th',
        );
        while($rec = $lr-&gt;next)
        {
                { ... do something with $rec ... }
        }
        die $lr-&gt;message if $lr-&gt;is_error;
    </pre> </dd> 
<dt>$r = $h-&gt;ListSets( %params )</dt> 
<dd>Return a list of sets provided by the repository. The scope of sets is undefined by OAI-PMH, so therefore may represent any subset of a collection. Optionally provide a resumption token to resume a previous partial request.  <pre>        $ls = $h-&gt;ListSets();
        while($set = $ls-&gt;next)
        {
                print $set-&gt;setSpec, &quot;\n&quot;;
        }
        die $ls-&gt;message if $ls-&gt;is_error;
    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The HTTP Agent is default OAI-PERL/&lt;Version&gt; where &lt;Version&gt; is the HTTP::OAI version. This Agent can be set via an environment variable HTTP_OAI_AGENT.</p> <h2>AUTHOR</h2>
<p>These modules have been written by Tim Brody &lt;tdb01r@ecs.soton.ac.uk&gt;.</p>
