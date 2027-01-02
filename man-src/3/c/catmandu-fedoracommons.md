---
title: "Catmandu::FedoraCommons(3)"
name: "catmandu-fedoracommons"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons/"
description: "Catmandu::FedoraCommons – Low level Catmandu interface to the Fedora Commons REST API"
---

<p>Catmandu::FedoraCommons – Low level Catmandu interface to the Fedora Commons REST API</p> <h2>SYNOPSIS</h2>
<pre><code>  # Use the command line tools
  $ fedora_admin.pl
  # Or the low-level API-s
  use Catmandu::FedoraCommons;
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  my $result = $fedora-&gt;findObjects(terms=&gt;'*');
  die $result-&gt;error unless $result-&gt;is_ok;
  my $hits = $result-&gt;parse_content();
  for my $hit (@{ $hits-&gt;{results} }) {
       printf "%s\n" , $hit-&gt;{pid};
  }
  # Or using the higher level Catmandu::Store codes you can do things like
  use Catmandu::Store::FedoraCommons;
  my $store = Catmandu::Store::FedoraCommons-&gt;new(
           baseurl  =&gt; 'http://localhost:8080/fedora',
           username =&gt; 'fedoraAdmin',
           password =&gt; 'fedoraAdmin',
           model    =&gt; 'Catmandu::Store::FedoraCommons::DC' # default
   );
  $store-&gt;bag-&gt;each(sub {
        my $model = shift;
        printf "title: %s\n" , join("" , @{ $model-&gt;{title} });
        printf "creator: %s\n" , join("" , @{ $model-&gt;{creator} });
        my $pid = $model-&gt;{_id};
        my $ds  = $store-&gt;fedora-&gt;listDatastreams(pid =&gt; $pid)-&gt;parse_content;
  });
  my $obj = $store-&gt;bag-&gt;add({
        title =&gt; ['The Master and Margarita'] ,
        creator =&gt; ['Bulgakov, Mikhail'] }
  );
  $store-&gt;fedora-&gt;addDatastream(pid =&gt; $obj-&gt;{_id} , url =&gt; "http://myurl/rabbit.jpg");
  # Add your own perl version of a descriptive metadata model by implementing your own
  # model that can do a serialize and deserialize.</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::FedoraCommons is an Perl API to the Fedora Commons REST API (http://www.fedora.info/). Supported versions are Fedora Commons 3.6 or better.</p> <h2>ACCESS METHODS</h2> <h3>new($base_url,$username,$password)</h3>
<p>Create a new Catmandu::FedoraCommons connecting to the baseurl of the Fedora Commons installation.</p> <h3>findObjects(query =&gt; $query, maxResults =&gt; $maxResults)</h3> <h3>findObjects(terms =&gt; $terms , maxResults =&gt; $maxResults)</h3>
<p>Execute a search query on the Fedora Commons server. One of 'query' or 'terms' is required. Query contains a phrase optionally including '*' and '?' wildcards. Terms contain one or more conditions separated by space. A condition is a field followed by an operator, followed by a value. The = operator will match if the field's entire value matches the value given. The ~ operator will match on phrases within fields, and accepts the ? and * wildcards. The &lt;, &gt;, &lt;=, and &gt;= operators can be used with numeric values, such as dates.</p>
<p>Examples:</p>

<pre>  query =&gt; &quot;*o*&quot;
  query =&gt; &quot;?edora&quot;
  terms =&gt; &quot;pid~demo:* description~fedora&quot;
  terms =&gt; &quot;cDate&gt;=1976-03-04 creator~*n*&quot;
  terms =&gt; &quot;mDate&gt;2002-10-2 mDate&lt;2002-10-2T12:00:00&quot;
</pre>
<p>Optionally a maxResults parameter may be specified limiting the number of search results (default is 20). This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::findObjects model.</p> <h3>resumeFindObjects(sessionToken =&gt; $token)</h3>
<p>This method returns the next batch of search results. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::findObjects model.</p>
<p>Example:</p>

<pre>    my $result = $fedora-&gt;findObjects(terms=&gt;'*');
    die $result-&gt;error unless $result-&gt;is_ok;
    my $hits = $result-&gt;parse_content();
    for my $hit (@{ $hits-&gt;{results} }) {
           printf &quot;%s\n&quot; , $hit-&gt;{pid};
    }
    my $result = $fedora-&gt;resumeFindObjects(sessionToken =&gt; $hits-&gt;{token});
    my $hits = $result-&gt;parse_content();
    ...
</pre> <h3>getDatastreamDissemination(pid =&gt; $pid, dsID=&gt; $dsID, asOfDateTime =&gt; $date, callback =&gt; \&amp;callback)</h3>
<p>This method returns a datastream from the Fedora Commons repository. Required parameters are the identifier of the object $pid and the identifier of the datastream $dsID. Optionally a datestamp $asOfDateTime can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::getDatastreamDissemination model.</p>
<p>To stream the contents of the datastream a callback function can be provided.</p>
<p>Example:</p>

<pre>    $fedora-&gt;getDatastreamDissemination(pid =&gt; 'demo:5', dsID =&gt; 'VERYHIGHRES', callback =&gt; \&amp;process);
    sub process {
        my ($data, $response, $protocol) = @_;
        print $data;
    }
</pre> <h3>getDissemination(pid =&gt; $pid , sdefPid =&gt; $sdefPid , method =&gt; $method , %method_parameters , callback =&gt; \&amp;callback)</h3>
<p>This method execute a dissemination method on the Fedora Commons server. Required parameters are the object $pid, the service definition $sdefPid and the name of the method $method. Optionally further method parameters can be provided and a callback function to stream the results (see getDatastreamDissemination). This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::getDatastreamDissemination model.</p>

<pre>  Example:
  $fedora-&gt;getDissemination(pid =&gt; 'demo:29', sdefPid =&gt; 'demo:27' , method =&gt; 'resizeImage' , width =&gt; 100, callback =&gt; \&amp;process);
</pre> <h3>getObjectHistory(pid =&gt; $pid)</h3>
<p>This method returns the version history of an object. Required is the object $pid. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::getObjectHistory model.</p>

<pre> Example:
 my $obj = $fedora-&gt;getObjectHistory(pid =&gt; 'demo:29')-&gt;parse_content;
 for @{$obj-&gt;{objectChangeDate}} {}
    print &quot;$_\n;
 }
</pre> <h3>getObjectProfile(pid =&gt; $pid, asOfDateTime =&gt; $date)</h3>
<p>This method returns a detailed description of an object. Required is the object $pid. Optionally a version date asOfDateTime can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::getObjectProfile model.</p>

<pre>  Example:
   my $obj = $fedora-&gt;getObjectProfile(pid =&gt; 'demo:29')-&gt;parse_content;
   printf &quot;Label: %s\n&quot; , $obj-&gt;{objLabel};
</pre> <h3>listDatastreams(pid =&gt; $pid, asOfDateTime =&gt; $date)</h3>
<p>This method returns a list of datastreams provided in the object. Required is the object $pid. Optionally a version date asOfDateTime can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::listDatastreams model.</p>

<pre>  Example:
  my $obj = $fedora-&gt;listDatastreams(pid =&gt; 'demo:29')-&gt;parse_content;
  for (@{ $obj-&gt;{datastream}} ) {
     printf &quot;Label: %s\n&quot; , $_-&gt;{label};
  }
</pre> <h3>listMethods(pid =&gt; $pid , sdefPid =&gt; $sdefPid , asOfDateTime =&gt; $date)</h3>
<p>This method return a list of methods that can be executed on an object. Required is the object $pid and the object $sdefPid. Optionally a version date asOfDateTime can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::listMethods model.</p>

<pre>  Example:
   my $obj = $fedora-&gt;listMethods(pid =&gt; 'demo:29')-&gt;parse_content;
   for ( @{ $obj-&gt;{sDef} }) {
        printf &quot;[%s]\n&quot; , $_-&gt;{$pid};
        for my $m ( @{ $_-&gt;{method} } ) {
            printf &quot;\t%s\n&quot; , $m-&gt;{name};
        }
   }
</pre> <h3>describeRepository</h3>
<p>This method returns information about the fedora repository. No arguments required. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::describeRepository model.</p>

<pre>    Example:
    my $desc = $fedora-&gt;describeRepository()-&gt;parse_content();
</pre> <h2>MODIFY METHODS</h2> <h3>addDatastream(pid =&gt; $pid , dsID =&gt; $dsID, url =&gt; $remote_location, %args)</h3> <h3>addDatastream(pid =&gt; $pid , dsID =&gt; $dsID, file =&gt; $filename , %args)</h3> <h3>addDatastream(pid =&gt; $pid , dsID =&gt; $dsID, xml =&gt; $xml , %args)</h3>
<p>This method adds a data stream to the object. Required parameters are the object $pid, a new datastream $dsID and a remote $url, a local $file or an $xml string which contains the content. Optionally any of these datastream modifiers may be provided: controlGroup, altIDs, dsLabel, versionable, dsState, formatURI, checksumType, checksum, mimeType, logMessage. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamProfile model.</p>

<pre> Example:
   my $obj = $fedora-&gt;addDatastream(pid =&gt; 'demo:29', dsID =&gt; 'TEST' , file =&gt; 'README', mimeType =&gt; 'text/plain')-&gt;parse_content;
   print &quot;Uploaded at: %s\n&quot; , $obj-&gt;{dateTime};
</pre> <h3>addRelationship(pid =&gt; $pid, relation =&gt; [ $subject, $predicate, $object] [, dataType =&gt; $dataType])</h3>
<p>This methods adds a triple to the 'RELS-EXT' data stream of the object. Requires parameters are the object $pid and a relation as a triple ARRAY reference. Optionally the $datatype of the literal may be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::addRelationship model.</p>

<pre>  Example:
  $fedora-&gt;addRelationship(pid =&gt; 'demo:29' , relation =&gt; [ 'info:fedora/demo:29' , 'http://my.org/name' , 'Peter']);
</pre> <h3>export(pid =&gt; $pid [, format =&gt; $format , context =&gt; $context , encoding =&gt; $encoding])</h3>
<p>This method exports the data model of the object in FOXML,METS or ATOM. Required is $pid of the object. Optionally a $context may be provided and the $format of the export. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::export model.</p>

<pre> Example:
   my $res = $fedora-&gt;export(pid =&gt; 'demo:29');
   print $res-&gt;raw;
   print &quot;%s\n&quot; , $res-&gt;parse_content-&gt;{objectProperties}-&gt;{label};
</pre> <h3>getDatastream(pid =&gt; $pid, dsID =&gt; $dsID , %args)</h3>
<p>This method return metadata about a data stream. Required is the object $pid and the $dsID of the data stream. Optionally a version 'asOfDateTime' can be provided and a 'validateChecksum' check. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamProfile model.</p>

<pre>  Example:
  my $obj = $fedora-&gt;getDatastream(pid =&gt; 'demo:29', dsID =&gt; 'DC')-&gt;parse_content;
  printf &quot;Label: %s\n&quot; , $obj-&gt;{profile}-&gt;{dsLabel};
</pre> <h3>getDatastreamHistory(pid =&gt; $pid , dsID =&gt; $dsID , %args)</h3>
<p>This method returns the version history of a data stream. Required parameters is the $pid of the object and the $dsID of the data stream. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamHistory model.</p>

<pre>  Example:
  my $obj = $fedora-&gt;getDatastreamHistory(pid =&gt; 'demo:29', dsID =&gt; 'DC')-&gt;parse_content;
  for (@{ $obj-&gt;{profile} }) {
     printf &quot;Version: %s\n&quot; , $_-&gt;{dsCreateDate};
  }
</pre> <h3>getNextPID(namespace =&gt; $namespace, numPIDs =&gt; $numPIDs)</h3>
<p>This method generates a new pid. Optionally a 'namespace' can be provided and the required 'numPIDs' you need. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::pidList model.</p>

<pre>    Example:
    my $pid = $fedora-&gt;getNextPID()-&gt;parse_content-&gt;[0];
</pre> <h3>getObjectXML(pid =&gt; $pid)</h3>
<p>This method exports the data model of the object in FOXML format. Required is $pid of the object. This method returns a Catmandu::FedoraCommons::Response object .</p>

<pre> Example:
   my $res = $fedora-&gt;getObjectXML(pid =&gt; 'demo:29');
   print $res-&gt;raw;
</pre> <h3>getRelationships(pid =&gt; $pid [, relation =&gt; [$subject, $predicate, undef] , format =&gt; $format ])</h3>
<p>This method returns all RELS-EXT triples for an object. Required parameter is the $pid of the object. Optionally the triples may be filetered using the 'relation' parameter. Format defines the returned format. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::getRelationships model.</p>

<pre> Example:
 my $obj = $fedora-&gt;getRelationships(pid =&gt; 'demo:29')-&gt;parse_content;
 my $iter = $obj-&gt;get_statements();
 print &quot;Names of things:\n&quot;;
 while (my $st = $iter-&gt;next) {
     my $s = $st-&gt;subject;
     my $name = $st-&gt;object;
     print &quot;The name of $s is $name\n&quot;;
 }
</pre> <h3>ingest(pid =&gt; $pid , file =&gt; $filename , xml =&gt; $xml , format =&gt; $format , %args)</h3> <h3>ingest(pid =&gt; 'new' , file =&gt; $filename , xml =&gt; $xml , format =&gt; $format , %args)</h3>
<p>This method ingest an object into Fedora Commons. Required is the $pid of the new object (which can be the string 'new' when Fedora has to generate a new pid), and the $filename or $xml to upload written as $format. Optionally the following parameters can be provided: label, encoding, namespace, ownerId, logMessage. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::ingest model.</p>

<pre>  Example:
  my $obj = $fedora-&gt;ingest(pid =&gt; 'new', file =&gt; 't/obj_demo_40.zip', format =&gt; 'info:fedora/fedora-system:ATOMZip-1.1')-&gt;parse_content;
  printf &quot;created: %s\n&quot; , $obj-&gt;{pid};
</pre> <h3>modifyDatastream(pid =&gt; $pid , dsID =&gt; $dsID, url =&gt; $remote_location, %args)</h3> <h3>modifyDatastream(pid =&gt; $pid , dsID =&gt; $dsID, file =&gt; $filename , %args)</h3> <h3>modifyDatastream(pid =&gt; $pid , dsID =&gt; $dsID, xml =&gt; $xml , %args)</h3>
<p>This method updated a data stream in the object. Required parameters are the object $pid, a new datastream $dsID and a remote $url, a local $file or an $xml string which contains the content. Optionally any of these datastream modifiers may be provided: controlGroup, altIDs, dsLabel, versionable, dsState, formatURI, checksumType, checksum, mimeType, logMessage. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamProfile model.</p>

<pre> Example:
   my $obj = $fedora-&gt;modifyDatastream(pid =&gt; 'demo:29', dsID =&gt; 'TEST' , file =&gt; 'README', mimeType =&gt; 'text/plain')-&gt;parse_content;
   print &quot;Uploaded at: %s\n&quot; , $obj-&gt;{dateTime};
</pre> <h3>modifyObject(pid =&gt; $pid, label =&gt; $label , ownerId =&gt; ownerId , state =&gt; $state , logMessage =&gt; $logMessage , lastModifiedDate =&gt; $lastModifiedDate)</h3>
<p>This method updated the metadata of an object. Required parameter is the $pid of the object. Optionally one or more of label, ownerId, state, logMessage and lastModifiedDate can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::modifyObject model.</p>

<pre>  Example:
  $fedora-&gt;modifyObject(pid =&gt; 'demo:29' , state =&gt; 'I');
</pre> <h3>purgeDatastream(pid =&gt; $pid , dsID =&gt; $dsID , startDT =&gt; $startDT , endDT =&gt; $endDT , logMessage =&gt; $logMessage)</h3>
<p>This method purges a data stream from an object. Required parameters is the $pid of the object and the $dsID of the data stream. Optionally a range $startDT to $endDT versions can be provided to be deleted. See: https://wiki.duraspace.org/display/FEDORA36/REST+API for more information. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::purgeDatastream model.</p>

<pre>  Example:
  $fedora-&gt;purgeDatastream(pid =&gt; 'demo:29', dsID =&gt; 'TEST')-&gt;parse_content;
</pre> <h3>purgeObject(pid =&gt; $pid, logMessage =&gt; $logMessage)</h3>
<p>This method purges an object from Fedora Commons. Required parameter is the $pid of the object. Optionally a $logMessage can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::purgeObject model.</p>

<pre>  Example:
  $fedora-&gt;purgeObject(pid =&gt; 'demo:29');
</pre> <h3>purgeRelationship(pid =&gt; $pid, relation =&gt; [ $subject, $predicate, $object] [, dataType =&gt; $dataType])</h3>
<p>This method removes a triple from the RELS-EXT data stream of an object. Required parameters are the $pid of the object and the relation to be deleted. Optionally the $dataType of the literal can be provided. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::purgeRelationship model.</p>

<pre>  Example:
  $fedora-&gt;purgeRelationship(pid =&gt; 'demo:29' , relation =&gt; [ 'info:fedora/demo:29' , 'http://my.org/name' , 'Peter'])
</pre> <h3>setDatastreamState(pid =&gt; $pid, dsID =&gt; $dsID, dsState =&gt; $dsState)</h3>
<p>This method can be used to put a data stream on/offline. Required parameters are the $pid of the object , the $dsID of the data stream and the required new $dsState ((A)ctive, (I)nactive, (D)eleted). This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamProfile model.</p>

<pre>  Example:
  $fedora-&gt;setDatastreamState(pid =&gt; 'demo:29' , dsID =&gt; 'url' , dsState =&gt; 'I');
</pre> <h3>setDatastreamVersionable(pid =&gt; $pid, dsID =&gt; $dsID, versionable =&gt; $versionable)</h3>
<p>This method updates the versionable state of a data stream. Required parameters are the $pid of the object, the $dsID of the data stream and the new $versionable (true|false) state. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::datastreamProfile model.</p>

<pre>  Example:
  $fedora-&gt;setDatastreamVersionable(pid =&gt; 'demo:29' , dsID =&gt; 'url' , versionable =&gt; 'false');
</pre> <h3>validate(pid =&gt; $pid)</h3>
<p>This method can be used to validate the content of an object. Required parameter is the $pid of the object. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::validate model.</p>

<pre>  Example:
  my $obj = $fedora-&gt;validate(pid =&gt; 'demo:29')-&gt;parse_content;
  print &quot;Is valid: %s\n&quot; , $obj-&gt;{valid};
</pre> <h3>upload(file =&gt; $file)</h3>
<p>This method uploads a file to the Fedora Server. Required parameter is the $file name. This method returns a Catmandu::FedoraCommons::Response object with a Catmandu::FedoraCommons::Model::upload- model.</p>

<pre> Example:
 my $obj = $fedora-&gt;upload(file =&gt; 't/marc.xml')-&gt;parse_content;
 print &quot;Upload id: %s\n&quot; , $obj-&gt;{id};
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons::Response, Catmandu::Model::findObjects, Catmandu::Model::getObjectHistory, Catmandu::Model::getObjectProfile, Catmandu::Model::listDatastreams, Catmandu::Model::listMethods</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
