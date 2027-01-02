---
title: "HTTP::OAI::Repository(3)"
name: "http-oai-repository"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-repository/"
description: "HTTP::OAI::Repository – Documentation for building an OAI compliant repository using OAI-PERL"
---

<p>HTTP::OAI::Repository – Documentation for building an OAI compliant repository using OAI-PERL</p> <h2>DESCRIPTION</h2>
<p>Using the OAI-PERL library in a repository context requires the user to build the OAI responses to be sent to OAI harvesters.</p> <h2>SYNOPSIS 1</h2>
<pre>        use HTTP::OAI::Harvester;
        use HTTP::OAI::Metadata::OAI_DC;
        use XML::SAX::Writer;
        use XML::LibXML;
        # (all of these options _must_ be supplied to comply with the OAI protocol)
        # (protocolVersion and responseDate both have sensible defaults)
        my $r = new HTTP::OAI::Identify(
                baseURL=&gt;'http://yourhost/cgi/oai',
                adminEmail=&gt;'youremail@yourhost',
                repositoryName=&gt;'agoodname',
                requestURL=&gt;self_url()
        );
        # Include a description (an XML::LibXML Dom object)
        $r-&gt;description(new HTTP::OAI::Metadata(dom=&gt;$dom));
        my $r = HTTP::OAI::Record-&gt;new(
                header=&gt;HTTP::OAI::Header-&gt;new(
                        identifier=&gt;'oai:myrepo:10',
                        datestamp=&gt;'2004-10-01'
                        ),
                metadata=&gt;HTTP::OAI::Metadata::OAI_DC-&gt;new(
                        dc=&gt;{title=&gt;['Hello, World!'],description=&gt;['My Record']}
                        )
        );
        $r-&gt;about(HTTP::OAI::Metadata-&gt;new(dom=&gt;$dom));
        my $output;
        my $w = XML::SAX::Writer-&gt;new(Output=&gt;\$output);
        my $driver = HTTP::OAI::SAX::Driver-&gt;new(
                        Handler =&gt; my $builder = XML::LibXML::SAX::Builder-&gt;new()
                );
        $driver-&gt;start_oai_pmh();
        $r-&gt;set_handler($w);
        $r-&gt;generate($driver);
        $driver-&gt;end_oai_pmh();
        my $xml = $builder-&gt;result;
</pre> <h2>Building an OAI compliant repository</h2>
<p>The validation scripts included in this module provide the repository admin with a number of tools for helping with being OAI compliant, however they can not be exhaustive in themselves.</p> <h2>METHODS</h2>
<dl> 
<dt>$r = HTTP::OAI::Repository::validate_request(%paramlist)</dt> 
 
<dt>$r = HTTP::OAI::Repository::validate_request_2_0(%paramlist)</dt> 
<dd>These functions, exported by the Repository module, validate an OAI request against the protocol requirements. Returns an HTTP::Response object, with the code set to 200 if the request is well-formed, or an error code and the message set. <p>e.g:</p>  <pre>        my $r = validate_request(%paramlist);
        print header(-status=&gt;$r-&gt;code.' '.$r-&gt;message),
                $r-&gt;error_as_HTML;
    </pre> <p>Note that validate_request attempts to be as strict to the Protocol as possible.</p> </dd> 
<dt>$b = HTTP::OAI::Repository::validate_date($date)</dt> 
 
<dt>$b = HTTP::OAI::Repository::validate_metadataPrefix($mdp)</dt> 
 
<dt>$b = HTTP::OAI::Repository::validate_responseDate($date)</dt> 
 
<dt>$b = HTTP::OAI::Repository::validate_setSpec($set)</dt> 
<dd>These functions, exported by the Repository module, validate the given type of OAI data. Returns true if the given value is sane, false otherwise.</dd>
</dl> <h2>EXAMPLE</h2>
<p>See the bin/gateway.pl for an example implementation (it's actually for creating a static repository gateway, but you get the idea!).</p>
